#!/usr/bin/env python3
"""Exercise the standalone detector with synthetic card metadata and no downloads.

Requires Python Playwright. Set CHROME_BIN for a local Chromium executable.
"""
import hashlib
import json
import os
import re
from pathlib import Path

from playwright.sync_api import sync_playwright


SOURCE = Path(__file__).resolve().parents[1] / 'tools' / 'TreeFrogLNR-Detector-Web.html'
SITE = 'https://paper-dj.github.io/TreeFrogLNR/'
BASE = 'https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-v1.0.0/'
UPDATE = BASE + 'TreeFrogLNR-Update-SF3500-v1.0.0.zip'
CHECKSUMS = BASE + 'SHA256SUMS.txt'
DOWNLOADS = 'https://raw.githubusercontent.com/PaPer-DJ/TreeFrogLNR/lnr/'
MODELS = {'sf3500b': '03', 'sf3500a': '02', 'sf3500': '01'}


def pack(n):
    return BASE + f'TreeFrogLNR-CLEAN-Base-SF3500-Rev{n}-v1.0.0.7z'


def run(ctx):
    html = SOURCE.read_text(encoding='utf-8')
    config = json.loads(re.search(r'^const cleanPacks=(.+);$', html, re.M)[1])
    assert 'CLEAN-Base-SF3500-Rev03-v1.0.0.7z' in html
    assert 'CLEAN-Base-SF3500-Rev03-v1.0.0.zip' not in html
    assert 'lnr-v1.0.0-rc.2/' not in html and 'rc.2.7z' not in html and 'rc.2.zip' not in html
    assert 'ZIP de pruebas' not in html and 'Alternativa pública' not in html
    assert '03_DOCS' in html and '04_LICENCIAS' in html
    assert html.count('/* LNR_PUBLIC_CHECKSUMS */') == 1
    assert config == {n: {'url': pack(n), 'auto': ''} for n in MODELS.values()}
    assert '01_PREPARAR' not in html and 'TreeFrogLNR-System-' not in html
    assert not re.search(r'href="[^"]+TreeFrogUI_v2\.0\.0_g\.zip"', html)
    requests, errors = [], []
    page = ctx.new_page()
    page.set_default_timeout(4500)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: requests.append(r.url) if r.url.startswith('http') else None)
    page.goto(SOURCE.as_uri())
    loc, js = page.locator, page.evaluate

    def fits(width):
        page.set_viewport_size({'width': width, 'height': 850})
        assert js('document.documentElement.scrollWidth <= innerWidth'), width

    def check_offer(where, n):
        link = loc(where + ' a[data-system]')
        assert link.count() == 1 and link.get_attribute('data-system') == n
        assert link.get_attribute('href') == pack(n)
        assert loc(where + ' a').count() == 2
        assert loc(where + ' a[href$="-Windows-x64.zip"]').get_attribute('href') == BASE+'TreeFrogLNR-Installer-v0.1.6-Windows-x64.zip'
        assert '1.0.0' in link.text_content()
        assert loc('#extract code').text_content() == pack(n).split('/')[-1]
        assert '01_MICROSD' in loc('#prepare').text_content()
        assert '_02_VERIFICAR.html' in loc('#lnrSteps').text_content()

    def check_pdfs(prefix):
        assert loc('nav a[href$=".pdf"]').evaluate_all('(links)=>links.map(a=>a.getAttribute("href"))') == [
            prefix + 'TreeFrogLNR-Inicio.pdf', prefix + 'TreeFrogLNR-Manual.pdf']

    assert loc('#results').is_hidden()
    assert loc('#biosManager').get_attribute('href') == './TreeFrogLNR-BIOS-Manager.html'
    check_pdfs('./')
    assert js("document.querySelector('.brand img').naturalWidth") > 0
    assert js("document.querySelector('meta[http-equiv=Content-Security-Policy]').content.includes(\"connect-src 'none'\")")
    assert js('paths.length === 11 && bases.length === 14')
    assert js("!by('otherGuide').open && !by('refs').open")
    assert loc('[data-model]').evaluate_all('(buttons)=>buttons.map(b=>b.dataset.model)') == list(MODELS)
    assert loc('a[data-system]').count() == 0
    fits(320)
    loc('#manualStart').click()
    for model, n in MODELS.items():
        loc(f'[data-model={model}]').click()
        assert page.url.endswith('#instalacion-' + model)
        assert loc('#report').text_content() == ''
        assert loc('#results').is_hidden()
        check_offer('#manualOffer', n)
        fits(320)
        fits(768)
        fits(1240)
    loc('#manualOffer button').click()
    assert js("document.activeElement.id === 'prepare'")
    loc('#showChecksum').click()
    assert js("by('checksum').open")
    assert loc('#checkPublic a').get_attribute('href') == CHECKSUMS
    assert not js('publicDigests')
    loc('#check').set_input_files({'name': UPDATE.split('/')[-1], 'mimeType': 'application/zip',
                                   'buffer': b'synthetic'})
    loc('#sha').filter(has_text='Compara la huella').wait_for()
    loc('#check').set_input_files({'name': 'synthetic.7z', 'mimeType': 'application/x-7z-compressed',
                                   'buffer': b'synthetic'})
    loc('#sha.warn').wait_for()
    assert 'No coincide' in loc('#sha').inner_text()
    loc('#backToGuide').click()
    loc('#updateStart').click()
    assert loc('#updateLink').get_attribute('href') == UPDATE
    assert loc('#updateLink').is_visible()
    assert '01_INSTALAR' in loc('#actualizar').inner_text()
    # Read a synthetic directory containing no files. The browser asks for
    # exactly 11 known paths, never enumerating the directory or writing to it.
    js("""() => {
      window.lookups = [];
      const dir = (prefix='') => ({
        kind: 'directory',
        getDirectoryHandle: async (name, flags) => {
          if(flags.create!==false) throw Error('unexpected write');
          return dir(prefix+name+'/');
        },
        getFileHandle: async (name, flags) => {
          if(flags.create!==false) throw Error('unexpected write');
          lookups.push(prefix+name);
          throw new DOMException('missing','NotFoundError');
        }
      });
      window.showDirectoryPicker = async opts => {
        if(opts.mode!=='read') throw Error('unexpected mode');
        return dir();
      };
    }""")
    loc('#open').click()
    loc('#details').wait_for()
    assert js('JSON.stringify(lookups)===JSON.stringify(paths)')
    assert loc('#state').inner_text().lower() == 'sin base'
    assert loc('#manual').is_hidden() and loc('a[data-system]').count() == 0
    loc('#again').click()
    assert js('lookups.length') == 22
    loc('#context button').click()
    assert loc('#manual').is_visible() and loc('#results').is_hidden()

    # Scan reference signatures directly, as the analyser would receive them.
    for model in js('bases.map(b=>b.id)'):
        js("id=>preview(analyse(byBase(id).keys.concat(['-','-','-'])))", model)
        assert loc('#state').text_content() == 'Coincidencia'
        assert 'Una misma base puede arrancar en diferentes placas.' in loc('#note').inner_text()
        assert loc('#updateBody').is_hidden()
        if model in MODELS:
            check_offer('#match', MODELS[model])
            assert pack(MODELS[model]) in loc('#report').text_content()
            fits(360)
        else:
            assert loc('a[data-system]').count() == 0
            assert loc('#lnrSteps').is_hidden()
            if model == 'pro':
                assert loc('#steps').is_hidden()
            if model in ['sf3000hd', 'sf3000hd1', 'sf3000no']:
                assert 'HDMI' in loc('#match').inner_text()
    js("""preview(analyse(byBase('sf3500').keys.concat(['-',Array.from(profiles.keys()).find(k=>profiles.get(k).id==='sf3000hd'),'-'])))""")
    assert loc('#state').text_content() == 'Coincidencia con aviso'
    assert loc('a[data-system]').count() == 0 and loc('#updateBody').is_hidden()
    js("preview(analyse(byBase('sf3500b').keys.slice(0,1).concat(Array(10).fill('-'))))")
    assert loc('#state').text_content() == 'Sin confirmar'
    assert loc('a[data-system]').count() == 0
    js("preview(analyse(byBase('sf3500b').keys.concat(['1416100:CD962A1D','15442:24BF6DFA',launcher])))")
    assert 'actualizar' in loc('#match').inner_text()
    loc('#match button').first.click()
    assert loc('#updateLink').is_visible()
    # Older compatible menus remain recognised. RC1 and RC2 can keep playing.
    for sig in js("Array.from(menus.keys()).filter(k=>menus.get(k).includes('beta.'))"):
        js("sig=>preview(analyse(byBase('sf3500b').keys.concat([sig,'15442:24BF6DFA',launcher])))", sig)
        assert 'beta.' in loc('#ui').inner_text() and UPDATE in loc('#report').text_content()
    for model in MODELS:
        for rc, menu, profile in [(1, '1543696:578EFC72', '20115:9A590A39'),
                                  (2, '1543696:0A644433', '20115:7335D183'), (3,'1543696:802B513B','20115:2BEE6715'),
                                  (4,'1561508:7462D868','20115:7A9D60B6')]:
            js("([m,u,p])=>preview(analyse(byBase(m).keys.concat([u,p,launcher])))", [model, menu, profile])
            assert f'Tu RC{rc}' in loc('#match').inner_text()
            for selector in ('#match', '#report'):
                text = loc(selector).text_content()
                assert 'gamelist.xml' in text and 'Favoritos primero' in text
            assert UPDATE in loc('#report').text_content() and CHECKSUMS in loc('#report').text_content()
            loc('#match button').first.click()
            assert loc('#updateLink').is_visible() and loc('#updateLink').get_attribute('href') == UPDATE
            assert 'v1.0.0' in loc('#updateBody').inner_text()
        js("preview(analyse(byBase('"+model+"').keys.concat(['1560480:297F8F64','20100:1B3A2847',launcher])))")
        assert 'Ya tienes instalado el menú 1.0.0' in loc('#match').inner_text()
        assert pack(MODELS[model]) in loc('#report').text_content()
        assert UPDATE not in loc('#report').text_content() and 'Update' not in loc('#match').inner_text()
        assert loc('#updateStart').is_hidden() and loc('#updateLink').is_hidden()
        assert loc('#updateBody').is_hidden() and loc('#match a[data-system]').is_hidden()
    js('reset()')
    assert loc('#updateStart').is_visible()

    # Deep links select instructions only. They must never fabricate a result.
    page.reload()
    for model in js('bases.map(b=>b.id)'):
        page.goto(SOURCE.as_uri() + '#instalacion-' + model)
        page.wait_for_function("id => document.getElementById('system').value === id", arg=model)
        assert loc('#results').is_hidden() and not loc('#report').text_content()
        if model in MODELS:
            check_offer('#manualOffer', MODELS[model])
        else:
            assert js("by('otherGuide').open") and loc('a[data-system]').count() == 0
            if model in ('sf3000no', 'sf3000hd', 'r36hd'):
                expected = {'sf3000no': 'sf3000hd_nohdmi', 'sf3000hd': 'sf3000hd', 'r36hd': 'r36sx'}
                assert 'release/install_first/' + expected[model] + '/' in loc('#profileHelp').inner_text()
    page.goto(SOURCE.as_uri() + '#instalacion')
    loc('#manual').wait_for()
    js("showReference(byBase('sf3000hd1'))")
    assert loc('#refs article').count() == 14
    assert loc('#refs article.focus').get_attribute('id') == 'b-sf3000hd1'
    fits(320)
    fits(1024)
    # Both unavailable and automatic configurations are exercised in memory.
    js("cleanPacks['03']={url:'',auto:''};manualGuide('sf3500b')")
    assert 'Base completa pendiente de publicación' in loc('#manualOffer').inner_text()
    assert loc('#manualOffer a[data-system]').count() == 0
    js("cleanPacks['03']={url:'',auto:'https://example.invalid/automatic'};manualGuide('sf3500b')")
    assert loc('#manualOffer a[data-system]').get_attribute('href') == 'https://example.invalid/automatic'
    assert 'automático' in loc('#extract').inner_text()
    assert not requests, requests
    assert not errors, errors
    # The only HTTP request below is fulfilled from the local source string.
    # Emulate Pages' checksum injection using synthetic data, never a real package.
    assets = [pack(n) for n in MODELS.values()] + [UPDATE]
    digests = [{'file': url.split('/')[-1], 'sha': hashlib.sha256(url.encode()).hexdigest()} for url in assets]
    published = html.replace('/* LNR_PUBLIC_CHECKSUMS */', json.dumps(digests)[1:-1] + ',')
    page.route(SITE, lambda route: route.fulfill(body=published, content_type='text/html'))
    page.goto(SITE)
    check_pdfs(DOWNLOADS + 'docs/lnr/')
    assert loc('#biosManager').get_attribute('href') == SITE + 'bios/'
    assert js('publicDigests') and loc('#checkPublic a').get_attribute('href') == CHECKSUMS
    loc('#checksum summary').click()
    for url in assets:
        filename = url.split('/')[-1]
        loc('#check').set_input_files({'name': filename, 'mimeType': 'application/octet-stream',
                                       'buffer': url.encode()})
        loc('#sha.ok').filter(has_text=filename).wait_for()
    loc('#check').set_input_files({'name': UPDATE.split('/')[-1], 'mimeType': 'application/zip',
                                   'buffer': b'changed'})
    loc('#sha.warn').wait_for()
    assert requests == [SITE] and not errors, (requests, errors)


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),
                                     args=['--no-sandbox', '--disable-gpu'])
        context = browser.new_context()
        context.route('**/*', lambda route: route.abort() if route.request.url.startswith('http') else route.continue_())
        run(context)
        browser.close()
    print('OK · SF3500, CLEAN-Base, Update, 14 profiles, deep links, privacy and offline PDFs')

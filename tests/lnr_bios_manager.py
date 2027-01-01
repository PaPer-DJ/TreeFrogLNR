#!/usr/bin/env python3
"""Offline BIOS Manager integration tests.

Run with Python Playwright and its Chromium, or set CHROME_BIN to an existing
Chromium executable. All files are synthetic and live only in a temporary tree.
"""
import csv
import io
import os
import tempfile
import zipfile
from pathlib import Path

from playwright.sync_api import sync_playwright


HTML = Path(__file__).resolve().parents[1] / 'tools' / 'TreeFrogLNR-BIOS-Manager.html'
HOME = 'https://paper-dj.github.io/TreeFrogLNR/'


def smoke(context, tmp):
    errors, requests, opened = [], [], []
    page = context.new_page()
    page.set_default_timeout(5000)
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('dialog', lambda d: d.accept())
    page.on('request', lambda r: requests.append(r.url) if r.url.startswith('http') else None)
    page.goto(HTML.as_uri())
    page.add_style_tag(content='html {scroll-behavior:auto !important}')
    first = page.locator
    assert 'TreeFrogLNR 1.0 RC4' in page.title()
    assert first('#detectorLink').get_attribute('href') == HOME
    assert first('#expert').is_hidden()
    assert first('#easyCard').is_visible()
    assert page.evaluate('Object.keys(lnrSources).length') == 62
    first('#advancedMode').click()
    assert first('.cItem').count() == 80
    assert first('#count').text_content() == '156 de 156'
    assert first('#profileBox').is_hidden()
    assert page.evaluate('modules.length') == 86
    assert page.evaluate("modules.find(m=>m[0]==='j2me_libretro.so')[3].includes('opcional')")
    assert page.evaluate("rows.filter(d=>d.status==='Incluido').length") == 25
    assert page.evaluate("rows.filter(d=>d.status==='Incluido').every(d=>!d.pack&&d.sha)")
    assert page.evaluate("rows[131].status==='Opcional' && rows[131].layer==='Recursos'")
    assert page.evaluate("rows[131].sha") == 'fca3e514b635a21789d4224e84865d2954a2a914d46b64aa8219ddb565c44869'
    assert page.evaluate("rows[131].path") == 'cubegm/bios/Roland_SC-55.sf2'
    assert first('#row131 a[href^="http"]').count() == 0
    assert 'Incluido en las bases' not in first('#row131').text_content()
    assert page.evaluate('Object.values(board).reduce((n, o) => n + Object.keys(o).length, 0)') == 653
    assert first('#origins a[href^="https://"]').count() >= 5
    assert page.evaluate("document.querySelector('meta[http-equiv=Content-Security-Policy]').content.includes(\"connect-src 'self' https://raw.githubusercontent.com https://media.githubusercontent.com\")")
    page.evaluate("""() => {
        window.opened = [];
        const read = File.prototype.arrayBuffer;
        File.prototype.arrayBuffer = function () { opened.push(this.webkitRelativePath); return read.call(this); };
    }""")

    def scan(paths, name='SD'):
        root = tmp / str(len(opened)) / name
        opened.append(root)
        for rel, data in paths.items():
            dest = root / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        first('#card').set_input_files(root)
        first('#cardButton:enabled').wait_for()
        assert 'Tarjeta analizada' in first('#message').text_content(), first('#message').text_content()
        assert first('#profileBox').is_visible()

    def counts(*expected):
        result = first('#facts .numval').all_text_contents()
        assert [int(n) for n in result] == list(expected), (result, first('#pending').inner_text())

    def fits(width):
        page.set_viewport_size({'width': width, 'height': 850})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")

    def fixture_zip(name):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as archive:
            archive.writestr(name, b'synthetic fixture')
        return buf.getvalue()

    fits(360)
    scan({'roms/ps1/Test.pbp': b'x', 'roms/neogeo/mslug5.zip': b'x',
          'roms/arcade/mslug.zip': b'x', 'roms/segacd/Sonic (USA).cue': b'x',
          'roms/pce/Shoot.pce': b'x', 'roms/col/juego.col': b'x',
          'roms/fds/puzzle.fds': b'x', 'roms/cps1/3wonders.zip': b'x',
          'cubegm/bios/disksys.rom': b'x', 'roms/gba/adv.gba': b'x',
          'roms/psp/media/images/skip.iso': b'x', 'roms/pce/.res/ignore.cue': b'x'})
    counts(3, 2, 1, 1, 0, 0)
    assert page.evaluate('opened') == []  # the invalid BIOS was rejected by size
    assert first('#profileTitle').text_content() == 'Faltan 3 BIOS necesarias'
    assert first('#pending .task').count() == 7
    assert first('#pending .task:visible').count() == 5
    assert first('#advanced').evaluate('el=>!el.open')
    assert 'sha1-0555c6fae890' in first('#pending').evaluate('el=>el.innerHTML')
    first('#summaryMore > summary').click()
    assert 'roms/neogeo/neogeo.zip' in first('#pending').inner_text()
    assert 'cubegm/bios/bios_CD_U.bin' in first('#pending').inner_text()
    assert first('#list #row18 [data-pick]').count() == 0
    fits(360)
    fits(1240)
    first('#facts [data-audit="required"] .numval').click()
    assert first('#list article').count() == 3
    first('#onlyPending').click()
    assert first('#list article').count() == 5
    first('#pending [data-audit="actionable"]').click()
    assert first('#list article').count() == 7
    first('#type').select_option(label='Según uso')
    assert first('#list article').count() == 1
    assert 'roms/arcade/neogeo.zip' in first('#list').inner_text()
    first('#pending [data-row="1"]').click()
    assert first('#row1 details').evaluate('el=>el.open')
    first('#row1 [data-guide]').click()
    assert first('#origins').evaluate('el=>el.open')
    first('[data-region="E"]').check()
    counts(4, 2, 1, 1, 0, 0)
    first('[data-region="E"]').uncheck()
    first('[data-region="U"]').uncheck()
    counts(2, 2, 1, 4, 0, 0)
    first('[data-region="U"]').check()

    with page.expect_download() as downloaded:
        first('#pendingCsv').click()
    content = downloaded.value.path().read_text(encoding='utf-8-sig')
    entries = list(csv.reader(io.StringIO(content), delimiter=';'))
    assert len(entries) == 8
    assert 'roms/arcade/neogeo.zip' in [item[3] for item in entries]
    assert 'bios_CD_E.bin' not in content and 'Sonic' not in content

    # Ambiguous loose names require a destination. Bad ZIPs cannot be packed.
    sample = fixture_zip('synthetic.bin')
    first('#source').set_input_files({'name': 'neogeo.zip', 'mimeType': 'application/zip', 'buffer': sample})
    first('#cardButton:enabled').wait_for()
    assert first('#save').is_disabled()
    assert page.evaluate('given.has(0) && !marked.has(0)')  # the only required path matches Neo Geo
    first('#cardButton:enabled').wait_for()
    assert first('#pending [data-include="0"]').is_visible()
    first('#pending [data-include="0"]').check()
    assert first('#list [data-include="0"]').is_checked()
    with page.expect_download() as generated:
        first('#save').click()
    with zipfile.ZipFile(generated.value.path()) as archive:
        assert archive.namelist() == ['roms/neogeo/neogeo.zip']
        assert archive.read('roms/neogeo/neogeo.zip') == sample
    counts(3, 2, 1, 1, 0, 0)  # a ZIP download has not modified the card
    first('#reset').click()
    assert first('#profileBox').is_hidden() and first('#count').text_content() == '156 de 156'
    page.evaluate('opened.length = 0')
    scan({'roms/neogeo/game.zip': b'x', 'roms/neogeo/neogeo.zip': sample})
    counts(0, 0, 1, 0, 0, 0)
    assert first('#list [data-pick]').count() == 0 and first('#save').is_disabled()
    assert page.evaluate('opened') == ['SD/roms/neogeo/neogeo.zip']
    scan({'roms/neogeo/Nested/game.zip': b'x'})
    counts(1, 0, 0, 0, 0, 0)
    assert 'roms/neogeo/nested/neogeo.zip' in first('#pending').inner_text()
    assert first('#pending [data-pick]').count() == 0
    scan({'roms/neogeo/game.zip': b'x'})
    with page.expect_file_chooser() as picker:
        first('#pending [data-pick="0"]').click()
    picker.value.set_files({'name': 'neogeo.zip', 'mimeType': 'application/zip',
                            'buffer': fixture_zip('../unexpected.bin')})
    first('#cardButton:enabled').wait_for()
    assert first('#save').is_disabled() and 'excluido' in first('#pending').inner_text()
    first('#reset').click()

    scan({'roms/PC Engine CD/Disc.chd': b'x', 'roms/lynx/one.lnx': b'x',
          'roms/psx/title.pbp': b'x', 'cubegm/bios/SCPH5502.BIN': bytes(524288),
          'roms/nes/test.fds': b'x', 'bios/disksys.rom': bytes(8192)}, '01_MICROSD')
    counts(2, 0, 1, 1, 0, 0)
    assert 'cubegm/bios/syscard3.pce' in first('#pending').inner_text()
    assert 'en bios/disksys.rom' in first('#pending').inner_text()
    first('#advanced summary').first.click()
    assert first('#list #row3').is_visible()
    assert 'MD5 distinto' in first('#row3').text_content()
    scan({'roms/psp/one.iso': b'x', 'roms/cps2/test.zip': b'x'})
    assert page.evaluate("countBy('required')===0 && countBy('resources')>0")
    scan({'fds/test.fds': b'x', 'ps1/title.pbp': b'x'}, 'roms')
    counts(0, 0, 0, 0, 0, 0)
    assert 'Solo has seleccionado roms' in first('#pending').inner_text()
    scan({'roms/cps1/3wonders.zip': b'x', 'roms/pce/game.pce': b'x'})
    counts(0, 0, 0, 0, 0, 0)
    assert first('#pendingCsv').is_disabled()
    scan({'cubegm/bios/placeholder.txt': b'x'})
    assert 'No se han detectado juegos' in first('#profileTitle').inner_text()

    # Java ME works with its built-in synthesizer. Only classes.zip is bundled.
    # Positive SHA-256 cases use test-only digests of zero-filled fixtures.
    first('#reset').click()
    first('#quick > summary').click()
    first('#chooser').select_option(value='j2me')
    assert 'Opcional' in first('#quickOutput').inner_text()
    assert 'sintetizador interno' in first('#quickOutput').inner_text()
    scan({'roms/j2me/demo.jar': b'x'})
    counts(0, 0, 0, 0, 1, 0)
    assert 'classes.zip' in first('#pending').text_content()
    assert 'Roland' not in first('#pending').text_content()
    with page.expect_download() as downloaded:
        first('#pendingCsv').click()
    content = downloaded.value.path().read_text(encoding='utf-8-sig')
    assert 'classes.zip' in content and 'Roland' not in content
    page.evaluate("async()=>{rows[132].sha=await digest256(new ArrayBuffer(rows[132].size))}")
    java = {'roms/j2me/demo.jar': b'x', 'cubegm/bios/classes.zip': bytes(2141133)}
    scan(java)
    counts(0, 0, 0, 0, 0, 1)
    assert first('#pendingCsv').is_disabled()
    assert first('#profileTitle').inner_text() == 'Sin ausencias obligatorias detectadas'
    assert 'timbre' in first('#row131').text_content()
    assert 'Recupera el recurso' not in first('#row131').text_content()
    sound = tmp / 'Roland_SC-55.sf2'
    sound.write_bytes(bytes(3283278))
    first('#source').set_input_files(sound)
    first('#cardButton:enabled').wait_for()
    assert 'SHA-256' in first('#review').inner_text()
    assert page.evaluate("given.get(131).mode==='stop' && !eligible(rows[131]) && !marked.has(131)")
    assert first('#save').is_disabled() and first('#write').is_disabled()
    page.evaluate("async()=>{rows[131].sha=await digest256(new ArrayBuffer(rows[131].size))}")
    first('#reset').click()
    first('#source').set_input_files(sound)
    first('#cardButton:enabled').wait_for()
    assert 'SHA-256 reconocido' in first('#review').inner_text()
    assert first('#save').is_disabled()
    first('#review [data-include="131"]').check()
    with page.expect_download() as generated:
        first('#save').click()
    with zipfile.ZipFile(generated.value.path()) as archive:
        assert archive.namelist() == ['cubegm/bios/Roland_SC-55.sf2']
        assert archive.read(archive.namelist()[0]) == sound.read_bytes()
    scan({**java, 'cubegm/bios/Roland_SC-55.sf2': sound.read_bytes()})
    counts(0, 0, 0, 0, 0, 2)
    assert first('#save').is_disabled() and first('#row131 [data-pick]').count() == 0
    first('#reset').click()

    # Supply a test-only reference in the page to exercise a positive MD5.
    page.evaluate("rows[18].md5.push(window.md5(new ArrayBuffer(8192)))")
    scan({'roms/fds/test.fds': b'x', 'cubegm/bios/disksys.rom': bytes(8192)})
    counts(0, 0, 0, 0, 0, 1)
    assert 'MD5 reconocido' in first('#row18').text_content()
    assert not errors, errors
    assert not requests, requests

    # A local response simulates deployment without contacting the website.
    url = HOME + 'bios/'
    page.route(url, lambda route: route.fulfill(path=HTML, content_type='text/html'))
    page.goto(url)
    first("#advancedMode").click()
    assert first('#detectorLink').get_attribute('href') == HOME
    assert requests == [url], requests
    assert not errors, errors

    def until(expr):
        for _ in range(120):
            if page.evaluate(expr):
                return
            page.wait_for_timeout(40)
        raise AssertionError((expr, first('#message').text_content(), first('#result').text_content(), errors))

    # Use Chromium's own isolated origin-private file system, never the user's card.
    page.evaluate("""async()=>{
      const store=await navigator.storage.getDirectory();
      const root=await store.getDirectoryHandle("Tarjeta de prueba",{create:true});
      const dir=async parts=>{
        let d=root;
        for(const name of parts.split('/'))d=await d.getDirectoryHandle(name,{create:true});
        return d;
      };
      window.allow=false;window.prompts=0;
      root.requestPermission=async()=>{prompts++;return allow?'granted':'denied'};
      window.showDirectoryPicker=async()=>root;
      window.sd=root;
      window.testFile=async(p,x)=>{
        const d=await dir(p.slice(0,p.lastIndexOf('/')));
        const f=await d.getFileHandle(p.split('/').pop(),{create:true});
        const w=await f.createWritable();await w.write(x);await w.close();
      };
      await dir("rootfs");await dir("cubegm/bios");
      await testFile('roms/fds/test.fds','juego de prueba');
      await testFile('cubegm/zhijack.sh','# TreeFrogLNR v1.0.0-rc.4 for SF3500');
      await testFile('frogui/schemes/Retrowave-LNR.ini','');
      rows[18].md5.push(window.md5(new ArrayBuffer(8192)));
      window.biosDir=await dir('cubegm/bios');
    }""")
    first('#cardButton').click()
    until('rootReady && !waiting && card && countBy("required")===1')
    def supply():
        first('#source').set_input_files({'name': 'disksys.rom','mimeType':'application/octet-stream','buffer':bytes(8192)})
        first('#write:enabled').wait_for()
    supply()
    first('#write').click()
    assert 'cubegm/bios/disksys.rom' in first('#writePlan').inner_text()
    first('#cancelWrite').click()
    assert page.evaluate('prompts===0')
    first('#write').click()
    first('#confirmWrite').click()
    until("!waiting && prompts===1")
    assert 'denegado' in first('#result').inner_text()
    assert page.evaluate('''async()=>{for await(const h of biosDir.values())return false;return true}''')
    page.evaluate('window.allow=true')
    first('#write').click()
    first('#confirmWrite').click()
    until("!waiting && prompts===2")
    assert 'verificados · 1' in first('#result').inner_text(),first('#result').inner_text()
    assert page.evaluate('countBy("verified")===1 && !marked.size')
    assert page.evaluate('async()=> (await (await biosDir.getFileHandle("disksys.rom")).getFile()).size===8192')
    page.evaluate('async()=>biosDir.removeEntry("disksys.rom")')
    first('#reset').click()
    first('#cardButton').click()
    until('rootReady && !waiting && card && countBy("required")===1')
    supply()
    first('#write').click()
    page.evaluate('async()=>testFile("cubegm/bios/DISKSYS.ROM","conservar")')
    first('#confirmWrite').click()
    until("!waiting && prompts===3")
    assert 'Ya existían · 1' in first('#result').inner_text(),first('#result').inner_text()
    assert page.evaluate('async()=> (await (await biosDir.getFileHandle("DISKSYS.ROM")).getFile()).text()')=='conservar'
    first('#reset').click()
    # Local-only MIDI banks cannot be written with an unknown fingerprint.
    first('#cardButton').click()
    until('rootReady && !waiting && !!card')
    first('#source').set_input_files(sound)
    until('!waiting && given.has(131)')
    assert first('#write').is_disabled() and first('#save').is_disabled()
    assert page.evaluate('!canInstall(131) && prompts===3')
    page.evaluate("async()=>{rows[131].sha=await digest256(new ArrayBuffer(rows[131].size))}")
    first('#reset').click()
    first('#cardButton').click()
    until('rootReady && !waiting && !!card')
    first('#source').set_input_files(sound)
    until('!waiting && given.has(131)')
    first('#review [data-include="131"]').check()
    first('#write').click()
    assert 'cubegm/bios/Roland_SC-55.sf2' in first('#writePlan').inner_text()
    first('#confirmWrite').click()
    until('!waiting && prompts===4')
    assert page.evaluate("findOnCard(rows[131]).mode==='ok' && !canInstall(131) && !marked.size")
    first('#reset').click()
    page.evaluate('async()=>sd.removeEntry("rootfs",{recursive:true})')
    first('#cardButton').click()
    until('!waiting && !!card')
    assert page.evaluate('!rootReady') and first('#write').is_disabled()
    first('#quick > summary').click()
    first('[data-quick="ps1"]').click()
    assert 'cubegm/bios/scph5501.bin' in first('#quickOutput').inner_text()
    assert first('#quickOutput a').get_attribute('href').endswith('#sha1-0555c6fae890')
    first('#reset').click()
    first('#source').set_input_files({'name':'neogeo.zip','mimeType':'application/zip','buffer':sample})
    first('#cardButton:enabled').wait_for()
    assert first('#hints select').is_visible()
    assert not errors,errors
    assert requests == [url],requests



if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as work, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROME_BIN'),
                                     args=['--no-sandbox', '--disable-gpu'])
        ctx = browser.new_context(accept_downloads=True)
        ctx.route('**/*', lambda route: route.abort() if route.request.url.startswith('http') else route.continue_())
        smoke(ctx, Path(work))
        folder = Path(work) / '02_INFO-TOOLS'
        folder.mkdir(exist_ok=True)
        local = folder / HTML.name
        local.write_bytes(HTML.read_bytes())
        page = ctx.new_page()
        page.goto(local.as_uri())
        assert page.locator('#detectorLink').get_attribute('href') == './TreeFrogLNR-Detector-Web.html'
        assert page.locator('[data-pdf="Inicio"]').first.get_attribute('href') == './TreeFrogLNR-Inicio.pdf'
        page.close()
        browser.close()
    print('OK · standalone BIOS Manager, SD diagnostics, filters, ZIP, CSV, offline links')

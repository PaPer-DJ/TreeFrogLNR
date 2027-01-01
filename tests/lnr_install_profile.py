"""Prueba de instalación y actualización con python3 tests/lnr_install_profile.py [FUENTES_UI]."""
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'tools/clean-base'))
import rc3
import stable
import idioma


def rejected(fn, data):
    try:
        fn(data)
    except ValueError:
        return
    raise AssertionError(data)


template = (ROOT/'sdcard'/rc3.SETTINGS).read_bytes()
assert [s for s in template.splitlines() if s.startswith(b'icon_pack=')] == [b'icon_pack=default']
assert (ROOT/'assets/system-icons/ps1.png').is_file()
origin = template.replace(b'icon_pack=default', b'icon_pack=Pixel_by_Jeltron')
profile = rc3.sf3500_settings(origin)
assert profile == template
assert rc3.sf3500_settings(profile) == profile
assert rc3.sf3500_settings(b'language=fr_FR\r\nstyle=vertical') == (
    b'language=fr_FR\r\nstyle=vertical\r\nicon_pack=default\r\n')
assert rc3.sf3500_settings(b'icon_pack=Cosy_by_KyleBing\nlanguage=\n') == (
    b'icon_pack=default\nlanguage=es_ES\n')
for duplicate in (b'icon_pack=X\n', b'language=it_IT\n'):
    rejected(rc3.sf3500_settings, profile + duplicate)

published = ROOT/'dist'/rc3.UPDATE
assert rc3.checksum(published) == rc3.PUBLIC_RC3
with zipfile.ZipFile(published) as z:
    paths = set(rc3.b.zip_items(z, '01_INSTALAR/'))
    legacy = z.read('01_INSTALAR/'+rc3.SPANISH)
    original_tools = rc3.b.zip_items(z, rc3.TOOLS_DIR)
rc3.check_overlay(paths)
assert rc3.SETTINGS not in paths
rejected(rc3.check_overlay, sorted(paths)[1:] + [rc3.SETTINGS.upper()])
rejected(rc3.check_overlay, (paths - {rc3.SPANISH}) | {'frogui/lang/builtin/es_ES.json'})
rc3.check_language(legacy, True)
rejected(idioma.validate, legacy)
rejected(lambda data: rc3.check_language(data, True), legacy+b'\n')
rc3.check_delta(rc3.b.DELTA, True)
rejected(lambda changed: rc3.check_delta(changed, False), rc3.b.DELTA)
rejected(lambda changed: rc3.check_delta(changed, True), rc3.b.DELTA | {rc3.SPANISH})

# Solo la preparación de 01_INSTALAR necesita los fuentes de UI.
choices = [Path(sys.argv[1])] if len(sys.argv)>1 else [ROOT/'frogui', ROOT.parent/'ui', ROOT.parent/'FrogUI']
ui = next((p for p in choices if (p/'lang/builtin/en_US.json').is_file()), None)
if ui is None:
    raise SystemExit('Indica la ruta de TreeFrogLNR-UI para probar la preparación de 01_INSTALAR')
english = (ui/'lang/builtin/en_US.json').read_bytes()
spanish = (ui/'lang/builtin/es_ES.json').read_bytes()
language = idioma.read_pack(spanish, 'es_ES.json')
assert idioma.validate(spanish) == idioma.contract(idioma.read_pack(english, 'en_US.json'))

def encode(data):
    return json.dumps(data, ensure_ascii=False).encode('utf-8')

idioma.validate(b'\xef\xbb\xbf'+encode(language)+b'\r\n')
for key in ('_default.font_name','pico.menu.resume','legend.select','app.activity'):
    rejected(idioma.validate, encode({k:v for k,v in language.items() if k != key}))
for value in ('', ' \t ', None, 42, 'Texto anterior'):
    rejected(idioma.validate, encode(dict(language, **{'pico.menu.resume':value})))
for value in ('%d %s %d', '%s %d', '%s %d %d %u', '%s %d %d %', '%s %d %ld', '%s %n %d'):
    rejected(idioma.validate, encode(dict(language, **{'remap.press':value})))
for bad in (b'', b'[]', b'\xff', spanish[:-4], spanish+b'x',
            b'{"a":"uno","a":"dos"}', b'{"":"v"}', b'{"v":"\\u00e1"}',
            b'{"v":"x"}'+b' '*32758, encode({'a'*80:'v'}), encode({str(i):'x' for i in range(321)})):
    rejected(lambda data: idioma.read_pack(data, 'prueba'), bad)

# Reproducir la preparación real de Update con binarios de prueba.
with tempfile.TemporaryDirectory() as work:
    root = Path(work)
    out = root/'01_INSTALAR'
    assets = ROOT/'assets/lnr'
    shutil.copytree(ui/'lang/builtin',root/'lang/builtin')
    en_file = root/'lang/builtin/en_US.json'
    es_file = root/'lang/builtin/es_ES.json'
    for path in ('core.so', 'picoarch', 'picoarch_hi'):
        (root/path).write_bytes(b'test\n')
    cmd = ['sh', ROOT/'tools/preparar_beta_lnr.sh', out, root,
           root/'core.so', root, assets/'xgame-logo.bmp', assets]
    changed = encode(dict(idioma.read_pack(english, 'en_US.json'), **{'remap.press':'%d %s'}))
    for en, es in ((b'',spanish), (english,b''), (english,legacy), (changed,spanish)):
        en_file.write_bytes(en)
        es_file.write_bytes(es)
        assert subprocess.run(cmd, capture_output=True).returncode != 0 and not out.exists()
    en_file.write_bytes(english)
    subprocess.run(cmd, check=True)
    assert set(rc3.hashes(rc3.snapshot(out)[0])) == set(stable.MANAGED)
    copied = out/rc3.SPANISH
    assert copied.read_bytes() == spanish
    data={n:(out/n).read_bytes() for n in stable.MANAGED}
    assert data[rc3.SETTINGS]==template
    assert b'favorites_first=on' in template.splitlines()
    assert b'file_cache=on' in template.splitlines()
    assert data['frogui/lang/builtin/es_ES.json']==spanish
    real = stable.check_update(ROOT/'dist'/stable.UPDATE)
    for binary in ('cubegm/cores/frogui_libretro.so','cubegm/picoarch','cubegm/picoarch_hi'):
        assert data[binary] == b'test\n'
        data[binary] = real[binary]
    stable.validate(data)
    for k in (rc3.SPANISH,rc3.SETTINGS,'frogui/lang/builtin/es_ES.json','frogui/lang/builtin/en_US.json'):
        rejected(stable.validate,{**data,k:b'{}'})
    assert all('rockbox' not in n.lower() for n in data)
    stable.check_update(ROOT/'dist'/stable.UPDATE)
print(f'OK · 1.0.0, español completo ({len(language)} entradas), Default (Cosy) y Favoritos primero')

#!/usr/bin/env python3
"""CLEAN-Base 1.0 RC3. Construcción local a partir de las tres RC2 originales."""
from pathlib import Path
import re, json, csv, io, shutil, tempfile, subprocess, zipfile, argparse, concurrent.futures
import rc2 as b
import idioma
from rc2 import need, sha, checksum, text, SD, TOOLS_DIR, DOCS_DIR, LICENSES, FIRST, VERIFY
VER='v1.0.0-rc.3'
UPDATE=b.UPDATE.replace(b.VER,VER)
PINS={'01':'0053df9cd3bc8d709bc9f6efeec8a58eeb16fc7f8373dcdc9e0b57d5250b9e63',
      '02':'ca8e739a1d3efba354d32a5bc988f1a9aa0ecf89a56df2c6b0049d8348b0a0b4',
      '03':'5509993ec68a7b737c4adac1b5f11a2ed0bbaba8d96a886137c500003b85c05a'}
UPDATE_PIN='014ae9ad0ea2737bfa4ce5adf17cae8db53d5c379cd5b4acc1f5b67a048602a5'
PUBLIC_RC3='b39879b140bd6995875c24eaca9f6b4327ebfd5808118d911b59de2577ed200e'
PUBLIC_RC3_ES='912374ea7164af504926ed93b16e2329451cc16effc3062eb3f7d77a7218596a'
SETTINGS='frogui/settings.txt'
SPANISH=idioma.SPANISH
OMIT={'cubegm/bios/Roland_SC-55.sf2':'fca3e514b635a21789d4224e84865d2954a2a914d46b64aa8219ddb565c44869',
      'cubegm/bios/vice/README.txt':'e08a7defc1e7abdac138a7b2a235722a352e0dee0d38f1112b037869d10681bf',
      'cubegm/bios/vice/vicerc-dump-C64':'fd343e6c1703082893386d56faeac1ba30e6ea78b003ef9da9248c4d172c7b8b'}
def name(r,v=VER):
    return 'TreeFrogLNR-CLEAN-Base-SF3500-Rev'+r+'-'+v+'.7z'
def snapshot(sd):
    files=[]; dirs=[]
    for p in sorted(sd.rglob('*')):
        need(not p.is_symlink(),'Enlace inesperado '+str(p))
        n=p.relative_to(sd).as_posix()
        if p.is_file(): files.append([n,p.stat().st_size,checksum(p)])
        elif p.is_dir(): dirs.append(n)
        else: raise ValueError(n)
    need(len({p.lower() for p in dirs+[f[0] for f in files]})==len(files)+len(dirs),'Colisión FAT32')
    return sorted(files),sorted(dirs)
def hashes(files):
    return {f:h for f,_,h in files}
def manifest(files):
    return ''.join(h+'  '+n+'\n' for n,_,h in files).encode()
def dataset(v):
    return json.loads(re.search('id="dataset">(.+?)</script>',v)[1])
def check_card(stage):
    f,d=snapshot(stage/SD)
    docs=stage/DOCS_DIR
    need(manifest(f)==(docs/'MICROSD.sha256').read_bytes(),'Manifiesto no coincide')
    need(set(p+'/' for p in d)==set((docs/'CARPETAS.txt').read_text(encoding='utf-8-sig').splitlines()),'Directorios')
    v=dataset((stage/VERIFY).read_text(encoding='utf-8'))
    need(sorted(v['files'])==f and sorted(v['dirs'])==d,'Verificador incoherente')
    return f,d
def sf3500_settings(data):
    """Perfil de fábrica. Solo se aplica a una CLEAN-Base en preparación."""
    template=(b.PROJECT/'sdcard'/SETTINGS).read_bytes().splitlines()
    icons=[line for line in template if line.startswith(b'icon_pack=')]
    need(icons==[b'icon_pack=default'],'Falta Default (Cosy) en la plantilla')
    eol=b'\r\n' if b'\r\n' in data else b'\n'
    for default in (icons[0],b'language=es_ES'):
        key=default.split(b'=')[0]+b'='
        pattern=rb'(?m)^'+key+rb'([^\r\n]*)'
        values=re.findall(pattern,data)
        need(len(values)<=1,'Clave duplicada en '+SETTINGS+' · '+key.decode())
        if not values:
            if data and not data.endswith(b'\n'): data+=eol
            data+=default+eol
        elif key==b'icon_pack=' or not values[0].strip():
            data=re.sub(pattern,default,data)
    return data

def check_overlay(paths):
    need(all(n.casefold()!=SETTINGS for n in paths),'Update no debe reemplazar '+SETTINGS)
    need(SPANISH in paths,'Falta '+SPANISH)
    need(len(paths)==12 and not set(paths)&set(OMIT),'Update incorrecto')

def check_delta(changes,original_rc3):
    expected=b.DELTA if original_rc3 else b.DELTA|{SPANISH}
    need(changes==expected,'Cambios inesperados en el contenido de Update')

def check_language(data,original_rc3):
    if original_rc3:
        # Única excepción para reproducir los bytes del Update histórico.
        need(sha(data)==PUBLIC_RC3_ES,'Idioma histórico modificado')
    else:
        idioma.validate(data)

def build_card(r,cache,overlay,tmp,*,original_rc3=False):
    check_language((overlay/SPANISH).read_bytes(),original_rc3)
    src=cache/name(r,b.VER)
    need(checksum(src)==PINS[r],'Rev'+r+' de entrada incorrecta')
    out=tmp/(r+'.7z')
    need(not out.exists(),'La carpeta de trabajo debe estar vacía')
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        stage=Path(folder)
        subprocess.run([b.ARCHIVER,'x',src,'-o'+folder,'-bd','-bso0'],check=True)
        old,dirs=check_card(stage)
        need(dataset((stage/VERIFY).read_text())['tag']==b.TAGS[r],'Perfil Rev'+r)
        sd=stage/SD
        for n,h in OMIT.items():
            need(checksum(sd/n)==h,n)
            (sd/n).unlink()
        patch=hashes(snapshot(overlay)[0])
        check_overlay(patch)
        prev=hashes(old)
        need(patch.keys()<=prev.keys(),'Rutas ajenas a la base')
        changed={n for n,h in patch.items() if h!=prev[n]}
        check_delta(changed,original_rc3)
        for n in patch:
            shutil.copyfile(overlay/n,sd/n)
        check_language((sd/SPANISH).read_bytes(),original_rc3)
        # Los ajustes de fábrica nunca forman parte de 01_INSTALAR.
        if not original_rc3:
            cfg=sd/SETTINGS
            profile=sf3500_settings(cfg.read_bytes())
            patch[SETTINGS]=sha(profile)
            if patch[SETTINGS]!=prev[SETTINGS]:
                cfg.write_bytes(profile)
                changed.add(SETTINGS)
        # PPSSPP incluido. Mantener el destino vacío en las tarjetas nuevas.
        (sd/'roms/psp').mkdir(exist_ok=True)
        new,dd=snapshot(sd)
        need(hashes(new)=={**{n:h for n,h in prev.items() if n not in OMIT},**patch},'Cambio imprevisto')
        need(set(dd)==set(dirs)|{'roms/psp'},'Carpetas')
        need({n for n,_,h in new if prev[n]!=h}==changed,'Cambios inesperados en la base')
        print('Validada Rev'+r,len(new),len(dd),flush=True)
        b.add_block(out,stage,[SD.strip('/')],'48m')
        shutil.rmtree(sd)
        shutil.copytree(stage,tmp/r)
        (tmp/(r+'.json')).write_text(json.dumps([new,dd,checksum(out)],ensure_ascii=False))
        print('Comprimida Rev'+r,flush=True)
def cards(cache,overlay,tmp,workers=1,*,original_rc3=False):
    tmp.mkdir(parents=True,exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(lambda rev:build_card(rev,cache,overlay,tmp,original_rc3=original_rc3),PINS))

def history():
    s=(b.PROJECT/'CHANGELOG.md').read_text(encoding='utf-8')
    s=s[s.index('## TreeFrogLNR '+VER):s.index('# Historial original de TreeFrogUI')]
    s=re.sub(r'(?m)^#{2,3} ','',s.replace('**','').replace(chr(96),''))
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (\2)',s)
    need(all(f'beta.{k}' in s for k in range(1,6)) and b.VER in s,'Historial incompleto')
    return text("TreeFrogLNR  ·  Historial de versiones para SF3500\nLaNaveRETRO\n\n"+s.strip()+'\n')
def make_update(cache,overlay,out,*,original_tools=None):
    new={n:(overlay/n).read_bytes() for n,_,_ in snapshot(overlay)[0]}
    check_overlay(new)
    check_language(new[SPANISH],original_tools is not None)
    old_zip=cache/b.UPDATE
    need(checksum(old_zip)==UPDATE_PIN,'Update RC2 incorrecto')
    with zipfile.ZipFile(old_zip) as z:
        old=b.zip_items(z,'')
    entries={k:v for k,v in old.items() if k.startswith(LICENSES)}
    entries['00_LEEME.txt']=text((b.PROJECT/'docs/lnr/LEEME.txt').read_text(encoding='utf-8'))
    entries[DOCS_DIR+'CHANGELOG.txt']=history()
    tools=b.tools() if original_tools is None else original_tools
    entries.update({TOOLS_DIR+n:v for n,v in tools.items()})
    need(set(new)=={n[len('01_INSTALAR/'):] for n in old if n.startswith('01_INSTALAR/')},'Rutas de Update')
    check_delta({n for n in new if new[n]!=old['01_INSTALAR/'+n]},original_tools is not None)
    entries.update({'01_INSTALAR/'+n:v for n,v in new.items()})
    entries['SHA256SUMS.txt']=''.join(sha(v)+'  '+n+'\n' for n,v in sorted(entries.items())).encode()
    need(set(entries)==set(old),'Update contiene entradas imprevistas')
    with zipfile.ZipFile(out/UPDATE,'x') as z:
        for n,v in sorted(entries.items()):
            item=zipfile.ZipInfo(b.safe(n),(2026,12,31,0,0,0))
            item.external_attr=(0o100755 if n in {'01_INSTALAR/cubegm/'+k for k in ['picoarch','picoarch_hi','zhijack.sh']} else 0o100644)<<16
            z.writestr(item,v,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    with zipfile.ZipFile(out/UPDATE) as z:
        need(not z.testzip() and b.zip_items(z,'')==entries,'Update defectuoso')
    return checksum(out/UPDATE)

def notices(folder,files):
    source=folder/'_03_PROCEDENCIA.csv'
    rows=list(csv.reader(io.StringIO(source.read_text(encoding='utf-8-sig')),delimiter=';'))
    for row in rows[1:]:
        need(checksum(folder/b.safe(row[2]))==row[3],row[2])
    need(len(rows)==273,'Documentos históricos incompletos')
    p=folder/'_00_INDICE.html'
    s=p.read_text(encoding='utf-8')
    s=s.replace(b.VER,VER,1).replace('Consulta los avisos conservados de la auditoría.','La RC3 omite el banco MIDI de Roland. La nota de VICE se conserva como referencia histórica. Consulta los avisos de la auditoría.')
    p.write_text(s,encoding='utf-8')
    p=folder/'_01_PENDIENTES.txt'
    s=p.read_text(encoding='utf-8-sig')
    s=s.replace('TREEFROGLNR   /','''NOTA DE LA RC3 · 31/12/2026
La lista que sigue describe la RC1. La microSD de la RC3 ya no contiene
Roland_SC-55.sf2, vice/README.txt ni vice/vicerc-dump-C64. El documento
02_NUCLEOS/vice_x64/SD-ROMs-C64.txt se conserva como referencia histórica.
No tienes que instalar esas ROM para iniciar un programa sencillo de C64.
Algunas unidades de disco y periféricos pueden necesitar otros archivos.
La retirada del banco no cambia las licencias de los demás componentes.

TREEFROGLNR   /''',1)
    p.write_bytes(text(s))
    p=folder/'_02_NUCLEOS.csv'
    rows=list(csv.reader(io.StringIO(p.read_text(encoding='utf-8-sig')),delimiter=';'))
    rows[0][3]='Documentos en 04_LICENCIAS'
    hs=hashes(files)
    need(len(rows)==87,'Faltan módulos')
    for row in rows[1:]:
        h=hs['cubegm/cores/'+row[0]]
        if row[0]=='frogui_libretro.so': row[1]=h
        need(row[1]==h,row[0])
    buf=io.StringIO()
    csv.writer(buf,delimiter=';',lineterminator='\r\n').writerows(rows)
    p.write_bytes(buf.getvalue().encode('utf-8-sig'))

def verifier(file,r,fs,ds):
    s=file.read_text(encoding='utf-8');v=dataset(s)
    need(v['tag']==b.TAGS[r] and set(hashes(v['files']))-set(hashes(fs))==set(OMIT),'Verificador de entrada')
    v.update(files=fs,dirs=ds)
    for k,t in b.TAGS.items(): v['bases'][t]['filename']=name(k)
    match=re.search(r'id="dataset">(.+?)</script>',s)
    s=s[:match.start(1)]+json.dumps(v,ensure_ascii=False,separators=(',',':'))+s[match.end(1):]
    s=s.replace('1.0 RC2','1.0 RC3')
    s=re.sub(r'[\d.]+ archivos y \d+ carpetas',f'{len(fs):,} archivos y {len(ds)} carpetas'.replace(',','.'),s)
    s=re.sub(r'\d+,\d MiB &nbsp;',f'{sum(x[1] for x in fs)/1048576:.1f}'.replace('.',',')+' MiB &nbsp;',s)
    need('1.0 RC3' in s and 'rc.2.7z' not in s and '354 carpetas' in s,'Verificador incorrecto')
    file.write_text(s,encoding='utf-8')
def extra(stage,r,fs,ds,h,*,original_tools=None):
    doc=stage/DOCS_DIR
    notices(stage/LICENSES,fs)
    verifier(stage/VERIFY,r,fs,ds)
    first=(b.HERE/'primero-rc3.txt').read_text(encoding='utf-8')
    (stage/FIRST).write_bytes(text(first.replace('@@REV@@',r).replace('@@BASE@@',b.NAMES[r])))
    tools=b.tools() if original_tools is None else original_tools
    for n,v in tools.items():(stage/TOOLS_DIR/n).write_bytes(v)
    (doc/'MICROSD.sha256').write_bytes(manifest(fs))
    (doc/'CARPETAS.txt').write_bytes(('\r\n'.join(sorted(n+'/' for n in ds))+'\r\n').encode())
    (doc/'CHANGELOG.txt').write_bytes(history())
    p=doc/'PROCEDENCIA.txt'
    old=p.read_text(encoding='utf-8-sig')
    info=old[:old.index('Paquete anterior')].replace(b.VER,VER)
    info+=f"""Paquete anterior     {name(r,b.VER)}
SHA-256              {PINS[r]}
Actualización LNR    {UPDATE}
SHA-256              {h}
Distribución         https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-v1.0.0-rc.3
Interfaz             https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/ad7959b38ac6d53fda8e620773c5874a7b5a6213
PicoArch de partida  https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3

La RC3 mantiene el firmware de esta revisión, los emuladores, Rockbox
y MuPDF. Actualiza la versión del menú, el lanzador, PicoArch y la guía
de bolsillo. Incluye la carpeta vacía roms/psp. Las 27 exclusiones de
núcleos de fábrica están en 27_CORES_OMITIDOS.txt.

Archivos de la RC2 que se omiten en la nueva microSD
  cubegm/bios/Roland_SC-55.sf2    Banco MIDI opcional para Java ME.
  cubegm/bios/vice/README.txt     Texto histórico en 04_LICENCIAS.
  cubegm/bios/vice/vicerc-dump-C64    Volcado generado por VICE.

Total de la tarjeta  {len(fs)} archivos y {len(ds)} directorios
Tamaño lógico        {sum(n for _,n,_ in fs)} bytes
Manifiesto SHA-256   {sha(manifest(fs))}

"""
    if original_tools is None:
        info+='El perfil inicial de SF3500 usa Default (Cosy) y español si no había\nidioma. Update no instala ni reemplaza frogui/settings.txt.\n\n'
    p.write_bytes(text(info+old[old.index('Las rutas de 03_DOCS'):]))
    need(b.content(doc)==b.DOCS and b.content(stage/TOOLS_DIR)==b.TOOLS,'Carpetas incorrectas')
def pack(r,tmp,out,h,*,original_tools=None):
    fs,ds,digest=json.loads((tmp/(r+'.json')).read_text())
    target=out/name(r);raw=tmp/(r+'.7z')
    need(checksum(raw)==digest and not target.exists(),name(r))
    # Impedir que un bloque de microSD anterior se reutilice con un Update nuevo.
    need(checksum(out/UPDATE)==h,'Update distinto al preparado')
    need((h==PUBLIC_RC3)==(original_tools is not None),'Perfil histórico incoherente')
    with zipfile.ZipFile(out/UPDATE) as z:
        data=z.read('01_INSTALAR/'+SPANISH)
        check_language(data,original_tools is not None)
        need(hashes(fs).get(SPANISH)==sha(data),'El idioma de CLEAN-Base difiere de Update')
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        stage=Path(folder)/'extra'
        shutil.copytree(tmp/r,stage)
        extra(stage,r,fs,ds,h,original_tools=original_tools)
        shutil.copyfile(raw,target)
        b.add_block(target.resolve(),stage,[TOOLS_DIR[:-1],DOCS_DIR[:-1],LICENSES[:-1],FIRST,VERIFY],'16m')
        subprocess.run([b.ARCHIVER,'t',target,'-bd','-bso0'],check=True)
        dst=Path(folder)/'prueba'
        subprocess.run([b.ARCHIVER,'x',target,'-o'+str(dst),'-bd','-bso0'],check=True)
        need(check_card(dst)==(fs,ds),'Error de extracción')
        need(b.content(dst)==b.content(stage)|{SD[:-1]},'Estructura')
        for p in stage.rglob('*'):
            if p.is_file():need(checksum(p)==checksum(dst/p.relative_to(stage)),str(p))
        print('OK · Rev'+r,len(fs),len(ds),checksum(target),flush=True)
def finalize(tmp,out,h,*,original_tools=None):
    for r in PINS: pack(r,tmp,out,h,original_tools=original_tools)
    (out/'SHA256SUMS.txt').write_text(''.join(checksum(out/n)+'  '+n+'\n' for n in [*(name(r) for r in PINS),UPDATE]),encoding='ascii')
def import_update(cache,update,out,work,*,original_tools=None):
    """Check all records against a regenerated Update. ZIP encoders can vary by OS."""
    need(update.name==UPDATE, 'Nombre de Update')
    if original_tools is not None:
        need(checksum(update)==PUBLIC_RC3,'Solo se admite el Update original de RC3')
    overlay=work/'overlay'
    overlay.mkdir()
    with zipfile.ZipFile(update) as z:
        data=b.zip_items(z,'')
        need(len(data)==len(z.namelist()) and not z.testzip(),'ZIP incorrecto')
        inner=b.zip_items(z,'01_INSTALAR/')
        check_overlay(inner)
        check_language(inner[SPANISH],original_tools is not None)
        for n,v in inner.items():
            dest=overlay/b.safe(n)
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(v)
    make_update(cache,overlay,work,original_tools=original_tools)
    with zipfile.ZipFile(work/UPDATE) as check:
        need(b.zip_items(check,'')==data,'Contenido de Update diferente del publicado')
    target=out/UPDATE
    need(not target.exists(),'El ZIP de salida ya existe')
    shutil.copyfile(update,target)
    return overlay,checksum(target)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','out'): p.add_argument('--'+key,type=Path,required=True)
    inputs=p.add_mutually_exclusive_group(required=True)
    inputs.add_argument('--overlay',type=Path,help='01_INSTALAR para bases nuevas con Default (Cosy)')
    inputs.add_argument('--update',type=Path,help='El ZIP oficial de RC3 reproduce el perfil y las herramientas originales')
    p.add_argument('--workers',type=int,choices=[1,2,3],default=1)
    a=p.parse_args()
    a.out.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory() as w:
        tmp=Path(w)
        original_tools=None
        if a.update:
            if checksum(a.update)==PUBLIC_RC3:
                # La reconstrucción histórica no usa las herramientas actuales de la rama.
                with zipfile.ZipFile(a.update) as z:
                    original_tools=b.zip_items(z,TOOLS_DIR)
                    need(set(original_tools)==b.TOOLS,'Herramientas de RC3 incompletas')
            overlay,h=import_update(a.cache,a.update,a.out,tmp,original_tools=original_tools)
        else:
            overlay=a.overlay
            h=make_update(a.cache,overlay,a.out)
        cards(a.cache.resolve(),overlay,tmp,a.workers,original_rc3=original_tools is not None)
        finalize(tmp,a.out,h,original_tools=original_tools)
if __name__=='__main__':main()

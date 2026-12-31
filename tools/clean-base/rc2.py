#!/usr/bin/env python3
"""Package the three SF3500 profiles from the pinned CLEAN-Base RC1 and RC2 Update."""
from pathlib import Path, PurePosixPath
import argparse, csv, hashlib, io, json, os, re, shutil, subprocess, tempfile, zipfile

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]
VER = 'v1.0.0-rc.2'
PRIOR = 'v1.0.0-rc.1'
OLD = 'https://github.com/PaPer-DJ/TreeFrogLNR/releases/download/lnr-'+PRIOR+'/'
HASHES = {'01':'f835910382fc12dfd2c285007f84ed6c8f4b8578aa76434ac8af1d545b016a95',
          '02':'0cb87c968fa11958304e8889e71342e5b1d7332f3eb5a75ed0bec4e269082905',
          '03':'3b0bc631a9615dcca73a9ac42482e4b28d6be4514a44449f76288c474fcea511'}
NAMES = {'01':'estándar','02':'v1.1','03':'v1.1 b'}
TAGS = {'01':'STD','02':'A','03':'B'}
TOOLS = {'TreeFrogLNR-Detector-Web.html','TreeFrogLNR-BIOS-Manager.html',
         'TreeFrogLNR-Inicio.pdf','TreeFrogLNR-Manual.pdf'}
DOCS = {'27_CORES_OMITIDOS.txt','CARPETAS.txt','MICROSD.sha256','PROCEDENCIA.txt','CHANGELOG.txt'}
DELTA = {'cubegm/zhijack.sh','cubegm/cores/frogui_libretro.so','cubegm/picoarch',
         'cubegm/picoarch_hi','roms/Ebook/TreeFrogLNR-Guia.pdf'}
SD = '01_MICROSD/'
TOOLS_DIR = '02_INFO-TOOLS/'
DOCS_DIR = '03_DOCS/'
LICENSES = '04_LICENCIAS/'
FIRST = '_01_LEEME-README.txt'
VERIFY = '_02_VERIFICAR.html'
UPDATE = f'TreeFrogLNR-Update-SF3500-{VER}.zip'
ARCHIVER = shutil.which('7zz') or shutil.which('7za') or shutil.which('7z')
STAMP = 1798675200

def need(ok, why):
    if not ok:
        raise ValueError(why)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def checksum(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1<<20),b''):
            h.update(chunk)
    return h.hexdigest()

def text(s):
    return s.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8-sig')

def safe(n):
    need(n and not n.startswith('/') and '\\' not in n and ':' not in n
         and not set(n.rstrip('/').split('/')) & {'..','.',''}, n)
    return n

def zip_items(z, folder):
    return {safe(n)[len(folder):]:z.read(n) for n in z.namelist()
            if n.startswith(folder) and not n.endswith('/')}

def content(root):
    return {p.name for p in root.iterdir()}

def name(rev):
    return f'TreeFrogLNR-CLEAN-Base-SF3500-Rev{rev}-{VER}.7z'

def get(rev,cache,offline):
    p=cache/f'TreeFrogLNR-CLEAN-Base-SF3500-Rev{rev}-{PRIOR}.zip'
    if not p.is_file():
        need(not offline,'Falta '+p.name)
        tmp=p.with_suffix('.partial')
        subprocess.run(['curl','--fail','--silent','--show-error','--location',
                        '--proto','=https','--retry','3','--max-time','600','-o',tmp,OLD+p.name],check=True)
        need(checksum(tmp)==HASHES[rev],p.name)
        tmp.replace(p)
    need(checksum(p)==HASHES[rev],'Base alterada '+p.name)
    return p

def extract_card(pkg,stage,overlay,rev):
    old={n:h for h,n in (ln.split('  ',1) for ln in
          pkg.read('02_INFO-TOOLS/MICROSD.sha256').decode('utf-8-sig').splitlines())}
    changed=set()
    files=[]
    paths={safe(n)[len(SD):] for n in pkg.namelist() if n.startswith(SD) and not n.endswith('/')}
    need(set(old)==paths and set(overlay)<=paths, 'Rutas incorrectas')
    dirs=[]
    for n in pkg.namelist():
        if not n.startswith(SD) or n==SD:
            continue
        p=stage/safe(n)
        k=n[len(SD):]
        if n.endswith('/'):
            dirs.append(k.rstrip('/'))
            p.mkdir(exist_ok=True,parents=True)
            continue
        b=pkg.read(n)
        need(sha(b)==old[k],n)
        if k in overlay:
            if b!=overlay[k]:
                changed.add(k)
            b=overlay[k]
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(b)
        files.append([k,len(b),sha(b)])
    need(changed==DELTA, 'Cambios inesperados en la tarjeta '+str(changed))
    need(len(dirs)==353 and len(files)=={'01':3676,'02':3677,'03':3670}[rev],'Conteo incorrecto')
    return files,dirs

def add_block(archive,stage,items,mem):
    # Store separate solid blocks so users can open the manuals quickly.
    need(ARCHIVER, 'Instala 7-Zip')
    need(archive.is_absolute(),str(archive))
    for f in items:
        p=stage/f
        for o in [p,*p.rglob('*')]:
            os.chmod(o,0o755 if o.is_dir() else 0o644)
            os.utime(o,(STAMP,STAMP))
    subprocess.run([ARCHIVER,'a','-t7z',archive,'-mx=7','-md='+mem,'-mmt=2',
                    '-ms=on','-mqs=on','-mtc=off','-mta=off','-mtm=off','-bd','-bso0',
                    *items],cwd=stage,check=True)


UI = '14886751046479fdadedc315c7207afeb95c7f6f'

def changelog():
    s=(PROJECT/'CHANGELOG.md').read_text(encoding='utf-8')
    s=s[s.index('## TreeFrogLNR '+VER):s.index('# Historial original de TreeFrogUI')]
    s=re.sub(r'(?m)^#{2,3} ','',s.replace('**','').replace(chr(96),''))
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (\2)',s)
    need(all(f'beta.{k}' in s for k in range(1,6)) and PRIOR in s,'Historial incompleto')
    return text("TreeFrogLNR  ·  Historial de versiones para SF3500\nLaNaveRETRO\n\n"+s.strip()+'\n')

def tools():
    return {f:(PROJECT/('tools' if f.endswith('.html') else 'docs/lnr')/f).read_bytes() for f in TOOLS}

def make_update(overlay,out):
    need(out.name==UPDATE and len(overlay)==12,'Update incorrecto')
    previous=PROJECT/'dist'/UPDATE.replace(VER,PRIOR)
    with zipfile.ZipFile(previous) as z:
        old=zip_items(z,'01_INSTALAR/')
        need(old.keys()==overlay.keys() and {k for k in old if old[k]!=overlay[k]}==DELTA,'Overlay no válido')
        licenses=zip_items(z,'03_LICENCIAS/')
    entries={'00_LEEME.txt':text((PROJECT/'docs/lnr/LEEME.txt').read_text(encoding='utf-8')),
             DOCS_DIR+'CHANGELOG.txt':changelog()}
    for prefix,data in [('01_INSTALAR/',overlay),(LICENSES,licenses),(TOOLS_DIR,tools())]:
        entries.update({prefix+safe(n):b for n,b in data.items()})
    entries['SHA256SUMS.txt']=''.join(sha(b)+'  '+n+'\n' for n,b in sorted(entries.items())).encode()
    with zipfile.ZipFile(out,'w') as z:
        for n,b in sorted(entries.items()):
            entry=zipfile.ZipInfo(n,(2026,12,31,0,0,0))
            entry.external_attr=(0o100755 if n in {'01_INSTALAR/cubegm/'+k for k in ['picoarch','picoarch_hi','zhijack.sh']} else 0o100644)<<16
            z.writestr(entry,b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)

def read_update(path):
    need(path.name==UPDATE,'Nombre de Update incorrecto')
    with zipfile.ZipFile(path) as z:
        data=zip_items(z,'')
        need(len(data)==len(z.namelist()),'Entrada no prevista o duplicada')
        manifest=data.pop('SHA256SUMS.txt').decode()
        need(manifest==''.join(sha(b)+'  '+n+'\n' for n,b in sorted(data.items())),'Huellas de Update')
        need(zip_items(z,TOOLS_DIR)==tools() and zip_items(z,DOCS_DIR)=={'CHANGELOG.txt':changelog()},'Documentos de Update')
        need(zip_items(z,LICENSES) and data['00_LEEME.txt']==text((PROJECT/'docs/lnr/LEEME.txt').read_text(encoding='utf-8')),'Créditos o guía de Update')
        overlay=zip_items(z,'01_INSTALAR/')
        need(len(overlay)==12 and DELTA<=set(overlay),'Archivos de Update')
        return overlay

def verifier(pkg,rev,files,dirs):
    s=pkg.read(VERIFY).decode('utf-8')
    match=re.search(r'id="dataset">(.+?)</script>',s)
    data=json.loads(match[1])
    need(data['tag']==TAGS[rev] and set(data['dirs'])==set(dirs),'Perfil / carpetas')
    need({f[0] for f in data['files']}=={f[0] for f in files},'Perfil / archivos')
    data['files']=files
    for r,tag in TAGS.items():
        data['bases'][tag]['filename']=name(r)
    payload=json.dumps(data,ensure_ascii=False,separators=(',',':'))
    s=s[:match.start(1)]+payload+s[match.end(1):]
    s=s.replace('1.0 RC1','1.0 RC2').replace('03_LICENCIAS/','04_LICENCIAS/')
    s=s.replace('Extrae el ZIP completo en el PC.','Extrae el archivo .7z completo en el PC con 7-Zip.')
    s=re.sub(r'\d+,\d MiB &nbsp;',f'{sum(x[1] for x in files)/1048576:.1f}'.replace('.',',')+' MiB &nbsp;',s)
    need('1.0 RC2' in s and '03_LICENCIAS/' not in s and 'Extrae el ZIP' not in s,'Verificador incorrecto')
    return s.encode()

def extra_files(pkg,rev,files,dirs,update):
    notices=zip_items(pkg,'03_LICENCIAS/')
    index='_00_INDICE.html'
    notes='_01_PENDIENTES.txt'
    notices[index]=notices[index].replace(PRIOR.encode(),VER.encode(),1).replace(
        b'Ver los puntos pendientes',b'Ver el inventario hist\xc3\xb3rico')
    notices[notes]=notices[notes].replace(b'02_INFO-TOOLS/MICROSD.sha256',b'03_DOCS/MICROSD.sha256')
    rows=csv.reader(io.StringIO(notices['_03_PROCEDENCIA.csv'].decode('utf-8-sig')),delimiter=';')
    next(rows)
    for row in rows:
        k=row[2].replace('\\','/')
        need(sha(notices[k])==row[3].lower(),k)
    out={LICENSES+k:b for k,b in notices.items()}
    for n in ('27_CORES_OMITIDOS.txt','CARPETAS.txt'):
        out[DOCS_DIR+n]=pkg.read(TOOLS_DIR+n)
    need(set(out[DOCS_DIR+'CARPETAS.txt'].decode('utf-8-sig').splitlines())=={n+'/' for n in dirs},'CARPETAS.txt')
    manifest=''.join(h+'  '+p+'\n' for p,n,h in files).encode()
    out[DOCS_DIR+'MICROSD.sha256']=manifest
    out[DOCS_DIR+'CHANGELOG.txt']=changelog()
    old=pkg.read(TOOLS_DIR+'PROCEDENCIA.txt').decode('utf-8-sig').splitlines()
    origins='\n'.join(x for x in old[:8] if x.startswith(('Base original','Distribución','SHA-256')))
    out[DOCS_DIR+'PROCEDENCIA.txt']=text(f"""TreeFrogLNR CLEAN-Base   /   {VER}   /   LaNaveRETRO
SF3500 {NAMES[rev]} · Rev{rev} · 31 de diciembre de 2026

Esta base ya está completa. Los archivos que aparecen a continuación
son referencias para saber de dónde procede cada componente. Para
instalarla solo tienes que seguir _01_LEEME-README.txt.

{origins}
Paquete anterior     {Path(pkg.filename).name}
SHA-256              {HASHES[rev]}
Actualización LNR    {UPDATE}
SHA-256              {checksum(update)}
Integración LNR      https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-{VER}
Interfaz             https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/{UI}
PicoArch de partida  https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3

La RC2 conserva el arranque de esta revisión, los emuladores, Rockbox
y MuPDF. Cambia la identificación de versión en el menú, el lanzador,
ambos ejecutables de PicoArch y la guía de bolsillo. Las 27 exclusiones
de núcleos de fábrica están en 27_CORES_OMITIDOS.txt.

Total de la tarjeta  {len(files)} archivos y {len(dirs)} directorios
Tamaño lógico        {sum(x[1] for x in files)} bytes
Manifiesto SHA-256   {sha(manifest)}

Las rutas de 03_DOCS/MICROSD.sha256 parten de la raíz de la tarjeta.
Para leer los créditos y las licencias, abre 04_LICENCIAS/_00_INDICE.html.
Los avisos de versiones anteriores se conservan como referencia histórica.
La verificación de archivos no comprueba el arranque físico de tu consola.
""")
    for n,b in tools().items():
        out[TOOLS_DIR+n]=b
    s=(HERE/'primero-rc2.txt').read_text(encoding='utf-8')
    out[FIRST]=text(s.replace('@@REV@@',rev).replace('@@BASE@@',NAMES[rev]))
    out[VERIFY]=verifier(pkg,rev,files,dirs)
    return out


def validate(stage,rev,extra,files,dirs):
    need(content(stage)=={'01_MICROSD','02_INFO-TOOLS','03_DOCS','04_LICENCIAS',FIRST,VERIFY},'Raíz incorrecta')
    need(content(stage/TOOLS_DIR)==TOOLS and content(stage/DOCS_DIR)==DOCS,'Documentación incorrecta')
    sd=stage/SD
    need(content(sd)=={'MD','cubegm','roms','rootfs','frogui','autorun.ico','autorun.inf'},'Raíz de microSD')
    expected={SD+k:(n,h) for k,n,h in files}
    expected.update({k:(len(b),sha(b)) for k,b in extra.items()})
    seen=set()
    for p in stage.rglob('*'):
        key=p.relative_to(stage).as_posix()
        if p.is_file():
            need(key in expected and (p.stat().st_size,checksum(p))==expected.pop(key),key)
        elif key.startswith(SD):
            seen.add(key[len(SD):])
    need(not expected and seen==set(dirs),'Faltan archivos o carpetas')
    need(f'Rev{rev}' in (stage/FIRST).read_text(encoding='utf-8-sig').splitlines()[0],'Revisión')
    for n in (FIRST,VERIFY,TOOLS_DIR+'TreeFrogLNR-Detector-Web.html',TOOLS_DIR+'TreeFrogLNR-BIOS-Manager.html'):
        b=extra[n]
        need(not any(k in b for k in (b'01_PREPARAR.html',b'TreeFrogLNR-System-',b'03_LICENCIAS/',b'# TreeFrogLNR-Detector')),n)
    for r in TAGS:
        need(name(r).encode() in extra[VERIFY],name(r))

def finish(raw,target,extra,files,dirs,rev):
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        temp=Path(temp).resolve()
        archive=temp/target.name
        parts=temp/'parts'
        for n,b in extra.items():
            f=parts/safe(n)
            f.parent.mkdir(parents=True,exist_ok=True)
            f.write_bytes(b)
        shutil.copyfile(raw,archive)
        add_block(archive,parts,['02_INFO-TOOLS','03_DOCS','04_LICENCIAS',FIRST,VERIFY],'16m')
        subprocess.run([ARCHIVER,'t',archive,'-bd','-bso0'],check=True)
        with tempfile.TemporaryDirectory() as test:
            subprocess.run([ARCHIVER,'x',archive,'-o'+test,'-y','-bd','-bso0'],check=True)
            validate(Path(test),rev,extra,files,dirs)
        archive.replace(target)
        print(target.name,target.stat().st_size,checksum(target),flush=True)

def write_sums(out):
    sums=''.join(checksum(out/k)+'  '+k+'\n' for k in [name(r) for r in HASHES]+[UPDATE])
    (out/'SHA256SUMS.txt').write_bytes(sums.encode('ascii'))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--update',type=Path,required=True)
    parser.add_argument('--offline',action='store_true')
    parser.add_argument('--overlay',type=Path,help='Crear primero el ZIP de Update desde 01_INSTALAR')
    args=parser.parse_args()
    args.cache.mkdir(parents=True,exist_ok=True)
    args.out.mkdir(parents=True,exist_ok=True)
    if args.overlay:
        need(not args.update.exists(),'Elige una ubicación libre para Update')
        args.update.parent.mkdir(parents=True,exist_ok=True)
        make_update({p.relative_to(args.overlay).as_posix():p.read_bytes() for p in args.overlay.rglob('*') if p.is_file()},args.update)
    overlay=read_update(args.update)
    if args.update.resolve()!=(args.out/UPDATE).resolve():
        shutil.copyfile(args.update,args.out/UPDATE)
    for rev in HASHES:
        path=get(rev,args.cache,args.offline)
        with zipfile.ZipFile(path) as pkg,tempfile.TemporaryDirectory() as temp:
            raw=Path(temp).resolve()/'system.7z'
            with tempfile.TemporaryDirectory() as stage:
                files,dirs=extract_card(pkg,Path(stage),overlay,rev)
                extra=extra_files(pkg,rev,files,dirs,args.update)
                add_block(raw,Path(stage),['01_MICROSD'],'48m')
            finish(raw,args.out/name(rev),extra,files,dirs,rev)
    write_sums(args.out)

if __name__=='__main__':
    main()


#!/usr/bin/env python3
"""Crea y comprueba la 1.0.0 de SF3500 a partir de las tres RC4 públicas."""
import argparse, concurrent.futures, csv, io, json, os, re, shutil, tempfile, zipfile
from pathlib import Path
import rc4
from rc4 import (ROOT, MANAGED, SD, TOOLS_DIR, DOCS_DIR, LICENSES, FIRST, VERIFY,
                 check_card, prev, b, text, hashes, need, snapshot, manifest, sha,
                 checksum, run, FLAGS, norm, write_csv)

VER='v1.0.0'
UPDATE=rc4.UPDATE.replace(rc4.VER,VER)
UI_SHA='aafcf182cf45470a853be9e645b7a4d9e3303e18'
PINS={'01':'0599d1db8d52c36bcab7a9b54c5a043a88a50df51a5b6fd71e97e85b7fea9c8b',
      '02':'723c8474bc39de1a335ba99d02435dd8b2c08ef560d3f222d8fa00a19811b47e',
      '03':'2e76f0f81cbc3e5febdcbbbb35f8875264c194df918c8b2db4f3ac2a4700e709'}
CHANGED={'cubegm/cores/frogui_libretro.so','cubegm/zhijack.sh','roms/Ebook/TreeFrogLNR-Guia.pdf'}
def bulk(r,cache,work):
    src=cache/prev.name(r,rc4.VER)
    need(checksum(src)==PINS[r],str(src))
    stage=work/r
    stage.mkdir(parents=True,exist_ok=False)
    run(stage,'x','-y','-bso0',src)
    old,dirs=check_card(stage)
    need(all(n in hashes(old) for n in MANAGED),'Faltan archivos de origen')
    need(not any('rockbox' in n.lower() for n in list(hashes(old))+dirs),'Entrada inesperada')
    # El segundo bloque sólido se vuelve a crear con el menú y la documentación
    # actualizados. Se conserva el primer bloque comprimido de la RC4 sin cambios.
    tmp=work/(r+'.7z')
    shutil.copyfile(src,tmp)
    run(work,'d',*FLAGS,tmp,*[SD+n for n in MANAGED],TOOLS_DIR.rstrip('/'),
        DOCS_DIR.rstrip('/'),LICENSES.rstrip('/'),FIRST,VERIFY)
    print(r,'Comprobado el origen y separado el bloque de la RC4',flush=True)

def validate(data):
    rc4.validate(data,version=VER)
    core=data['cubegm/cores/frogui_libretro.so']
    need(VER.encode()+b'\0' in core and rc4.VER.encode() not in core,'Versión incorrecta')
    original=ROOT/'dist'/rc4.UPDATE
    need(checksum(original)=='c09dfb865d460c180049e7da1f9a354f102ff8b00fa0434a26764e04baca4ed0','Update RC4 alterado')
    with zipfile.ZipFile(original) as z:
        old=b.zip_items(z,'01_INSTALAR/')
    need({k for k in old if data[k]!=old[k]}==CHANGED,'Cambios ajenos a la promoción de RC4')
    need(data['cubegm/zhijack.sh']==old['cubegm/zhijack.sh'].replace(b'-rc.4',b''),'El lanzador cambia de comportamiento')

def history():
    s=rc4.history(VER)
    need(VER.encode()+b' \xc2\xb7' in s or b'1.0.0 estable' in s,'Falta la versión estable')
    return s

def notices(folder,files):
    p=folder/'_00_INDICE.html'
    s=p.read_text(encoding='utf8')
    need(s.count('<details class="item"')==268,'Índice de licencias')
    p.write_text(s.replace(rc4.VER,VER).replace('1.0 RC4','1.0.0'),encoding='utf8')
    source=folder/'_03_PROCEDENCIA.csv'
    rows=list(csv.reader(io.StringIO(source.read_text(encoding='utf-8-sig')),delimiter=';'))
    need(len(rows)==269,'Faltan documentos')
    for row in rows[1:]:
        need(checksum(folder/b.safe(row[2]))==row[3],row[2])
    p=folder/'_02_NUCLEOS.csv'
    rows=list(csv.reader(io.StringIO(p.read_text(encoding='utf-8-sig')),delimiter=';'))
    hs=hashes(files)
    need(len(rows)==87,'Faltan módulos')
    for row in rows[1:]:
        h=hs['cubegm/cores/'+row[0]]
        if row[0]=='frogui_libretro.so': row[1]=h
        need(row[1]==h,row[0])
    write_csv(p,rows)


def contents(data):
    validate(data)
    original=ROOT/'dist'/rc4.UPDATE
    need(checksum(original)=='c09dfb865d460c180049e7da1f9a354f102ff8b00fa0434a26764e04baca4ed0','Update RC4 alterado')
    with zipfile.ZipFile(original) as z:
        entries={k:v for k,v in b.zip_items(z,'').items() if k.startswith(LICENSES)}
    entries['00_LEEME.txt']=text((ROOT/'docs/lnr/LEEME.txt').read_text(encoding='utf-8'))
    entries[DOCS_DIR+'CHANGELOG.txt']=history()
    entries.update({TOOLS_DIR+n:v for n,v in b.tools().items()})
    entries.update({'01_INSTALAR/'+n:v for n,v in data.items()})
    entries['SHA256SUMS.txt']=''.join(sha(entries[k])+'  '+k+'\n' for k in sorted(entries)).encode()
    return entries
def make_update(overlay,out):
    entries=contents({n:(overlay/n).read_bytes() for n,_,_ in snapshot(overlay)[0]})
    with zipfile.ZipFile(out,'w') as z:
        for n,v in sorted(entries.items()):
            item=zipfile.ZipInfo(b.safe(n),(2027,1,1,0,0,0))
            item.external_attr=(0o100755 if n in {'01_INSTALAR/cubegm/'+k for k in ['picoarch','picoarch_hi','zhijack.sh']} else 0o100644)<<16
            z.writestr(item,v,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    check_update(out)
def check_update(update):
    with zipfile.ZipFile(update) as z:
        data=b.zip_items(z,'01_INSTALAR/')
        need(not z.testzip() and b.zip_items(z,'')==contents(data),'Update incompleto')
    return data

def verifier(p,r,fs,ds):
    s=p.read_text(encoding='utf8')
    v=prev.dataset(s)
    need(v['tag']==b.TAGS[r],'Revisión incorrecta')
    v.update(files=fs,dirs=ds)
    for k,t in b.TAGS.items(): v['bases'][t]['filename']=prev.name(k,VER)
    match=re.search(r'id="dataset">(.+?)</script>',s)
    s=s[:match.start(1)]+json.dumps(v,ensure_ascii=False,separators=(',',':'))+s[match.end(1):]
    s=s.replace('1.0 RC4','1.0.0').replace('Versión en pruebas','Versión estable').replace('Esta candidata','Esta versión').replace(rc4.VER,VER)
    s=re.sub(r'[\d.]+ archivos y \d+ carpetas',f'{len(fs):,} archivos y {len(ds)} carpetas'.replace(',','.'),s)
    s=re.sub(r'\d+,\d MiB &nbsp;',f'{sum(x[1] for x in fs)/1048576:.1f}'.replace('.',',')+' MiB &nbsp;',s)
    need('1.0.0' in s and 'RC4' not in s and 'rc.4.7z' not in s,'Verificador incorrecto')
    p.write_text(s,encoding='utf8')
def finish(r,work,out,update):
    data=check_update(update)
    stage=work/r
    sd=stage/SD
    doc=stage/DOCS_DIR
    old=prev.dataset((stage/VERIFY).read_text(encoding='utf8'))
    for n,v in data.items():(sd/n).write_bytes(v)
    fs,ds=snapshot(sd)
    expected={n:h for n,_,h in old['files'] if 'rockbox' not in n.lower()}
    actual=hashes(fs)
    need({n for n in expected if actual.get(n)!=expected[n]}==CHANGED, 'Diferencias con RC4')
    expected.update({n:sha(v) for n,v in data.items()})
    need(hashes(fs)==expected and ds==sorted(n for n in old['dirs'] if 'rockbox' not in n.lower()),'Cambio inesperado en la base')
    need(all('rockbox' not in p.name.lower() for p in stage.rglob('*')),'Quedan archivos del reproductor')
    notices(stage/LICENSES,fs)
    verifier(stage/VERIFY,r,fs,ds)
    first=(b.HERE/'primero-stable.txt').read_text(encoding='utf8')
    (stage/FIRST).write_bytes(text(first.replace('@@REV@@',r).replace('@@BASE@@',b.NAMES[r])))
    for n,v in b.tools().items():(stage/TOOLS_DIR/n).write_bytes(v)
    (doc/'MICROSD.sha256').write_bytes(manifest(fs))
    (doc/'CARPETAS.txt').write_bytes(('\r\n'.join(sorted(n+'/' for n in ds))+'\r\n').encode())
    (doc/'CHANGELOG.txt').write_bytes(history())
    (doc/'PROCEDENCIA.txt').write_bytes(text(f"""TreeFrogLNR CLEAN-Base   /   {VER}   /   LaNaveRETRO
SF3500 {b.NAMES[r]} · Rev{r} · 1 de enero de 2027

Ya tienes la base completa. Estas referencias identifican su procedencia.
Base anterior        {prev.name(r,rc4.VER)}
SHA-256              {PINS[r]}
Actualización LNR    {UPDATE}
SHA-256              {checksum(update)}
Distribución         https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-{VER}
Interfaz             https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/{UI_SHA}
PicoArch de partida  https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3

La versión 1.0.0 conserva el firmware, los emuladores y los ajustes de la RC4.
Incluye el perfil inicial, los idiomas, el lector MuPDF y la guía de bolsillo.
Total de la tarjeta  {len(fs)} archivos y {len(ds)} directorios
Tamaño lógico        {sum(n for _,n,_ in fs)} bytes
Manifiesto SHA-256   {sha(manifest(fs))}
"""))
    need({p.name for p in (stage/TOOLS_DIR).iterdir()}==b.TOOLS and {p.name for p in doc.iterdir()}==b.DOCS,'Carpetas incorrectas')
    check_card(stage)
    norm(stage)
    target=out/prev.name(r,VER)
    shutil.copyfile(work/(r+'.7z'),target)
    run(stage,'a',*FLAGS,target,*[SD+n for n in MANAGED],TOOLS_DIR.rstrip('/'),DOCS_DIR.rstrip('/'),LICENSES.rstrip('/'),FIRST,VERIFY)
    with __import__('tempfile').TemporaryDirectory(dir=work) as verify:
        temp=Path(verify)
        run(temp,'x','-y','-bso0',target)
        need(snapshot(temp)==snapshot(stage),'El .7z extraído difiere de lo preparado')
    print(r,len(fs),len(ds),target.stat().st_size,checksum(target),flush=True)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','work','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--workers',type=int,default=1)
    args=parser.parse_args()
    cache,work,out=(p.resolve() for p in (args.cache,args.work,args.out))
    work.mkdir(parents=True,exist_ok=True)
    out.mkdir(parents=True,exist_ok=True)
    update=ROOT/'dist'/UPDATE
    check_update(update)
    def create(r):
        bulk(r,cache,work)
        finish(r,work,out,update)
    with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:list(pool.map(create,PINS))
    shutil.copyfile(update,out/UPDATE)
if __name__=='__main__':main()

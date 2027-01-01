#!/usr/bin/env python3
"""Genera las tres bases y verifica el contenido contra RC3 y el Update de RC4."""
from pathlib import Path
import argparse, csv, io, json, os, re, shutil, subprocess, zipfile, concurrent.futures
import rc3 as prev
from rc3 import snapshot, hashes, check_card, manifest, need, checksum, sha, idioma, b, text, FIRST, TOOLS_DIR, VERIFY, SD, DOCS_DIR, LICENSES
ROOT = b.PROJECT
VER = 'v1.0.0-rc.4'
UPDATE = prev.UPDATE.replace(prev.VER,VER)
PINS = {'01':'2da9c54fa9effeb6f733fa60e1c3fbd3384f602d00843f7a273f1dc94ece544b',
        '02':'c64fa79d18105d469f97d35d3f611a709be46060cdd68375ba937883e0b57ae9',
        '03':'1f9e9e0bf29ce16dd3bcb3dd815364a1b2c73123cb4567199bb8c372d0cff747'}
BASE = ['cubegm/picoarch','cubegm/picoarch_hi','cubegm/cores/frogui_libretro.so',
        'cubegm/xgame-logo.bmp','cubegm/zhijack.sh','frogui/settings.txt',
        'frogui/fonts/Atkinson-LICENSE.txt','frogui/fonts/AtkinsonHyperlegible-Bold.ttf',
        'frogui/schemes/Retrowave-LNR.ini','frogui/style-profiles/Retrowave-LNR.json',
        'roms/Ebook/TreeFrogLNR-Guia.pdf','frogui/lang/lnr/es_ES.json']
LANGS = ['ar_MS','de_DE','en_US','es_ES','fr_FR','it_IT','ja_JP','pl_PL','pt_BR','ru_RU','tr_TR','zh_CN']
MANAGED = sorted(BASE + ['frogui/lang/builtin/'+k+'.json' for k in LANGS])
FLAGS = ['-t7z','-mx=7','-md=32m','-mmt=1','-ms=on','-mqs=on','-mta=off','-mtc=off','-mtm=off','-bb0','-bso0']
def run(stage,*args):
    subprocess.run([os.environ.get('SEVEN','7za'), *map(str,args)], cwd=stage,check=True,env={**os.environ,'LC_ALL':'C.UTF-8','TZ':'UTC'})
def norm(stage):
    for p in stage.rglob('*'):
        need(not p.is_symlink(),str(p))
        p.chmod(0o755 if p.is_dir() else 0o644)
def bulk(r,cache,work):
    src=cache/prev.name(r)
    need(checksum(src)==PINS[r],str(src))
    stage=work/r
    stage.mkdir(parents=True,exist_ok=False)
    run(stage,'x','-y','-bso0',src)
    old,dirs=check_card(stage)
    dead=[(n,s,h) for n,s,h in old if 'rockbox' in n.lower()]
    need(all(n in hashes(old) for n in MANAGED),'Faltan archivos de origen')
    (work/(r+'.legacy')).write_text(json.dumps(dead),encoding='utf8')
    for n,_,_ in dead:
        (stage/SD/n).unlink()
    for n in sorted(dirs,reverse=True):
        if 'rockbox' in n.lower(): (stage/SD/n).rmdir()
    for n in MANAGED: (stage/SD/n).unlink()
    shutil.rmtree(stage/LICENSES/'03_APLICACIONES/Rockbox')
    norm(stage)
    print(r,'Retirados',len(dead),sum(row[1] for row in dead),flush=True)
    run(stage,'a',*FLAGS,work/(r+'.7z'),SD.rstrip('/'))
    print(r,'Bloque de sistema listo',flush=True)


UI_SHA='b6472924e9ade1ffbd6408525b5b9e33778f42c1'
def history(version=VER):
    s=(ROOT/'CHANGELOG.md').read_text(encoding='utf-8')
    s=s[s.index('## TreeFrogLNR '+version):s.index('# Historial original de TreeFrogUI')]
    s=re.sub(r'(?m)^#{2,3} ','',s.replace('**','').replace(chr(96),''))
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (\2)',s)
    need(all(f'beta.{k}' in s for k in range(1,6)) and prev.VER in s,'Historial incompleto')
    return text("TreeFrogLNR  ·  Historial de versiones para SF3500\nLaNaveRETRO\n\n"+s.strip()+'\n')
def validate(data,version=VER):
    need(sorted(data)==MANAGED,'Archivos imprevistos en Update')
    es=data[prev.SPANISH]
    need(es==data['frogui/lang/builtin/es_ES.json'],'Traducciones distintas')
    need(idioma.validate(es)==idioma.contract(idioma.read_pack(data['frogui/lang/builtin/en_US.json'],'en_US.json')),'Traducción incompleta')
    cfg=data[prev.SETTINGS].splitlines()
    for k in [b'language=es_ES',b'icon_pack=default',b'favorites_first=on',b'file_cache=on']:
        need([l for l in cfg if l.startswith(k.split(b'=')[0]+b'=')]==[k],str(k))
    need(all(b'rockbox' not in data[n].lower() for n in data if n.endswith('.json')),'Aplicación no incluida')
    need(data[prev.SETTINGS]==(ROOT/'sdcard'/prev.SETTINGS).read_bytes(),'Perfil obsoleto')
    need(data['cubegm/zhijack.sh']==(ROOT/'assets/lnr/zhijack-sf3500.sh').read_bytes(),'Lanzador obsoleto')
    need(data['roms/Ebook/TreeFrogLNR-Guia.pdf']==(ROOT/'assets/lnr/TreeFrogLNR-Guia.pdf').read_bytes(),'Guía obsoleta')
    need(version.encode() in data['cubegm/cores/frogui_libretro.so'],'Menú incorrecto')
def contents(data):
    validate(data)
    original=ROOT/'dist'/prev.UPDATE
    need(checksum(original)==prev.PUBLIC_RC3,'Update RC3 alterado')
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
def write_csv(p,rows):
    buf=io.StringIO()
    csv.writer(buf,delimiter=';',lineterminator='\r\n').writerows(rows)
    p.write_bytes(buf.getvalue().encode('utf-8-sig'))
def notices(folder,files):
    p=folder/'_00_INDICE.html'
    s=p.read_text(encoding='utf8')
    s=re.sub(r'<details class="item" [^>]*03_APLICACIONES/Rockbox/.*?</details>','',s,flags=re.S)
    s=s.replace('272 documentos','268 documentos').replace(prev.VER,VER,1)
    source=folder/'_03_PROCEDENCIA.csv'
    rows=[row for row in csv.reader(io.StringIO(source.read_text(encoding='utf-8-sig')),delimiter=';') if not row[2].startswith('03_APLICACIONES/Rockbox/')]
    for row in rows[1:]:
        f=folder/b.safe(row[2])
        need(checksum(f)==row[3],row[2])
        if row[2]=='03_APLICACIONES/MuPDF/README.md':
            # Omit an unrelated example in the guide. Never alter the license text.
            a=' /'+chr(10)+'§rockbox§'.replace('§',chr(96))
            data=f.read_bytes()
            if b'\r\n' in data:a=a.replace('\n','\r\n')
            f.write_bytes(data.replace(a.encode(),b''))
            s=s.replace(a.replace('\r\n','\n'),'').replace(row[3],checksum(f))
            row[3]=checksum(f)
            row[4]+=' · Ejemplo de otro reproductor omitido en la copia de lectura'
    need(len(rows)==269 and s.count('<details class="item"')==268 and 'rockbox' not in s.lower(),'Índice de licencias')
    write_csv(source,rows)
    p.write_text(s,encoding='utf8')
    p=folder/'_01_PENDIENTES.txt'
    p.write_bytes(text(p.read_text(encoding='utf-8-sig').replace('Rockbox, ','')))
    p=folder/'_02_NUCLEOS.csv'
    rows=list(csv.reader(io.StringIO(p.read_text(encoding='utf-8-sig')),delimiter=';'))
    hs=hashes(files)
    need(len(rows)==87,'Faltan módulos')
    for row in rows[1:]:
        h=hs['cubegm/cores/'+row[0]]
        if row[0]=='frogui_libretro.so': row[1]=h
        need(row[1]==h,row[0])
    write_csv(p,rows)
def verifier(p,r,fs,ds):
    s=p.read_text(encoding='utf8')
    v=prev.dataset(s)
    need(v['tag']==b.TAGS[r],'Revisión incorrecta')
    v.update(files=fs,dirs=ds)
    for k,t in b.TAGS.items(): v['bases'][t]['filename']=prev.name(k,VER)
    match=re.search(r'id="dataset">(.+?)</script>',s)
    s=s[:match.start(1)]+json.dumps(v,ensure_ascii=False,separators=(',',':'))+s[match.end(1):]
    s=s.replace('1.0 RC3','1.0 RC4')
    s=re.sub(r'[\d.]+ archivos y \d+ carpetas',f'{len(fs):,} archivos y {len(ds)} carpetas'.replace(',','.'),s)
    s=re.sub(r'\d+,\d MiB &nbsp;',f'{sum(x[1] for x in fs)/1048576:.1f}'.replace('.',',')+' MiB &nbsp;',s)
    s=s.replace('el icono LNR, Rockbox y MuPDF','el icono LNR y MuPDF').replace('Rockbox, MuPDF','MuPDF').replace(' Conserva la carpeta oculta <code>roms/rockbox/.rockbox</code>.','').replace('Rockbox y MuPDF','MuPDF')
    need('1.0 RC4' in s and 'rc.3.7z' not in s and 'rockbox' not in s.lower(),'Verificador incorrecto')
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
    expected.update({n:sha(v) for n,v in data.items()})
    need(hashes(fs)==expected and ds==sorted(n for n in old['dirs'] if 'rockbox' not in n.lower()),'Cambio inesperado en la base')
    need(all('rockbox' not in p.name.lower() for p in stage.rglob('*')),'Quedan archivos del reproductor')
    notices(stage/LICENSES,fs)
    verifier(stage/VERIFY,r,fs,ds)
    first=(b.HERE/'primero-rc4.txt').read_text(encoding='utf8')
    (stage/FIRST).write_bytes(text(first.replace('@@REV@@',r).replace('@@BASE@@',b.NAMES[r])))
    for n,v in b.tools().items():(stage/TOOLS_DIR/n).write_bytes(v)
    (doc/'MICROSD.sha256').write_bytes(manifest(fs))
    (doc/'CARPETAS.txt').write_bytes(('\r\n'.join(sorted(n+'/' for n in ds))+'\r\n').encode())
    (doc/'CHANGELOG.txt').write_bytes(history())
    (doc/'PROCEDENCIA.txt').write_bytes(text(f"""TreeFrogLNR CLEAN-Base   /   {VER}   /   LaNaveRETRO
SF3500 {b.NAMES[r]} · Rev{r} · 1 de enero de 2027

Ya tienes la base completa. Estas referencias identifican su procedencia.
Base anterior        {prev.name(r)}
SHA-256              {PINS[r]}
Actualización LNR    {UPDATE}
SHA-256              {checksum(update)}
Distribución         https://github.com/PaPer-DJ/TreeFrogLNR/tree/lnr-{VER}
Interfaz             https://github.com/PaPer-DJ/TreeFrogLNR-UI/tree/{UI_SHA}
PicoArch de partida  https://github.com/tzubertowski/TreeFrogUI_picoarch/tree/ffacab91541ef78f7d3289af33c7c278f68c94b3

La RC4 mantiene el firmware de esta revisión y los emuladores de la RC3.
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
    parser.add_argument('--workers',type=int,default=3)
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

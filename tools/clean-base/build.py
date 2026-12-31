#!/usr/bin/env python3
"""Build a complete, validated RC1 microSD ZIP for each SF3500, offline after download."""
import argparse, base64, hashlib, json, shutil, subprocess, tempfile, zipfile, zlib
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
VER = 'v1.0.0-rc.1'
TREE = 'TreeFrogUI_v2.0.0_g.zip'
SHARED = ('https://github.com/tzubertowski/TreeFrogUI/releases/download/v2.0.0_g/'+TREE,
          'aa40a556533303bfd48ddded31cde3050412802e90db5a6fbb086b8fb65fe1f7')
MODELS = {
    '01': ('SF3500_sdcard', 'sf3500', '2090c4050c0c1ad993f20097fff78a270a94b533b27c0261f4157539e1695d1f'),
    '02': ('SF3500_sdcard_v1.1', 'sf3500_1', 'af18348db138df9294b12c13e2c3344d3ce5155311708620b8158f81c1ff651e'),
    '03': ('SF3500_sdcard_v1.1_b', 'sf3500_2', '375c633bc18b11b082318ef3381c6e6552d214a91fdbc8cc073e5a3c6bb714e1'),
}
INFO = '02_INFO-TOOLS/'
DOCS = ROOT/'docs/lnr'
HERE = Path(__file__).resolve().parent

def require(test, message):
    if not test:
        raise ValueError(message)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def checksum(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(2**20), b''):
            h.update(chunk)
    return h.hexdigest()

def get(cache, url, expected, offline):
    p = cache/url.split('/')[-1]
    if not p.is_file():
        require(not offline, f'Falta {p}')
        part = p.with_suffix('.partial')
        subprocess.run(['curl', '--fail', '--location', '--retry', '3', '--max-time', '420',
                        '--proto', '=https', '--silent', '--show-error', '-o', part, url], check=True)
        require(checksum(part)==expected, f'No coincide la descarga {p.name}')
        part.replace(p)
    require(checksum(p)==expected, f'No coincide {p.name}')
    return p

def text(s):
    return s.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8-sig')

def put(z, name, data=b''):
    require(not name.startswith('/') and '\\' not in name and ':' not in name
            and not set(name.rstrip('/').split('/')) & {'..', '.', ''}, name)
    info = zipfile.ZipInfo(name, (2026,12,31,0,0,0))
    info.external_attr = (0o40755 << 16 | 16) if name.endswith('/') else (0o100644 << 16)
    z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED if data else zipfile.ZIP_STORED, compresslevel=9)

def extra_files(pkg, rev):
    out = {}
    read=lambda p:pkg.read(p).decode('utf-8-sig')
    for name in pkg.namelist():
        if name.startswith('03_LICENCIAS/'):
            out[name]=pkg.read(name)
    index='03_LICENCIAS/_00_INDICE.html'
    out[index]=read(index).replace('../02_INFO-TOOLS/autorun.ico','../01_MICROSD/autorun.ico').replace(
        'Avisos de la instalación que generas en tu PC.', 'Inventario de CLEAN-Base para SF3500.').replace(
        'Quedan permisos y fuentes por confirmar.', 'Consulta los avisos conservados de la auditoría.').encode()
    log='03_LICENCIAS/_01_PENDIENTES.txt'
    out[log]=text('INVENTARIO HISTÓRICO DE LA AUDITORÍA · 30/12/2026\n'
                  'Estos apuntes documentan el origen de los archivos. Para instalar el paquete, '
                  'consulta _01_LEEME-README.txt en la carpeta principal.\n\n'+read(log))
    for f in ('27_CORES_OMITIDOS.txt','CARPETAS.txt','MICROSD.sha256'):
        out[INFO+f]=pkg.read(INFO+f)
    prov=read(INFO+'PROCEDENCIA.txt').replace('Instalación local de prueba','CLEAN-Base').replace(
        'No redistribuyas la instalación generada ni mezcles archivos de otras bases.',
        'Instala una sola revisión. Los archivos de origen se indican solo como referencia.')
    actual=ROOT/f'dist/TreeFrogLNR-Update-SF3500-{VER}.zip'
    prov=prov.replace('b20d47cce2fe6b7c005260f32cbd9c88af597e2c682818a593d9e20a0c628d7d',
                      checksum(actual)).replace('el perfil que genera el instalador local.',
                                                'el inventario de esta revisión.')
    out[INFO+'PROCEDENCIA.txt']=text(prov)
    for f in ('TreeFrogLNR-Manual.pdf','TreeFrogLNR-Inicio.pdf'):
        out[INFO+f]=(DOCS/f).read_bytes()
    for f in ('TreeFrogLNR-BIOS-Manager.html','TreeFrogLNR-Detector-Web.html'):
        out[INFO+('# ' if 'Detector' in f else '')+f]=(ROOT/'tools'/f).read_bytes()
    out['_01_LEEME-README.txt']=text((HERE/'primero.txt').read_text().replace('@@REV@@',rev))
    v=read('_02_VERIFICAR.html').replace('TreeFrogLNR-System-SF3500-Rev','TreeFrogLNR-CLEAN-Base-SF3500-Rev')
    v=v.replace('02_INFO-TOOLS/autorun.ico','01_MICROSD/autorun.ico').replace('· &nbsp; System','· &nbsp; SF3500')
    v=v.replace('Abre 01_PREPARAR.html y extrae el ZIP generado en el PC.', 'Extrae el ZIP completo en el PC.')
    v=v.replace('01 · Antes de instalar', 'Opcional · Si conservas la original').replace('02 · Antes de encender','Antes del primer encendido')
    v=v.replace('00_LEEME.txt','_01_LEEME-README.txt').replace(
        'Identifica la base que ya funciona en tu consola. Después, verifica la tarjeta nueva antes de encenderla.',
        'Pulsa «Verificar la copia completa» y elige la nueva microSD antes de encender la consola.').replace(
        'una partición FAT32 y clústeres de 32 KiB', 'esquema MBR, una partición FAT32 y clústeres de 32 KiB')
    require(not any(x in v for x in ('01_PREPARAR','TreeFrogLNR-System-','00_LEEME.txt')),
            'Verificador incorrecto')
    out['_02_VERIFICAR.html']=v.encode()
    return out

def pack(rev, cache, out, shared, offline):
    base, tag, digest = MODELS[rev]
    stock=get(cache,'https://github.com/Q-ta-s/q-ta-s.github.io/releases/download/'+tag+'/'+base+'.7z',digest,offline)
    system=ROOT/f'dist/TreeFrogLNR-System-SF3500-Rev{rev}-{VER}.zip'
    checks={n:h for h,n in (ln.split() for ln in (ROOT/'dist/SHA256SUMS.txt').read_text().splitlines() if ln)}
    require(checksum(system)==checks[system.name],system.name)
    target=out/f'TreeFrogLNR-CLEAN-Base-SF3500-Rev{rev}-{VER}.zip'
    partial=target.with_suffix('.part')
    with tempfile.TemporaryDirectory() as work, zipfile.ZipFile(system) as pkg:
        manifest=json.loads(pkg.read(INFO+'manifest.json'))
        data=pkg.read('01_PREPARAR.html').decode()
        js=data.split('id="index" type="application/json">',1)[1].split('</script>',1)[0]
        spec=json.loads(js)
        require(manifest['files']==spec['files'] and manifest['dirs']==spec['dirs'], 'Manifiestos distintos')
        require(spec['treeHash']==SHARED[1], 'Distribución incompatible')
        stockdir=Path(work)/base
        exe=shutil.which("7zz") or shutil.which("7z") or shutil.which("7za")
        subprocess.run([exe,'x','-y','-bd','-o'+work,stock],check=True,stdout=subprocess.DEVNULL)
        extra=extra_files(pkg,rev)
        with zipfile.ZipFile(partial,'w') as z:
            put(z,'01_MICROSD/')
            for p in sorted(manifest['dirs']):
                put(z,'01_MICROSD/'+p.rstrip('/')+'/')
            for p,k,n,h in manifest['files']:
                require('..' not in PurePosixPath(p).parts and not p.startswith('/'),p)
                if k=='S':
                    source=stockdir/p
                    require(source.resolve().is_relative_to(stockdir.resolve()) and not source.is_symlink(),p)
                    b=source.read_bytes()
                elif k=='L':
                    b=zlib.decompress(base64.b64decode(spec['local'][p],validate=True),-15)
                elif k in ('T','P'):
                    b=shared.read('release/'+('install_first/sf3500/' if k=='P' else '')+p)
                else:
                    raise ValueError('Origen incorrecto')
                require(len(b)==n and sha(b)==h,p)
                put(z,'01_MICROSD/'+p,b)
            for name,b in sorted(extra.items()):
                put(z,name,b)
        with zipfile.ZipFile(partial) as z:
            require(len(set(n.casefold() for n in z.namelist()))==len(z.namelist()),'Colisión de rutas')
            require(z.testzip() is None,'ZIP incorrecto')
            expected={'01_MICROSD/'+row[0]:row[3] for row in manifest['files']}
            require(set(expected)=={k for k in z.namelist() if k.startswith('01_MICROSD/') and not k.endswith('/')}, 'Sobra o falta contenido en la tarjeta')
            for name,h in expected.items():
                require(sha(z.read(name))==h,name)
            require(all(z.read(name)==b for name,b in extra.items()), 'Herramientas distintas')
        partial.replace(target)
        print(f'Rev{rev} · {len(expected)} archivos y {len(manifest["dirs"])} carpetas verificados · {target.stat().st_size} bytes',flush=True)
    return checksum(target)+'  '+target.name+'\n'

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--offline',action='store_true')
    parser.add_argument('--revision',nargs='+',choices=list(MODELS),default=list(MODELS))
    args=parser.parse_args()
    args.cache.mkdir(exist_ok=True,parents=True)
    args.out.mkdir(exist_ok=True,parents=True)
    shared_path=get(args.cache,*SHARED,args.offline)
    with zipfile.ZipFile(shared_path) as z:
        sums=''.join(pack(r,args.cache,args.out,z,args.offline) for r in args.revision)
    (args.out/'CLEAN-Base-SHA256.txt').write_text(sums)
    print(sums)

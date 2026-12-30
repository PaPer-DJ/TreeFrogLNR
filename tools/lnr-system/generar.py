"""Generate an offline, per-revision SF3500 installer from a verified file list."""
from pathlib import Path, PurePosixPath
import argparse, base64, hashlib, json, struct, zlib
HERE=Path(__file__).resolve().parent
REVS={
    '01':('estándar','SF3500_sdcard','sf3500'),
    '02':('v1.1','SF3500_sdcard_v1.1','sf3500_1'),
    '03':('v1.1b','SF3500_sdcard_v1.1_b','sf3500_2')
}
def b64(b):
    return base64.b64encode(b).decode('ascii')
def generate(rev,manifest,overlay,output):
    variant,folder,tag=REVS[rev]
    spec=json.loads(manifest.read_text())
    spec['treeHash']='aa40a556533303bfd48ddded31cde3050412802e90db5a6fbb086b8fb65fe1f7'
    spec['treeSize']=209533993
    spec['local']={}
    allow={'autorun.ico','autorun.inf','cubegm/cores/frogui_libretro.so','cubegm/picoarch',
           'cubegm/picoarch_hi','cubegm/zhijack.sh','cubegm/xgame-logo.bmp',
           'frogui/fonts/Atkinson-LICENSE.txt','frogui/fonts/AtkinsonHyperlegible-Bold.ttf',
           'frogui/lang/lnr/es_ES.json','frogui/schemes/Retrowave-LNR.ini',
           'frogui/style-profiles/Retrowave-LNR.json','roms/Ebook/TreeFrogLNR-Guia.pdf','roms/rockbox/Abrir Rockbox'}
    paths=set()
    for rel in spec['dirs']+[v[0] for v in spec['files']]:
        path=PurePosixPath(rel)
        if path.is_absolute() or not rel or '\\' in rel or ':' in rel or '..' in path.parts or rel.casefold() in paths:
            raise ValueError('Unsafe or duplicate path: '+rel)
        paths.add(rel.casefold())
    for name,kind,n,sha in spec['files']:
        if kind not in ('L','T','P','S'):raise ValueError(kind)
        if kind!='L':continue
        if name not in allow:raise ValueError('Unexpected public payload: '+name)
        b=(overlay/name).read_bytes()
        if len(b)!=n or hashlib.sha256(b).hexdigest()!=sha:raise ValueError('Hash mismatch: '+name)
        spec['local'][name]=b64(zlib.compress(b,9)[2:-4])
    if set(spec['local'])!=allow:raise ValueError('Incomplete LNR payload')
    ico=(overlay/'autorun.ico').read_bytes()
    size,off=struct.unpack_from('<II',ico,14)
    content=(HERE/'preparar.html').read_text()
    for k,v in {'REV':rev,'VARIANT':variant,'STOCK':folder,'N':str(len(spec['files'])),
                'ICO':b64(ico[off:off+size]),'URL':'https://github.com/Q-ta-s/q-ta-s.github.io/releases/tag/'+tag,
                'JSON':json.dumps(spec,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')}.items():
        content=content.replace('@@'+k+'@@',v)
    output.write_text(content)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('revision',choices=REVS)
    ap.add_argument('manifest',type=Path)
    ap.add_argument('overlay',type=Path)
    ap.add_argument('output',type=Path)
    a=ap.parse_args()
    generate(a.revision,a.manifest,a.overlay,a.output)

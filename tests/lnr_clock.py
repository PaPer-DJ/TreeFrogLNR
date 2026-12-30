"""SF3500 launcher clock tests. Never set the host or the guest clock."""
from pathlib import Path
import tempfile,subprocess,sys
script=(Path(__file__).resolve().parents[1]/'assets/lnr/zhijack-sf3500.sh').read_text()
s=script[script.index('lnr_boot_offset()'):script.index('# Offline updates:')]
s=s.replace('/mnt/sdcard/','./').replace('/tmp/lnr-sf3500-clock.done','./done')
s=s.replace('date -s ', 'mock_set ').replace("date '+%Y-%m-%d %H:%M:%S'",'mock_stamp').replace('date -d ', 'mock_epoch ')
assert 'date ' not in s and '/mnt/' not in s and '/tmp/' not in s
mock='''
D7_LEVEL=0
sync() { :; }
mock_epoch() {
    case "$1" in
      '2026-12-30 23:59:58') echo 1798675198 ;;
      '2026-10-10 12:00:00') echo 1791633600 ;;
      *) return 1 ;;
    esac
}
mock_set() { printf '%s\\n' "$1" >> called; }
mock_stamp() { echo '2026-12-31 00:00:03'; }
'''
shell=sys.argv[1:] or ['/bin/sh']
with tempfile.TemporaryDirectory() as td:
 p=Path(td)
 (p/'frogui').mkdir()
 (p/'cubegm').mkdir()
 cfg=p/'frogui/settings.txt'
 stamp=p/'cubegm/time_save.txt'
 old='2026-12-30 23:59:58'
 vals=[(None,5),('minutes=0',5),('minutes=5',300),('seconds=0',0),('seconds=10',10),
       ('minutes=1440',86400),('seconds=86400',86400),('seconds=86401',5),('seconds=000010',10),
       ('seconds=14',10),('seconds=15\r\nrtc_bump_minutes=15\r\n',15),
       ('minutes=10\nrtc_bump_seconds=0',0),('minutes=1\nrtc_bump_seconds=-5',60),
       ('seconds=20\nrtc_bump_seconds=oops',20),('seconds=9'*100,5),
       ('seconds='+'0'*30+'300',300),('minutes=9876543210',5),('seconds=$(exit 9)',5)]
 for v,delta in vals:
    for tmp in ['done','called','frogui/settings.txt']:
        (p/tmp).unlink(missing_ok=True)
    if v!=None: cfg.write_bytes(('foo=1\nrtc_bump_'+v).encode())
    stamp.write_text(old)
    subprocess.run([*shell,'-c',mock+s+'\nlnr_boot_time\n'],cwd=p,check=True)
    assert (p/'called').read_text()=='@'+str(1798675198+delta)+'\n',v
    assert stamp.read_text().strip()==('2026-12-31 00:00:03' if delta else old)
 (p/'done').unlink()
 (p/'called').unlink()
 stamp.write_text('broken')
 subprocess.run([*shell,'-c',mock+s],cwd=p,check=True)
 assert not (p/'called').exists() and stamp.read_text()=='broken'
 stamp.unlink()
 subprocess.run([*shell,'-c',mock+s],cwd=p,check=True)
 assert (p/'called').read_text()=='@1791633600\n'
 print('PASS RTC',len(vals),'settings and duplicates, invalid stamp, first boot and re-exec')

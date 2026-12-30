from pathlib import Path
import tempfile,subprocess
full=Path('assets/lnr/zhijack-sf3500.sh').read_text()
s=full[full.index('LOG_DIR='):full.index('=== zhijack boot')].rsplit('\n',1)[0].replace('/mnt/sdcard/','./').replace('/tmp/treefrog_ui.log','./scratch.log')
assert '/mnt/' not in s and '/tmp/' not in s
assert 'GAME_LOG_TICK' not in full
assert 'D7_LEVEL' in s
with tempfile.TemporaryDirectory() as t:
 p=Path(t)
 (p/'frogui').mkdir()
 (p/'cubegm').mkdir()
 f=p/'frogui/settings.txt'
 l=p/'cubegm/logs'
 trial=s+'''
printf "%s %s\\n" "$D7_LEVEL" "$D7_SINK"
log_event "test"
d7_after picoarch "$1"
'''
 for value in (None,'','9','3abc','0','1','2','3'):
  if value!=None:f.write_text('foo=yes\r\nlnr_logs='+value+'\r\n')
  lval=value if value in ('1','2','3') else '0'
  for rc in ('0','12'):
   r=subprocess.run(['/bin/sh','-c',trial,'sh',rc],cwd=t,check=True,capture_output=True,text=True)
   assert r.stdout.strip()==lval+(' ./scratch.log' if lval=='3' else ' /dev/null'),(value,rc,r)
   err=l/'lnr10-error.txt'
   assert err.exists()==(lval!='0' and rc!='0')
   if err.exists():
    assert 'rc=12' in err.read_text()
    err.unlink()
   assert (l/'zhijack.log').exists()==(lval=='3')
 # Switching from verbose to off before a child exits must preserve any old log.
 f.write_text('lnr_logs=3\n')
 r=subprocess.run(['/bin/sh','-c',s+'''\nprintf 'lnr_logs=0\\n' > frogui/settings.txt
d7_after menu 4
[ "$D7_SINK" = /dev/null ] && [ "$D7_LEVEL" = 0 ] && [ "$D7_PREV" = 3 ]
'''],cwd=t,check=True)
 assert not (l/'lnr10-error.txt').exists()
print('launcher levels, invalid/missing, clean and failed exits, transitions OK')

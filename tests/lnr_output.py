"""Exercise the patched PicoArch audio loop, geometry, settings and FPS counter on MIPS.
Usage: SDK=/path/to/sdk python3 tests/lnr_output.py /path/to/TreeFrogUI_picoarch
"""
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
import tempfile

base = Path(__file__).resolve().parents[1]
src = Path(sys.argv[1]).resolve()
sdk = Path(os.environ["SDK"]).resolve()
root = sdk / 'mipsel-buildroot-linux-gnu/sysroot'
cc = sdk / 'opt/ext-toolchain/bin/mips-mti-linux-gnu-gcc'
qemu = shutil.which('qemu-mipsel') or shutil.which('qemu-mipsel-static')
assert qemu
with tempfile.TemporaryDirectory() as d:
    local = Path(d)
    for path in ('frogui_settings.c', 'frogui_settings.h', 'main.c', 'libpicofe/menu.c', 'libpicofe/in_sdl.c',
                 'plat_sdl.c', 'core.c', 'menu.c', 'hwdisp.c'):
        p = local / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(sp.check_output(['git', 'show', 'ffacab91541ef78f7d3289af33c7c278f68c94b3:'+path], cwd=src))
    sp.run(['patch', '--batch', '--fuzz=0', '-s', '-p1', '-i', base / 'patches/picoarch-lnr.patch'],
           cwd=d, check=True)
    s = (local/'plat_sdl.c').read_text()
    sound = s[s.index('if (mix_mono && !merged) {',s.index('Downmix with')):s.index('/* Some stock driver variants return immediately',s.index('Downmix with'))]
    ratio = s[s.index('struct aspect_def {'):s.index('const char *const *sf3000_aspect_names')]
    ratio += s[s.index('static void sf3000_apply_aspect(void) {'):s.index('static void sf3000_hw_present_frame(const void *src, int w, int h, int pitch) {')]
    main = (local/'main.c').read_text()
    assert main.count('frogui_game_output(&audio_mono, &aspect_ratio_mode, sf3000_is_gb350());') == 1
    core=(local/'core.c').read_text()
    assert core.count('lnr_reload_options();') == 3
    assert 'load_config();' not in core
    reload = main[main.index('static void load_config_internal('):main.index('void load_config_keys(')]
    test = r'''
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <assert.h>
#include "frogui_settings.h"
#include <stdlib.h>
static int audio_mono, aspect_ratio_mode, config_override, lnr_output_ready;
static struct { int enabled; const char *config; } lnr;
static void alloc_config_buffer(char **p){ *p=calloc(1,1); }
static void config_read(const char *s){ (void)s; aspect_ratio_mode=1; audio_mono=0; }
static void plat_reinit(void){}
''' + reload + r'''
static double aspect_ratio;
enum scale_size { SCALE_SIZE_NONE, SCALE_SIZE_ASPECT, SCALE_SIZE_FULL };
static enum scale_size scale_size;
#define SF3000_ACHUNK 5
struct pair { int16_t left, right; };
static void run_mix(struct pair *chunk) {
    const int mix_mono=audio_mono, merged=0;
''' + sound + '\n}\n' + ratio + r'''
static void check_log_level(const char *cfg, int expected) {
    FILE *f=fopen("settings.txt","w"); assert(f); fputs(cfg,f); fclose(f);
    assert(frogui_log_level()==expected);
}
static void test(const char *cfg,int compact,int mono,int asp,double expected) {
    FILE *f=fopen("settings.txt","w"); assert(f); fputs(cfg,f); fclose(f);
    audio_mono=1; aspect_ratio_mode=7;
    frogui_game_output(&audio_mono, &aspect_ratio_mode, compact);
    assert(audio_mono==mono && aspect_ratio_mode==asp);
    sf3000_apply_aspect(); assert(scale_size==SCALE_SIZE_ASPECT);
    assert(sf3000_content_aspect()==expected);
    struct pair a[]={{32767,32767},{-32768,-32768},{14000,0},{0,-14000},{32767,-32768}}, ref[5];
    int v[]={32767,-32768,7000,-7000,-1};
    memcpy(ref,a,sizeof(a)); run_mix(a);
    if (!mono) assert(!memcmp(ref,a,sizeof(a)));
    else for(int i=0;i<5;i++) assert(a[i].left==v[i] && a[i].right==v[i]);
}
int main(void) {
    audio_mono=1; aspect_ratio_mode=5;
    frogui_game_output(&audio_mono,&aspect_ratio_mode,0);
    assert(audio_mono==1 && aspect_ratio_mode==5 && frogui_log_level()==0);
    check_log_level("lnr_logs=0\n",0);
    check_log_level("lnr_logs=1\r\n",1);
    check_log_level("lnr_logs=2\n",2);
    check_log_level("lnr_logs=3",3);
    check_log_level("lnr_logs=4\n",0);
    check_log_level("lnr_logs=30\n",0);
    check_log_level("lnr_logs=on\n",0);
    lnr_output_ready=1;
    aspect_ratio_mode=3;audio_mono=1;
    lnr_reload_options();assert(aspect_ratio_mode==3 && audio_mono==1);
    aspect_ratio_mode=2;lnr_reload_options();assert(aspect_ratio_mode==2 && audio_mono==1);
    load_config();assert(aspect_ratio_mode==1 && !audio_mono);
    lnr_output_ready=0;
    aspect_ratio_mode=2;lnr_reload_options();assert(aspect_ratio_mode==1);
    aspect_ratio=1.5;
    test("custom_aspect_ratios=on\n",0,1,7,1.6);
    test("lnr_audio=stereo\r\nlnr_aspect=core\r\n",0,0,1,1.5);
    test("lnr_audio=mono\nlnr_aspect=4:3\n",0,1,2,4.0/3.0);
    test("lnr_aspect=16:9\nlnr_audio=mono",0,1,3,16.0/9.0);
    test("lnr_aspect=16:9\nlnr_audio=stereo",1,0,7,1.6);
    test("lnr_aspect=oops\nlnr_audio=oops",0,1,7,1.6);
    aspect_ratio=0;
    test("lnr_audio=stereo\nlnr_aspect=core",0,0,1,4.0/3.0);
    puts("PASS MIPS: audio, channel extremes, aspect ratio, native fallback, GB350, log levels and legacy settings");
}
'''
    (local/'test.c').write_text(test)
    flags = [cc, '--sysroot=' + str(root), '-mips32r2', '-mfp32', '-mhard-float', '-EL',
             '-I' + str(root / 'usr/include'), '-L' + str(root / 'usr/lib'), '-O2']

    def run_test(name, *args):
        sp.run([*flags, *args, '-o', name], cwd=d, check=True)
        sp.run([qemu, '-cpu', '74Kf', '-L', root, './' + name], cwd=d, check=True)

    run_test('output', '-DFROGUI_SETTINGS_FILE="settings.txt"', 'test.c', 'frogui_settings.c')
    run_test('counter', '-I' + str(local), '-I' + str(src),
             base / 'tests/lnr_counter.c', src / 'libpicofe/fonts.c')

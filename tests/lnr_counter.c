#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <assert.h>
#include "libpicofe/fonts.h"
#define HUD_LEN 41
#include "lnr_overlay.inc"
static unsigned ticks,vsyncs,renders,show_cpu,show_hud,show_fps;
static char meter[HUD_LEN];
static unsigned plat_cpu_ticks(void){return ticks/10;}
static unsigned plat_get_ticks_ms(void){return ticks;}
static void lnr_clear_rate(void){meter[0]=0;}
static void lnr_set_rate(const char *s){snprintf(meter,sizeof meter,"%s",s);}
#include "lnr_rate.inc"
static struct {int enabled;} lnr;
static unsigned lnr_cap(uint64_t u){return u>UINT32_MAX?UINT32_MAX:(unsigned)u;}
#include "lnr_recent.inc"

static void check_frame(int w,int h,int pitch,const char *label,int changed)
{
    size_t len=(size_t)pitch*h;
    uint8_t *src=malloc(len),*saved=malloc(len);
    uint16_t *ref=malloc((size_t)2*w*h);
    assert(src && saved && ref);
    static unsigned seed=7;
    for (size_t i=0;i<len;++i) {
        seed=1664525u*seed+1013904223u;
        saved[i]=src[i]=seed>>24;
    }
    int s=h/120, n=strlen(label);
    if (!s) s=1;
    while (n && label[n-1]==' ') --n;
    size_t copied=0;
    for (int y=0;y<h;++y) for (int x=0;x<w;++x) {
        uint16_t px=0;
        if (x<4 || y<4 || x>=8+8*s*n || y>=8+8*s) {
            memcpy(&px,src+(size_t)pitch*y+2*x,2);
            copied+=2;
        } else if (x>=6 && y>=6 && x<6+8*s*n && y<6+8*s) {
            int u=(x-6)/s, v=(y-6)/s;
            unsigned char code=label[u/8];
            if (code>127) code='?';
            if (fontdata8x8[8*code+v] & (128>>(u&7))) px=0xffff;
        }
        ref[(size_t)y*w+x]=px;
    }
    unsigned rebuilt;size_t bytes;
    const uint16_t *out=d7_compose(src,w,h,pitch,label,&rebuilt,&bytes);
    assert(out && rebuilt==changed && copied==bytes);
    assert(!memcmp(src,saved,len));
    assert(!memcmp(out,ref,(size_t)2*w*h));
    free(src);free(saved);free(ref);
}
int main(void)
{
    const int sizes[][2]={{384,224},{304,224},{320,240},{854,480},{5,5},{8,10},{118,13},{144,15},{301,243},{606,748}};
    const char *labels[]={"FPS: 59.2 (59)","FPS: 59.2 (59)     ","   4.1% ","HUD","   ","\xCB?","FPS: 58.2 (58)                    4.5%"};
    unsigned tests=0;
    for (size_t k=0;k<sizeof sizes/sizeof *sizes;k++)
        for (size_t j=0;j<sizeof labels/sizeof *labels;j++)
            for (int p=0;p<4;p++) {
                check_frame(sizes[k][0],sizes[k][1],2*sizes[k][0]+p*7,labels[j],!p);
                ++tests;
            }
    unsigned changed; size_t bytes;
    assert(!d7_compose(NULL,0,1,7,"",&changed,&bytes));
    assert(!d7_compose("x",100,80,2,"A",&changed,&bytes));
    free(d7_surface.pixels);
    show_hud=1;
    ticks=1000; count_fps();assert(!meter[0]);
    ticks=120000; renders=4000;show_fps=1;count_fps();assert(!renders);
    for (int k=1;k<=60;++k) { ++renders;ticks=120000+1000*k/60;count_fps(); }
    assert(!strcmp(meter,"FPS: 60.0 (60)"));
    d7_reset_rate();assert(!meter[0]);renders=1;ticks=220000;count_fps();assert(!renders);
    show_fps=0;count_fps();assert(!meter[0]);
    ticks=UINT32_MAX-55; show_fps=1; count_fps();ticks+=1000;renders=1;count_fps();
    assert(!strcmp(meter,"FPS: 1.0 (1)"));
    unsigned a,b,c;
    lnr.enabled=d7_console=1;
    assert(!lnr_recent(&a,&b,&c));
    d7_keep_cycle(80000);
    for (int i=0;i<200;++i) d7_keep_cycle(16667);
    assert(lnr_recent(&a,&b,&c) && b==800);
    for (int i=0;i<400;++i) d7_keep_cycle(16667);
    assert(lnr_recent(&a,&b,&c) && a==600 && b==167 && c==50);
    printf("%u frame tests, immutable input, HUD and pause OK\n",tests);
}

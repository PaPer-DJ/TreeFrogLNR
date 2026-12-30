/* Compile against the patched PA/libpicofe sources. Run in an empty test directory. */
#include <assert.h>
#include <stdint.h>
#include "menu_font.h"
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
#define D6_BATT_CACHE "./adc.bin"
#define PLATFORM_SF3000 1
#include "menu.c"
static int use_lnr, color;
int frogui_setting_is(const char *k, const char *v){
 if(!strcmp(k,"stock_battery"))return use_lnr;
 if(!strcmp(k,"battery_color"))return color;
 return 0;
}
static unsigned short pixels[854*480];
int main(int argc,char **argv){
 assert(argc==5);
 use_lnr=atoi(argv[1]);color=atoi(argv[2]);
 struct timespec ts;assert(!clock_gettime(CLOCK_MONOTONIC,&ts));
 D6Gauge g={(long long)ts.tv_sec*1000 +ts.tv_nsec/1000000,atoi(argv[3]),atoi(argv[4])};
 FILE *f=fopen(D6_BATT_CACHE,"wb");assert(f&&fwrite(&g,sizeof(g),1,f)==1&&!fclose(f));
 const int sizes[]={320,640,854};
 for(int i=0;i<3;i++){
  int w=sizes[i];g_menuscreen_w=w;g_menuscreen_h=(w==320 ? 240:480);
  g_menuscreen_ptr=pixels;g_menuscreen_pp=w;
  memset(pixels,0,sizeof pixels);menu_text_color=0x5CFF;menu_sel_text_color=0x1555;
  menu_draw_battery();
  int r=6*w+w-32;
  assert(pixels[r]==(!use_lnr?0:(g.pct<=38?0xf800:0x5CFF)));
  if(!use_lnr)for(size_t j=0;j<sizeof(pixels)/2;j++)assert(!pixels[j]);
  if(use_lnr && g.pct<=38 && !g.plug)assert(pixels[r+8*w+16]==0xffff);
  if(use_lnr && g.plug)assert(pixels[r+2*w+10]==0xffff);
 }
 assert(!unlink(D6_BATT_CACHE));puts("OK IGR 320, 640, 854");
}

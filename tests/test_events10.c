/* Compile with -I to the patched PicoArch source and to libpicofe. */
#include <assert.h>
#include <stdio.h>
#include <string.h>
#define PLATFORM_SF3000 1
#include "libpicofe/in_sdl.c"
unsigned d10_input_active,retained;
void d10_observe_input(unsigned mask) {retained|=mask;}
static int binds[SDLK_LAST*IN_BINDTYPE_COUNT];
static struct in_sdl_state state;
static void key(int sym,int down){
 SDL_Event e;memset(&e,0,sizeof e);
 e.type=down?SDL_KEYDOWN:SDL_KEYUP;e.key.keysym.sym=sym;
 assert(SDL_PushEvent(&e)==0);
}
static unsigned pollmask(void){
 int a[IN_BINDTYPE_COUNT]={0};retained=0;assert(in_sdl_update(&state,binds,a)==0);
 assert(a[IN_BINDTYPE_EMU]==0);return a[IN_BINDTYPE_PLAYER12];
}
int main(void){
 assert(SDL_Init(SDL_INIT_VIDEO)==0);
 SDL_Event e;while(SDL_PollEvent(&e));
 binds[IN_BIND_OFFS(SDLK_SPACE,IN_BINDTYPE_PLAYER12)]=2;
 binds[IN_BIND_OFFS(SDLK_RIGHT,IN_BINDTYPE_PLAYER12)]=0x80;
 binds[IN_BIND_OFFS(SDLK_LEFT,IN_BINDTYPE_PLAYER12)]=0x40;
 binds[IN_BIND_OFFS(SDLK_RCTRL,IN_BINDTYPE_PLAYER12)]=4;
 d10_pad_gate(0);key(SDLK_SPACE,1);key(SDLK_SPACE,0);assert(!pollmask()&&!retained);
 d10_pad_gate(1);key(SDLK_SPACE,1);key(SDLK_SPACE,0);
 assert(pollmask()==2&&retained==2);assert(!pollmask()&&!retained);
 key(SDLK_RIGHT,1);key(SDLK_RIGHT,0);assert(pollmask()==0x80&&retained==0x80);assert(!pollmask());
 key(SDLK_RIGHT,1);key(SDLK_RIGHT,0);key(SDLK_LEFT,1);assert(pollmask()==0x40&&!retained);
 assert(pollmask()==0x40);key(SDLK_LEFT,0);assert(!pollmask());
 key(SDLK_RCTRL,1);key(SDLK_RCTRL,0);assert(!pollmask()&&!retained);
 key(SDLK_SPACE,1);assert(pollmask()==2&&!retained);key(SDLK_SPACE,0);assert(!pollmask());
 for(int i=0;i<300;i++){
  key(SDLK_SPACE,1);key(SDLK_SPACE,0);key(SDLK_LEFT,1);key(SDLK_LEFT,0);
  assert(pollmask()==0x42&&retained==0x42);assert(!pollmask()&&!retained);
 }
 SDL_Quit();puts("PASS MIPS SDL quick tap, classic mode, remap, hold, release, reversal and 300 pairs");
}

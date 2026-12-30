#include <stdio.h>
#include <assert.h>
#include "lnr_pad10.h"
static uint32_t reference(unsigned *cnt,uint32_t stable,uint32_t raw){
 for(int i=0;i<32;++i){
  uint32_t bit=1u<<i;
  if((stable^raw)&bit){if(++cnt[i]==3){stable^=bit;cnt[i]=0;}}
  else cnt[i]=0;
 }return stable;
}
int main(void){
 D10Filter d={0}; unsigned counts[32]={0},old=0,seed=123;
 for(int i=0;i<200000;++i){seed=seed*1664525u+1013904223u;old=reference(counts,old,seed);
   assert(d10_filter(&d,seed,0)==old);}
 puts("PASS classic bit-exact for 200000 32-bit input masks");
 const uint32_t action=1u<<13, dir=1u<<4, keys=0x10f09u;
 d=(D10Filter){0};
 for(int tick=1;tick<=7;tick++){
   unsigned x=d10_filter(&d,action|dir|keys,1);
   assert((x&(action|dir))==(tick>=3?action|dir:0));
   assert((x&keys)==(tick>=6?keys:0));
 }
 d=(D10Filter){0};
 for(int j=0;j<800;j++){unsigned x=d10_filter(&d,j%3?dir|action:0,1);assert(x==0);}
 puts("PASS system keys on 8 ms cadence, game keys on 4 ms cadence, isolated noise rejected");
 for(unsigned ms=4;ms<=32;ms+=4){
   int ok[2]={0};
   for(unsigned mode=0;mode<2;mode++)for(unsigned phase=0;phase<8;phase++){
     unsigned t=0,next=phase,held=0,down=0,saw=0;
     d=(D10Filter){0};
     for(;t<90;++t){
       if(t==next){unsigned n=d10_filter(&d,(t>=16&&t<16+ms)?action:0,mode);
         down|=n&~held;held=n;next+=mode?4:8;}
       if(t%17==0){saw|=held|(mode?down:0);down=0;}
     }
     ok[mode]+=!!saw;assert(!held);
   }
   printf("pulse=%u ms D9=%d/8 D10=%d/8\n",ms,ok[0],ok[1]);
   if(ms<=8)assert(ok[0]==0&&ok[1]==0);
   if(ms>=12)assert(ok[1]==8);
   if(ms<=16)assert(ok[0]==0);
 }
 assert(!d10_taps(0x000c,0));assert(!d10_taps(0x10,0x20));
 assert(!d10_taps(0x40,0x80));assert(!d10_taps(0xc0,0));assert(!d10_taps(0x100,0x100));
 assert(d10_taps(0x1081,0x40)==0x1001);
 puts("PASS no synthesized system combos or opposite pairs");
}

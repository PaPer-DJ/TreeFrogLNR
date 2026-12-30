/* Standalone regression tests for the D8 patch. No ROM, sound driver or files needed. */
#include <stdio.h>
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <limits.h>
#define SF3000_ARING_FRAMES 4096
#define SF3000_ARING_MASK 4095
#define SF3000_ACHUNK 480
struct audio_frame { int16_t left,right; };
#include "lnr_d8.h"
typedef struct audio_frame pair;
static pair buf[4096], expect[4096], ip[2048], out[800], old[800];
static unsigned seed=1;
static unsigned rnd(void){ return seed=seed*1664525u+1013904223u; }
static pair sample(void){pair v; v.left=(int16_t)(rnd()>>16); v.right=(int16_t)(rnd()>>16);return v;}
static int eq(pair x,pair y){return x.left==y.left && x.right==y.right;}
static unsigned orig(unsigned w, int frames,uint32_t step,uint32_t *p,pair *prev) {
    for(int i=0;i<frames;i++) {
        pair cur=ip[i];
        while (*p<65536) {
            pair s;
            s.left=prev->left+(int32_t)(((int64_t)(cur.left-prev->left)*(*p))>>16);
            s.right=prev->right+(int32_t)(((int64_t)(cur.right-prev->right)*(*p))>>16);
            expect[w++&4095]=s;
            *p+=step;
        }
        *p-=65536; *prev=cur;
    }
    return w;
}
static void convert(void) {
    uint32_t step[]={32768,32769,43475,43691,60211,65535,65536};
    assert(!d8_has_room(1,1,0) && !d8_has_room(65537,1,0));
    assert(!d8_has_room(65536,-1,0) && !d8_has_room(32768,0,0));
    assert(!d8_has_room(32768,534,3029) && d8_has_room(32768,534,3028));
    assert(!d8_has_room(40000,10,UINT_MAX));
    for(unsigned t=0;t<4096;t++) {
        unsigned w=t%2 ? UINT_MAX-(rnd()%4096) : rnd();
        int n=(t%11)==0 ? 534 : 1+rnd()%2048;
        unsigned s=step[t%7], p=t==0 ? 1 : rnd()%s,p0=p;
        if(t%9==0) p0=p=65535;
        pair a=sample(),b;
        for(int i=0;i<n;i++)ip[i]=sample();
        if(!(t%6)){
            a.left=-32768; a.right=32767;
            ip[0].left=32767;ip[0].right=-32768;
            ip[1].left=ip[1].right=-32768;
            ip[2]=ip[1];
        }
        b=a;
        unsigned w0=orig(w,n,s,&p0,&a),w1=d8_write(buf,w,ip,n,s,&p,&b);
        assert(w0==w1 && p==p0 && eq(a,b) && w1-w<=2u*(unsigned)n);
        assert(!memcmp(buf,expect,sizeof buf));
    }
    puts("PASS 4096 randomized stereo batches vs original 64-bit path, including saturation limits and wrap");
}
static void stretch(void) {
    for(int i=0;i<4096;i++)buf[i]=sample();
    struct d8_state c={0};
    for(unsigned t=0;t<18000;t++) {
        unsigned avail=480+rnd()%(4096-479), r=UINT_MAX-rnd()%4096;
        unsigned prev=c.credit;
        unsigned take=d8_pull(&c,out,buf,r,avail);
        assert(take<=avail && take>=160 && take<=800 && c.credit<=320);
        if(avail>=1344 && avail<=3024) assert(take==480);
        if(take>480) assert(avail>3024);
        if(take<480) assert(avail<1344);
        int delta=(int)take-480;
        assert((unsigned)(delta<0?-delta:delta)<=prev+80);
        for(unsigned j=0;j<(take==480 ? 480 : 352);j++)
            assert(eq(out[j],buf[(r+j)&4095u]));
        assert(eq(out[479],buf[(r+take-1u)&4095u]));
        if(take!=480) for(int j=352;j<=479;j++) {
            pair a=buf[(r+j)&4095u],b=buf[(r+j+delta)&4095u];
            int y=j-351;
            assert(out[j].left==((a.left*(128-y)+b.left*y)>>7));
            assert(out[j].right==((a.right*(128-y)+b.right*y)>>7));
        }
    }
    for(int i=0;i<4096;i++){buf[i].left=-32768;buf[i].right=32767;}
    for(int i=0;i<80;i++) {
        unsigned r=i*51;
        d8_pull(&c,out,buf,r,i<40?480:4096);
        for(int j=0;j<480;j++) assert(eq(out[j],buf[0]));
    }
    puts("PASS 18000 blocks, both watermarks, seamless endpoints, exact neutral output, opposite DC extrema");
}
static void mono(void) {
    for(int gain=0;gain<256;gain++){
        for(unsigned i=0;i<480;i++){
            pair f=sample(); out[i]=f;
            int16_t l=(int16_t)((f.left*gain)>>8), r=(int16_t)((f.right*gain)>>8);
            old[i].left=old[i].right=(l+r)>>1;
        }
        d8_gain_mono(out,gain);
        assert(!memcmp(out,old,480*sizeof(pair)));
    }
    puts("PASS all 256 sub-unity gains and mono equivalence");
}
static void pace(void) {
    struct d8_pacer p={.guard=350};
    for(unsigned i=0;i<150;i++){assert(d8_sleep(&p,1700)>1000);d8_wake(&p,1300,81);}
    assert(p.guard==250 && !p.fallback);
    assert(d8_sleep(&p,320)==0);
    d8_wake(&p,1300,4100);
    assert(!p.fallback && p.guard==1000);
    d8_wake(&p,1300,80);
    for(int i=0;i<3;i++)d8_wake(&p,1300,2200);
    assert(p.fallback && d8_sleep(&p,2000)==0 && d8_sleep(&p,2001)==1001);
    puts("PASS adaptive guard, occasional stall, coarse timer fallback");
}
int main(void) {
    convert();stretch();mono();pace();
    return 0;
}

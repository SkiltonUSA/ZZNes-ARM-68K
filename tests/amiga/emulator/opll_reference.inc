/* Original table and instrument equivalence checks. */
#include <stdio.h>
static unsigned h(const void*p,unsigned n){const unsigned char*b=(const unsigned char*)p;unsigned x=2166136261u;while(n--)x=(x^*b++)*16777619u;return x;}
int main(){OPLL*o=OPLL_new(3579545,32000);
printf("tables %u %u %u %u\n",h(dphaseTable,sizeof(dphaseTable)),h(tllTable,sizeof(tllTable)),h(dphaseARTable,sizeof(dphaseARTable)),h(dphaseDRTable,sizeof(dphaseDRTable)));
int32 out[640];for(unsigned instr=0;instr<16;instr++){OPLL_reset(o);OPLL_writeReg(o,0x30,instr<<4);OPLL_writeReg(o,0x10,0x80);OPLL_writeReg(o,0x20,0x15);memset(out,0,sizeof(out));OPLL_fillbuf(o,out,640,4);printf("%u %u\n",instr,h(out,sizeof(out)));}return 0;}

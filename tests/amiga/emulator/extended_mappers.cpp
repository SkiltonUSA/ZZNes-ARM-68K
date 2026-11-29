/* Original synthetic tests: register decoding, PPU latches, IRQ and states. */
#include "platform.h"
#include "core.h"
#include "cartridge.h"
#include <cassert>
#include <vector>
#include <cstdlib>
extern unsigned fc_state_store(uint8*,unsigned);
extern int fc_state_load(const uint8*,unsigned);
extern unsigned fc_battery(uint8**);
static void w(unsigned a,unsigned v){BWrite[a](a,v);}
static unsigned r(unsigned a){return ARead[a](a);}
static unsigned chr(unsigned a){return VPage[a>>10][a];}
static void irq(unsigned n){assert(MapIRQHook);MapIRQHook(n);}
int main(int argc,char**argv){
 assert(argc==5);unsigned id=atoi(argv[1]),pal=atoi(argv[2]);
 unsigned quality=atoi(argv[3]),battery=atoi(argv[4]);
 unsigned prg=id==9?131072:262144,chs=131072;
 std::vector<uint8> rom(16+prg+chs);memcpy(rom.data(),"NES\032",4);
 rom[4]=prg/16384;rom[5]=chs/8192;rom[6]=(id<<4)|1;rom[7]=(id&240)|8;rom[12]=pal;
 bool ram=id!=9&&id!=22;rom[10]=ram?(battery?0x70:7):0;if(battery)rom[6]|=2;
 for(unsigned b=0;b<prg/8192;b++){
  auto p=rom.data()+16+b*8192;memset(p,b,8192);
  // Fixed-bank loop: SEI; JMP $E001. No uninitialized guest instructions.
  p[0]=0x78;p[1]=0x4c;p[2]=1;p[3]=0xe0;
  for(unsigned v=0x1ffa;v<8192;v+=2){p[v]=0;p[v+1]=0xe0;}
 }
 for(unsigned b=0;b<chs/1024;b++)memset(rom.data()+16+prg+b*1024,b,1024);
 fc_cartridge_info meta;assert(fc_cartridge_parse(rom.data(),rom.size(),&meta));
 auto bad=rom;bad[8]=0xf0;assert(!fc_cartridge_parse(bad.data(),bad.size(),&meta));
 extern void fc_set_region(unsigned);fc_set_region(pal);assert(!fc_init(rom.data(),rom.size()));
 if(battery){uint8 *p=0;assert(fc_battery(&p)==(id==19?8320u:8192u)&&p);}
 FCEUI_SetSoundQuality(quality);
 if(id==9||id==10){
  w(0xa000,3);assert(r(0x8100)==(id==9?3:6));
  w(0xb000,4);w(0xc000,5);w(0xd000,6);w(0xe000,7);
  assert(chr(0)==20);PPU_hook(0x0fd8);assert(chr(0)==16);
  PPU_hook(0x0fe9);assert(chr(0)==(id==9?16:20));
  PPU_hook(0x0fe8);assert(chr(0)==20);PPU_hook(0x1fdf);assert(chr(0x1000)==24);
  PPU_hook(0x1fef);assert(chr(0x1000)==28);
 }else if(id==19){
  w(0xe000,3);assert(r(0x8100)==3);w(0x8000,6);assert(chr(0)==6);
  w(0xf800,0x80);w(0x4800,0x98);w(0xf800,0);assert(r(0x4800)==0x98);
  w(0x5000,0xfe);w(0x5800,0xff);irq(2);assert(X.IRQlow&FCEU_IQEXT);
  w(0x5800,0);assert(!(X.IRQlow&FCEU_IQEXT));
 }else if(id==21||id==22||id==23||id==25){
  w(0x8000,3);assert((r(0x8100)&31)==3);
  unsigned lo=0;
  unsigned hi=id==21?2:id==22||id==25?2:1;
  w(0xb000+lo,6);w(0xb000+hi,0);assert(chr(0)==(id==22?3:6));
  if(id!=22){
   unsigned control=id==21?4:id==25?1:2;
   w(0xf000,0xe);w(0xf000+hi,0xf);w(0xf000+control,6);
   irq(1);assert(!(X.IRQlow&FCEU_IQEXT));irq(1);assert(X.IRQlow&FCEU_IQEXT);
  }
 }else if(id==24||id==26){
  w(0x8000,3);assert(r(0x8100)==6);w(0xd000,6);assert(chr(0)==6);
  w(0xf000,254);w(id==24?0xf001:0xf002,6);irq(2);assert(X.IRQlow&FCEU_IQEXT);
  // Non-silent square and saw synthesis, with both address wirings.
  w(0x9000,0x3f);w(id==24?0x9001:0x9002,0x80);w(id==24?0x9002:0x9001,0x81);
  w(0xb000,0x20);w(id==24?0xb001:0xb002,0x40);w(id==24?0xb002:0xb001,0x81);
 }else if(id==68){
  w(0xf000,0x1b);assert(r(0x8100)==22);w(0x6111,0x33);w(0xf000,0x0b);w(0x6111,0x44);w(0xf000,0x1b);assert(r(0x6111)==0x33);w(0x8000,3);assert(chr(0)==6);
  w(0xc000,3);w(0xd000,7);w(0xe000,0x10);assert(vnapage[0][0]==3&&vnapage[1][0]==7);
 }else if(id==69){
  w(0x8000,9);w(0xa000,3);assert(r(0x8100)==3);
  w(0x8000,0);w(0xa000,6);assert(chr(0)==6);
  w(0x8000,8);w(0xa000,0xc0);
  w(0x8000,14);w(0xa000,1);w(0x8000,15);w(0xa000,0);w(0x8000,13);w(0xa000,0x81);
  irq(2);assert(X.IRQlow&FCEU_IQEXT);
  w(0xc000,0);w(0xe000,0x80);w(0xc000,7);w(0xe000,0x3e);w(0xc000,8);w(0xe000,15);
 }else if(id==85){
  w(0x8000,3);assert(r(0x8100)==3);w(0xa000,6);assert(chr(0)==6);
  w(0x9010,0x30);w(0x9030,0x10);w(0x9010,0x10);w(0x9030,0x80);w(0x9010,0x20);w(0x9030,0x15);
  w(0xe010,254);w(0xf000,2);irq(228);assert(X.IRQlow&FCEU_IQEXT);
 }
 if(ram){w(0x6111,0x5a);assert(r(0x6111)==0x5a);}
 for(unsigned i=0;i<3;i++)assert(!fc_frame(0));
 std::vector<uint8> save(122880);unsigned n=fc_state_store(save.data(),save.size());assert(n);
 unsigned bank=r(0x8100),ch=chr(0);assert(!fc_frame(0));auto hash=fc_audio_hash();auto pixels=fc_video_hash();
 if(ram)w(0x6111,0);
 assert(fc_state_load(save.data(),n));assert(r(0x8100)==bank&&chr(0)==ch);
 if(ram)assert(r(0x6111)==0x5a);
 assert(!fc_frame(0));assert(fc_audio_hash()==hash&&fc_video_hash()==pixels);
 // Repeated restore must not grow mapper state registrations.
 for(unsigned i=0;i<70;i++)assert(fc_state_load(save.data(),n));
 assert(!FC_Error);assert(fc_state_store(save.data(),save.size())==n);
 printf("PASS mapper %u %s q%u battery%u banking/latches/IRQ/RAM/audio/live state (%u bytes)\n",id,pal?"PAL":"NTSC",quality,battery,n);
}

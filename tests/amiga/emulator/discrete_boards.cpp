/* Original board tests; no commercial ROM data. */
#include "platform.h"
#include "core.h"
#include "cartridge.h"
#include "unif.h"
#include <cassert>
#include <vector>
#include <cstdlib>
extern unsigned fc_state_store(uint8*,unsigned);
extern int fc_state_load(const uint8*,unsigned);

static std::vector<uint8> image(unsigned id,unsigned sub,bool nes2,bool nina){
 unsigned prg=nina?65536:262144,chr=nina?65536:0;
 std::vector<uint8> r(16+prg+chr,0);memcpy(r.data(),"NES\032",4);
 r[4]=prg/16384;r[5]=chr/8192;r[6]=(id<<4)|1;r[7]=(id&240)|(nes2?8:0);
 if(nes2){r[8]=sub<<4;r[10]=nina?7:0;r[11]=chr?0:7;}
 for(unsigned b=0;b<prg/8192;b++)memset(r.data()+16+b*8192,b,8192);
 for(unsigned b=0;b<chr/4096;b++)memset(r.data()+16+prg+b*4096,0x80+b,4096);
 return r;
}
static unsigned read(unsigned a){return ARead[a](a);}
static void write(unsigned a,unsigned v){BWrite[a](a,v);}
static void mirroring(unsigned mode){
 for(unsigned i=0;i<4;i++)assert(vnapage[i]==NTARAM+1024*(mode<2?(mode==1?i&1:i>>1):mode-2));
}
int main(int argc,char**argv){
 assert(argc==5);unsigned id=atoi(argv[1]),sub=atoi(argv[2]);bool nes2=atoi(argv[3]),nina=atoi(argv[4]);
 auto r=image(id,sub,nes2,nina);assert(nes_cartridge(r.data(),r.size())==(int)id);
 auto bad=r;bad[6]|=2;assert(nes_cartridge(bad.data(),bad.size())<0);
 if(nes2){bad=r;bad[8]=3<<4;assert(nes_cartridge(bad.data(),bad.size())<0);
  bad=r;bad[10]=nina?0:7;assert(nes_cartridge(bad.data(),bad.size())<0);}
 assert(!fc_init(r.data(),r.size()));mirroring(id==71&&nes2&&sub==1?2:1);
 if(id==71){
  std::vector<uint8> initial(122880);unsigned count=fc_state_store(initial.data(),initial.size());assert(count);
  write(0x9000,0x10);assert(fc_state_load(initial.data(),count));
  mirroring(nes2&&sub==1?2:1);
 }
 if(id==34&&nina){
  // All three registers also store their value in ordinary RAM.
  write(0x7ffd,1);write(0x7ffe,5);write(0x7fff,12);
  assert(read(0x8000)==4&&read(0x7ffd)==1&&read(0x7ffe)==5&&read(0x7fff)==12);
  assert(VPage[0][0]==0x85&&VPage[4][0x1000]==0x8c);
  write(0x8000,0);assert(read(0x8000)==4); // ROM writes are not NINA registers.
  write(0x6000,0x67);assert(read(0x6000)==0x67);
 }else if(id==34){
  write(0x8000,7);assert(read(0x8000)==0); // AND conflict with ROM byte zero.
  r[16+0x100]=0xff;write(0x8100,3);assert(read(0x8000)==12);
  write(0x7ffd,0);assert(read(0x8000)==12); // No NINA register alias.
  mirroring(1);
 }else{
  write(0x8000,5);write(0xa000,6);assert(read(0x8000)==0);
  write(0x8000,0x10);mirroring(nes2&&sub==1?3:1);
  write(0x8fff,0);mirroring(nes2&&sub==1?2:1);
  write(0xc000,3);assert(read(0x8000)==6&&read(0xc000)==30);
  write(0x9000,0x10);mirroring(!nes2||sub==1?3:1);
 }
 if(!nina)VPage[0][0]=0x6e;
 std::vector<uint8> save(122880);unsigned n=fc_state_store(save.data(),save.size());assert(n);
 unsigned prg=read(0x8000),chr=VPage[0][0];auto mirror=vnapage[0];
 write(0xc000,0);write(0x7ffd,0);write(0x7ffe,0);write(0x9000,0);
 if(!nina)VPage[0][0]=0;
 assert(fc_state_load(save.data(),n));
 assert(read(0x8000)==prg&&VPage[0][0]==chr&&vnapage[0]==mirror);
 if(nina)assert(read(0x6000)==0x67&&read(0x7ffd)==1&&read(0x7ffe)==5);
 printf("PASS mapper %u sub%u NES%u %s: address decode, banking, mirroring, RAM and state restore\n",id,sub,nes2?2:1,nina?"NINA":"discrete");
}

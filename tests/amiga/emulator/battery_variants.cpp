/* Synthetic CRC-selected layouts, not copies of the games in the database. */
#include "platform.h"
#include "core.h"
#include "cartridge.h"
#include "unif.h"
#include <cassert>
#include <vector>
#include <cstdlib>
extern unsigned fc_battery(uint8 **);
extern unsigned fc_state_store(uint8*,unsigned);
extern int fc_state_load(const uint8*,unsigned);
static void patch_crc(std::vector<uint8>&r,uint32 target){
 uint32 basis[32]={0},masks[32]={0};unsigned end=r.size()-4;
 uint32 initial=fc_unif_crc(r.data()+16,r.size()-16);
 for(unsigned i=0;i<32;i++){
  r[end+i/8]^=1u<<(i%8);uint32 x=fc_unif_crc(r.data()+16,r.size()-16)^initial,mask=1u<<i;
  r[end+i/8]^=1u<<(i%8);
  for(int b=31;b>=0;b--)if(x&(1u<<b)){
   if(basis[b]){x^=basis[b];mask^=masks[b];}else{basis[b]=x;masks[b]=mask;break;}
  }
 }
 uint32 x=target^initial,mask=0;
 for(int b=31;b>=0;b--)if(x&(1u<<b)){assert(basis[b]);x^=basis[b];mask^=masks[b];}
 assert(!x);for(unsigned i=0;i<4;i++)r[end+i]^=mask>>(8*i);
 assert(fc_unif_crc(r.data()+16,r.size()-16)==target);
}
static void write(unsigned a,unsigned v){BWrite[a](a,v);}
static void serial(unsigned a,unsigned v){for(unsigned i=0;i<5;i++){timestamp+=10;write(a,(v>>i)&1);}}
int main(int argc,char**argv){
 assert(argc==6);unsigned id=atoi(argv[1]),kb=atoi(argv[3]),saved_kb=atoi(argv[4]),nes2=atoi(argv[5]);
 uint32 crc=strtoul(argv[2],nullptr,16);
 std::vector<uint8>rom(16+131072+32768,0);memcpy(rom.data(),"NES\032",4);
 rom[4]=8;rom[5]=4;rom[6]=(id<<4)|2;
 if(nes2){rom[7]=8;rom[10]=(id==1?7:9)<<4;}
 patch_crc(rom,crc);assert(nes_cartridge(rom.data(),rom.size())==(int)id);
 assert(!fc_init(rom.data(),rom.size()));assert(PRGsize[0x10]==kb*1024);
 uint8*p;unsigned n=fc_battery(&p);assert(p&&n==saved_kb*1024);
 if(id==1){
  serial(0x8000,0x1c);serial(0xa000,0);write(0x6000,0x31);
  if(kb==16){serial(0xa000,0x10);write(0x6000,0x72);assert(p[0]==0x72);serial(0xa000,0);assert(ARead[0x6000](0x6000)==0x31);}
  else assert(p[0]==0x31);
 }else{
  write(0x5102,2);write(0x5103,1);
  for(unsigned b=0;b<kb/8;b++){
   unsigned bank=kb==16?b*4:b;write(0x5113,bank);write(0x6000,0x40+b);
   assert(PRGptr[0x10][b*8192]==0x40+b);
  }
 }
 std::vector<uint8>ram(PRGptr[0x10],PRGptr[0x10]+kb*1024),state(122880);
 unsigned count=fc_state_store(state.data(),state.size());assert(count);
 memset(PRGptr[0x10],0xee,kb*1024);assert(fc_state_load(state.data(),count));
 assert(!memcmp(PRGptr[0x10],ram.data(),ram.size()));
 printf("PASS mapper %u CRC %08x NES%u: %u KiB RAM, %u KiB persistent region, bank separation and state restore\n",id,crc,nes2?2:1,kb,saved_kb);
}

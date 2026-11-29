"""Bounded candidate for MMC2/4, Namco, VRC and Sunsoft boards.

Adapt the pinned vendor in an isolated build; never edit the vendor snapshot.
State additions contain values, not process addresses. Existing boards retain
their state layouts. See docs/extended-mappers.md for the acceptance scope.
"""
from pathlib import Path
import re
import subprocess
from prepare_trainers import once

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / 'development/fceux-full/vendor/src/boards'
IDS = (9, 10, 19, 21, 22, 23, 24, 25, 26, 68, 69, 85)
SOURCES = ('mmc2and4.cpp', 'n106.cpp', 'vrc2and4.cpp', 'vrc6.cpp',
           'vrc7.cpp', '68.cpp', '69.cpp', 'emu2413.cpp')


def function(text, name, body):
    """Replace one entire C function, leaving neighbouring declarations intact."""
    m = re.search(r'(?m)^(?:static )?(?:INLINE )?\w+(?: \*)?\s*' + name + r'\([^;]*?\)\s*\{', text)
    if not m:
        raise ValueError(name)
    first = text.index('{', m.start()); end = first + 1; depth = 1
    while depth:
        depth += (text[end] == '{') - (text[end] == '}'); end += 1
    return text[:m.start()] + body + text[end:]


def gate(path):
    p = Path(path); s = p.read_text()
    s = once(s, '&&id!=90)return 0;', '&&id!=90' + ''.join(f'&&id!={i}' for i in IDS) + ')return 0;')
    battery = (10, 19, 21, 23, 24, 25, 26, 68, 69, 85)
    s = once(s, 'if(v.battery&&id!=1&&id!=4&&id!=5)return 0;',
             'if(v.battery&&id!=1&&id!=4&&id!=5' + ''.join(f'&&id!={i}' for i in battery) + ')return 0;')
    s = once(s, 'unsigned expected=(id==1||id==4||nina)?8192:id==5?32768:0;',
             'unsigned expected=(id==1||id==4||nina||' + '||'.join(f'id=={i}' for i in battery) + ')?8192:id==5?32768:0;')
    # Register wiring variants are not guessed from nonzero NES 2.0 submappers.
    # Preserve the existing submapper-0 legacy decoding for this first candidate.
    s = once(s, 'if((id==5||id==90)&&!v.chr)return 0;', '''if((id==5||id==90||id==9||id==10||id==19||id==68)&&!v.chr)return 0;
 if((id==9||id==10||id==21||id==22||id==23||id==25||id==68)&&v.prg>262144)return 0;
 if(id==9&&(v.prg<32768||v.prg>131072||v.chr>131072))return 0;
 if(id==10&&v.chr>131072)return 0;''')
    p.write_text(s)


def opll(core):
    """Generate exact upstream tables at our fixed 32 kHz source rate.

    Removes runtime libm and allocation dependencies from the freestanding A9
    payload. Host output resampling does not change this synthesis rate.
    """
    s = (VENDOR / 'emu2413.c').read_text()
    (core / 'emu2413.h').write_text((VENDOR / 'emu2413.h').read_text())
    tables = re.findall(r'static (u?int(?:16|32)) (\w+)(\[[^;]+);', s)
    tables = [(typ, name, dims) for typ, name, dims in tables
              if name in ('fullsintable', 'halfsintable', 'pmtable', 'amtable',
                          'DB2LIN_TABLE', 'AR_ADJUST_TABLE', 'dphaseARTable',
                          'dphaseDRTable', 'rksTable')]
    harness = s + '\nint main(void){maketables(3579545,32000);\n'
    for typ, name, dims in tables:
        harness += (f'printf("static {typ} {name}{dims} = {{");'
                    f'for(unsigned i=0;i<sizeof({name})/sizeof({typ});i++)'
                    f'printf("%d,",(int)(({typ}*){name})[i]);puts("}};");\n')
    harness += 'printf("static uint32 pm_dphase=%u,am_dphase=%u;\\n",pm_dphase,am_dphase);return 0;}\n'
    (core / 'opll_tables_host.c').write_text(harness)
    subprocess.run(['clang', '-w', '-O2', str(core / 'opll_tables_host.c'), '-lm', '-o', str(core / 'opll_tables_host')], check=True)
    generated = subprocess.check_output([str(core / 'opll_tables_host')], text=True)
    (core / 'opll_tables.h').write_text('/* Generated from pinned emu2413 at 3579545 Hz / 32000 samples/s. */\n' + generated)
    for typ, name, dims in tables:
        s = once(s, f'static {typ} {name}{dims};', '')
    s = once(s, 'static uint32 pm_dphase;', '').replace('static uint32 am_dphase;', '')
    s = once(s, 'static uint16 *waveform[2]', '#include "opll_tables.h"\nstatic uint16 *waveform[2]')
    for name in ('makeAdjustTable', 'makeDB2LinTable', 'lin2db', 'makeSinTable',
                 'makePmTable', 'makeAmTable',
                 'makeDphaseARTable', 'makeDphaseDRTable', 'makeRksTable', 'internal_refresh'):
        s = function(s, name, '')
    s = function(s, 'maketables', '')
    s = once(s, '#define rate_adjust(x)', '#define rate_adjust_unused(x)')
    s = once(s, '/* Input clock */', '''// Initialization-only exact integer division, no soft-float/libm runtime.
static uint32 opll_ratio(uint32 x){
 // x <= 490560 in the phase table. This lower reciprocal estimate is
 // at most one below the exact rounded quotient over that whole domain.
 uint64 n=(uint64)x*3579545u+1152000u;
 uint32 q=((uint64)x*26065451u+8388608u)>>24;
 return q+(n-(uint64)q*2304000u>=2304000u);
}
#define rate_adjust(x) opll_ratio(x)
/* Input clock */''')
    s = function(s, 'makeTllTable', '''static void makeTllTable(void){
 static const int kl8[16]={0,144,192,222,240,258,270,282,288,300,306,312,318,324,330,336};
 for(int f=0;f<16;f++)for(int b=0;b<8;b++)for(int t=0;t<64;t++)for(int k=0;k<4;k++){
  int tmp=(kl8[f]-48*(7-b))/8;
  tllTable[f][b][t][k]=t*2+((k&&tmp>0)?((tmp>>(3-k))*8)/3:0);
 }
}''')
    s = once(s, '\tmaketables(clk, rate);', '\tif(clk!=3579545 || rate!=32000){FC_Error=13;return NULL;}\n makeDphaseTable();makeTllTable();')
    s = s.replace('static uint32 clk = 844451141;', 'static const uint32 clk = 3579545;').replace('static uint32 rate = 3354932;', 'static const uint32 rate = 32000;')
    s = function(s, 'OPLL_set_rate', 'void OPLL_set_rate(OPLL *, uint32 r){if(r!=32000)FC_Error=13;}')
    s = function(s, 'OPLL_set_quality', 'void OPLL_set_quality(OPLL *, uint32 q){if(q)FC_Error=13;}')
    s = function(s, 'OPLL_calc', 'int16 OPLL_calc(OPLL *opll){return calc(opll);}')
    s = s.replace('#include <stdio.h>\n#include <stdlib.h>\n#include <string.h>\n#include <math.h>', '#include "platform.h"')
    s = s.replace('calloc(sizeof(OPLL), 1)', 'FCEU_gmalloc(sizeof(OPLL))').replace('free(opll);', 'FCEU_gfree(opll);')
    s = s.replace('(1 << 31)', '(1u << 31)')
    # Waveform pointers are derived, never loaded from a saved address.
    s += '\nvoid OPLL_rebind(OPLL *o){for(unsigned i=0;i<12;i++)o->slot[i].sintbl=waveform[o->slot[i].patch.WF&1];}\n'
    (core / 'emu2413.cpp').write_text(s)


def prepare(core):
    core = Path(core)
    for name in SOURCES[:-1]:
        s = (VENDOR / name).read_text().replace('#include "mapinc.h"', '#include "platform.h"\n#include "core.h"\nextern uint8 *UNIFchrrama;')
        # All new mapper allocations fit the existing arena. Fail before a
        # mapper dereferences a failed allocation.
        s = re.sub(r'(WRAM = \(uint8\*\)FCEU_gmalloc\(WRAMSIZE\);)', r'\1\n\tif(!WRAM)return;', s)
        if name == 'mmc2and4.cpp':
            a = s.index('\tuint8 l, h = A >> 8;', s.index('static void MMC2and4PPUHook'))
            b = s.index('\n}', a)
            s = s[:a] + '''    // MMC2 low-half latch matches one address; MMC4 matches eight.
    unsigned mask = is10 ? 0x3ff8 : 0x3fff;
    if ((A & mask) == 0x0fd8) { latch0=0;setchr4(0,creg[0]); }
    else if ((A & mask) == 0x0fe8) { latch0=1;setchr4(0,creg[1]); }
    else if ((A & 0x3ff8) == 0x1fd8) { latch1=0;setchr4(0x1000,creg[2]); }
    else if ((A & 0x3ff8) == 0x1fe8) { latch1=1;setchr4(0x1000,creg[3]); }''' + s[b:]
        elif name == 'n106.cpp':
            # One contiguous persistent region preserves internal sound RAM too.
            s = s.replace('static uint8 WRAM[8192];\nstatic uint8 IRAM[128];',
                          'static uint8 battery_ram[8320];\n#define WRAM battery_ram\n#define IRAM (battery_ram+8192)')
            s = s.replace('info->SaveGameLen[0] = 8192;\n\t\tinfo->SaveGame[1] = IRAM;\n\t\tinfo->SaveGameLen[1] = 128;', 'info->SaveGameLen[0] = sizeof(battery_ram);')
            s = s.replace('(double)(V & 0xF) * 576716', '(V & 0xF) * 576716u')
            s = once(s, 'static int is210;', '''static uint32 namco_div(uint64 n,uint64 d){
 uint64 rem=0;uint32 q=0;
 for(int i=63;i>=0;i--){rem=(rem<<1)|((n>>i)&1u);if(rem>=d){rem-=d;if(i<31)q|=1u<<i;else return 0x7fffffffu;}}
 return q;
}
static int is210;''')
            s = once(s, 'inc = (long double)(FSettings.SndRate << 15) / ((long double)freq * 21477272 / ((long double)0x400000 * c * 45));',
                     'inc = namco_div((uint64)FSettings.SndRate*32768u*0x400000u*c*45u,(uint64)freq*21477272u);')
            # The old commented CHR-RAM path aliases CIRAM, not an extra heap.
            s = s.replace('//\t\tsetchr1r(0x10,x<<10,V&7);', '\t\tsetchr1r(0x10,x<<10,V&1);')
            s = once(s,'void Mapper19_Init(CartInfo *info) {','void Mapper19_Init(CartInfo *info) {\n SetupCartCHRMapping(0x10,NTARAM,2048,1);')
            s = once(s, '\tGameExpSound.RChange = M19SC;\n\tmemset', '\tGameExpSound.RChange = M19SC;\n\tGameExpSound.Fill=NamcoSound;GameExpSound.HiFill=DoNamcoSoundHQ;GameExpSound.HiSync=SyncHQ;\n\tmemset')
            s = once(s, '\tSyncPRG();\n\tFixNTAR();', '\tGameExpSound.Fill=NamcoSound;GameExpSound.HiFill=DoNamcoSoundHQ;GameExpSound.HiSync=SyncHQ;\n\tSyncPRG();\n\tFixNTAR();')
            s += '\nvoid fc_namco_battery_loaded(){for(int i=0x40;i<0x80;i++)FixCache(i,IRAM[i]);}\n'
            s = once(s, '\tAddExState(IRAM, 128, 0, "IRAM");', '''\tAddExState(IRAM, 128, 0, "IRAM");
    AddExState(&IRQCount,2,0,"IRQC");AddExState(&IRQa,1,0,"IRQA");
    AddExState(&dopol,1,0,"ADDR");AddExState(&gorfus,1,0,"CRAM");AddExState(&gorko,1,0,"CTRL");
    AddExState(PlayIndex,sizeof(PlayIndex),0,"PHAS");AddExState(vcount,sizeof(vcount),0,"VCNT");
    AddExState(&CVBC,4,0,"CVBC");AddExState(&dwave,4,0,"DWAV");''')
        elif name == 'vrc2and4.cpp':
            s = once(s, 'static uint16 weirdo = 0;', 'static uint16 weirdo = 0;\nstatic uint8 irqmode;')
            s = once(s, '{ &IRQa, 1, "IRQA" },', '{ &IRQa, 1, "IRQA" },\n {&acount,2,"IPRE"},{&weirdo,2,"WEIR"},{&irqmode,1,"IMOD"},')
            s = s.replace('acount = 0; IRQCount = IRQLatch;', 'acount = 0; irqmode=V&4; IRQCount = IRQLatch;')
            s = s.replace('acount += a * 3;', 'acount += irqmode ? a * LCYCS : a * 3;')
            # VRC4 mapper21 boards have WRAM just like mapper23/25.
            s = once(s, 'static void M21Power(void) {', 'static void M21Power(void) {\n setprg8r(0x10,0x6000,0);SetReadHandler(0x6000,0x7fff,CartBR);SetWriteHandler(0x6000,0x7fff,CartBW);')
            s = once(s, 'void Mapper21_Init(CartInfo *info) {', 'void VRC24_Init(CartInfo *info);\nvoid Mapper21_Init(CartInfo *info) {')
            start=s.index('void Mapper21_Init');end=s.index('void Mapper22_Init',start)
            block=s[start:end].replace('AddExState(&StateRegs, ~0, 0, 0);','VRC24_Init(info);')
            s=s[:start]+block+s[end:]
        elif name == 'vrc6.cpp':
            for dest,channel in [('vpsg1[A & 3]',0),('vpsg1[4 | (A & 3)]',1),('vpsg2[A & 3]',2)]:
                s=once(s,f'{dest} = V;\n\t\tif (sfun[{channel}]) sfun[{channel}]();',f'if (sfun[{channel}]) sfun[{channel}]();\n\t\t{dest} = V;')
            s = once(s, 'static uint8 IRQLatch, IRQa, IRQd;', 'static uint8 IRQLatch, IRQa, IRQd, irqmode;')
            s = once(s, '{ &CycleCount, 4, "CYCC" },', '{ &CycleCount, 4, "CYCC" },\n {&irqmode,1,"IMOD"},')
            s = s.replace('IRQa = V & 2;', 'IRQa = V & 2;irqmode=V&4;').replace('CycleCount += a * 3;', 'CycleCount += irqmode ? a*341 : a*3;')
            s = s.replace('if (is26)\n\t\tsetprg8r', 'setprg8r')
            # Allocate RAM for both wire variants, not only mapper26.
            start=s.index('void Mapper24_Init');end=s.index('void NSFVRC6_Init',start)
            s=s[:start]+'''void Mapper26_Init(CartInfo *info);
void Mapper24_Init(CartInfo *info) { Mapper26_Init(info);is26=0; }
'''+s[s.index('void Mapper26_Init',start):end]+s[end:]
            # Local static oscillator state must survive save/load.
            pos=s.index('static SFORMAT SStateRegs')
            s=s[:pos]+'''static int32 saw1phaseacc,lqphase,hqphase;
static uint8 lqb3,hqb3;static uint32 duff;
'''+s[pos:]
            s=s.replace('\t\tstatic int32 saw1phaseacc = 0;', '').replace('\t\tstatic uint32 duff = 0;', '')
            a=s.index('static void DoSawV(void) {');b=s.index('static INLINE void DoSQVHQ',a)
            t=s[a:b].replace('\t\tstatic uint8 b3 = 0;', '').replace('\t\tstatic int32 phaseacc = 0;', '')
            s=s[:a]+re.sub(r'\bb3\b','lqb3',re.sub(r'\bphaseacc\b','lqphase',t))+s[b:]
            a=s.index('static void DoSawVHQ(void) {');b=s.index('void VRC6Sound(',a)
            t=s[a:b].replace('\tstatic uint8 b3 = 0;', '').replace('\tstatic int32 phaseacc = 0;', '')
            s=s[:a]+re.sub(r'\bb3\b','hqb3',re.sub(r'\bphaseacc\b','hqphase',t))+s[b:]
            s=once(s, '{ vpsg2, 4, "PSG2" },', '''{ vpsg2, 4, "PSG2" },
 {cvbc,sizeof(cvbc),"BC"},{vcount,sizeof(vcount),"VC"},{dcount,sizeof(dcount),"DC"},
 {&saw1phaseacc,4,"SAW"},{&lqphase,4,"LQP"},{&hqphase,4,"HQP"},
 {&lqb3,1,"LQB"},{&hqb3,1,"HQB"},{&duff,4,"DUFF"},''')
            # Rate/quality changes must not append registrations repeatedly.
            s=s.replace('\tAddExState(&SStateRegs, ~0, 0, 0);','')
            s=once(s,'\tis26 = 1;', '\tis26 = 1;\n AddExState(SStateRegs,~0u,0,0);')
        elif name == '68.cpp':
            # Standard Sunsoft-4 uses four PRG-bank bits. The pinned source
            # always applied the DCS daughterboard's three-bit decode.
            s=once(s,'static uint8 kogame, prg_reg, nt1, nt2, mirr;',
                   'static uint8 kogame, prg_reg, nt1, nt2, mirr, ram_enable;')
            s=once(s,'{ &prg_reg, 1, "PRG" },','{ &prg_reg, 1, "PRG" },\n {&ram_enable,1,"RAMEN"},')
            s=once(s,'prg_reg = V & 7;', 'prg_reg = V & 15;ram_enable=V&16;')
            s=once(s,'static void M68Power(void) {', 'static DECLFR(M68RAMRead){return ram_enable?CartBR(A):X.DB;}\nstatic DECLFW(M68RAMWrite){if(ram_enable)CartBW(A,V); }\nstatic void M68Power(void) {\n ram_enable=0;')
            s=s.replace('SetReadHandler(0x6000, 0x7FFF, CartBR);','SetReadHandler(0x6000, 0x7FFF, M68RAMRead);')
            s=s.replace('SetReadHandler(0x8000, 0xBFFF, M68Read);','SetReadHandler(0x8000, 0xBFFF, CartBR);')
            s=once(s,'SetWriteHandler(0x6000, 0x6000, M68WriteLo);\n\tSetWriteHandler(0x6001, 0x7FFF, CartBW);','SetWriteHandler(0x6000, 0x7FFF, M68RAMWrite);')
        elif name == '69.cpp':
            s = function(s, 'M69IRQHook', '''static void M69IRQHook(int a){
 if(IRQa&0x80){if((IRQa&1)&&a>IRQCount)X6502_IRQBegin(FCEU_IQEXT);IRQCount=(IRQCount-a)&0xffff;}
}''')
            s=s.replace('\tAddExState(&SStateRegs, ~0, 0, 0);','')
            s=once(s,'void Mapper69_Init(CartInfo *info) {','void Mapper69_Init(CartInfo *info) {\n AddExState(SStateRegs,~0u,0,0);')
            s=once(s,'GameExpSound.HiSync = AYHiSync;', 'GameExpSound.HiSync = AYHiSync;\n GameExpSound.Fill=AYSound;GameExpSound.HiFill=AYSoundHQ;')
            s=once(s, '{ sreg, 14, "SREG" },', '{ sreg, 14, "SREG" },\n {vcount,sizeof(vcount),"VC"},{dcount,sizeof(dcount),"DC"},{CAYBC,sizeof(CAYBC),"BC"},')
        elif name == 'vrc7.cpp':
            s = once(s, 'static uint8 IRQLatch, IRQa, IRQd;', 'static uint8 IRQLatch, IRQa, IRQd, irqmode;')
            s = once(s, '{ &CycleCount, 4, "CYCC" },', '{ &CycleCount, 4, "CYCC" },\n {&irqmode,1,"IMOD"},')
            s = s.replace('IRQa = V & 2;', 'IRQa = V & 2;irqmode=V&4;').replace('CycleCount += a * 3;', 'CycleCount += irqmode ? a*341 : a*3;')
            s=s.replace('static OPLL **VRC7Sound_saveptr = &VRC7Sound;', '''void OPLL_rebind(OPLL*);
static void VRC7RegisterState(){
 // All fields before slot[] are values. Each slot excludes its waveform pointer.
 AddExState(VRC7Sound,offsetof(OPLL,slot),0,"OPLL");
 for(unsigned i=0;i<12;i++){
  OPLL_SLOT *p=&VRC7Sound->slot[i];
  AddExState(p,offsetof(OPLL_SLOT,sintbl),0,"SLOT");
  AddExState(&p->phase,sizeof(*p)-offsetof(OPLL_SLOT,phase),0,"PHAS");
 }
 AddExState(&VRC7Sound->mask,4,0,"MASK");AddExState(&dwave,4,0,"DWAV");
}''')
            s=s.replace('\t{ (void**)VRC7Sound_saveptr, sizeof(*VRC7Sound) | FCEUSTATE_INDIRECT, "VRC7"  },', '')
            s=once(s,'\tOPLL_reset(VRC7Sound);\n\tOPLL_reset(VRC7Sound);', '\tif(!VRC7Sound)return;\n\tOPLL_reset(VRC7Sound);\n GameExpSound.Fill=UpdateOPL;GameExpSound.NeoFill=UpdateOPLNEO;')
            s=once(s,'static void StateRestore(int version) {\n\tSync();','static void StateRestore(int version) {\n OPLL_rebind(VRC7Sound);GameExpSound.Fill=UpdateOPL;GameExpSound.NeoFill=UpdateOPLNEO;\n\tSync();')
            s=once(s,'\tVRC7_ESI();\n\tAddExState', '\tVRC7_ESI();\n if(!VRC7Sound)return;\n VRC7RegisterState();\n\tAddExState')
        (core / name).write_text(s)
    opll(core)
    p=core/'compat_core.cpp';s=p.read_text()
    s=once(s,'void fc_battery_loaded(){','void fc_battery_loaded(){\n if(GameInfo->mappernum==19)fc_namco_battery_loaded();')
    s=once(s,'static unsigned chosen_pal;', 'void fc_namco_battery_loaded();'+''.join(f'void Mapper{i}_Init(CartInfo*);' for i in IDS)+'\nstatic unsigned chosen_pal;')
    s=once(s,'else if(id==90)Mapper90_Init(&cart);','else if(id==90)Mapper90_Init(&cart);'+''.join(f'else if(id=={i})Mapper{i}_Init(&cart);' for i in IDS))
    p.write_text(s)

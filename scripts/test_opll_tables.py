#!/usr/bin/env python3
"""Compare prepared integer tables and 16 FM instruments to pinned upstream."""
import argparse,subprocess
from pathlib import Path
r=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--core',type=Path,default=r/'.context/extended-native/core');a=p.parse_args();c=a.core.resolve();v=r/'development/fceux-full/vendor/src/boards'
checks=(r/'tests/amiga/emulator/opll_reference.inc').read_text();base=r/'development/beta-20261015/source/amiga/fceux_bench'
shim='\nint FC_Error;void *FCEU_gmalloc(uint32 n){return calloc(1,n);}void FCEU_gfree(void*p){free(p);}\n'
for name,src,extra in [('reference',v/'emu2413.c',''),('prepared',c/'emu2413.cpp',shim)]:
 source=c/(name+'_check.cpp');source.write_text('#include "'+str(src)+'"\n'+extra+checks)
 subprocess.run(['clang++','-w','-O2','-I'+str(c),'-I'+str(base),str(source),'-o',str(c/name)],check=True)
 (c/(name+'.txt')).write_bytes(subprocess.check_output([str(c/name)]))
assert (c/'reference.txt').read_bytes()==(c/'prepared.txt').read_bytes()
# Reciprocal division agrees with exact arithmetic over the whole table domain.
for x in range(490561):
 q=(x*26065451+8388608)>>24;n=x*3579545+1152000
 assert q+(n-q*2304000>=2304000)==n//2304000
print('PASS exact OPLL tables, 16 instrument PCM sequences, 490561 integer ratios')

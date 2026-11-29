#!/usr/bin/env python3
"""Prepare and exercise the additional board candidate without hardware access."""
import os,sys,shutil,subprocess
from pathlib import Path
from prepare_trainers import prepare_core
from prepare_battery import core as battery
from prepare_cartridge_formats import core as formats
from prepare_extended_mappers import prepare,gate,IDS,SOURCES
from prepare_audio_states import prepare_core as hq_states
r=Path(__file__).resolve().parents[1];o=r/'.context/extended-native';c=o/'core'
shutil.copytree(r/'development/beta-20261015/source/core',c,dirs_exist_ok=True)
shutil.copytree(r/'development/mapper78-20261019/core',c,dirs_exist_ok=True)
shutil.copytree(r/'development/cartridge-formats',o/'common',dirs_exist_ok=True)
prepare_core(c);battery(c);formats(c);prepare(c);gate(o/'common/cartridge.h');hq_states(c)
files=[c/(n+'.cpp')for n in ['x6502','ppu','sound','filter','cart','90','mmc1','mmc3','mmc5','datalatch','compat_core','34','71']]+[c/n for n in SOURCES]
cmd=['clang++','-std=c++14','-DDINGUX','-DNES_PLAYER','-DFC_STATES','-O1','-g','-fwrapv','-fno-exceptions','-fno-rtti','-Wno-deprecated-register','-Wno-writable-strings','-Wno-non-c-typedef-for-linkage','-Wno-missing-braces','-fsanitize=address,undefined','-fno-sanitize=array-bounds,pointer-overflow','-fno-sanitize-recover=all','-I'+str(o/'common'),'-I'+str(c),'-I'+str(r/'development/beta-20261015/source/amiga/fceux_bench'),*map(str,files),str(r/'development/beta-20261015/source/amiga/fceux_player/compat/memory.cpp'),str(r/'tests/amiga/emulator/extended_mappers.cpp'),'-o',str(o/'boards')]
subprocess.run(cmd,check=True)
env=dict(os.environ,ASAN_OPTIONS='detect_leaks=0')
for mapper in IDS:
 for pal in (0,1):
  for quality in (0,1):
   for battery in ((0,) if mapper in (9,22) else (0,1)):
    subprocess.run([str(o/'boards'),str(mapper),str(pal),str(quality),str(battery)],env=env,check=True)

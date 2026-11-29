#!/usr/bin/env python3
"""Execute added mapper banking/audio/state paths in the exact ARM image."""
import argparse,json,struct
from pathlib import Path
from prepare_extended_mappers import IDS
from test_console_jit_core import Machine
from model_neon import correct_cpacr_read
from unicorn.arm_const import UC_ARM_REG_C1_C0_2,UC_ARM_REG_FPEXC
p=argparse.ArgumentParser();p.add_argument('--build',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--mapper',type=int);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
def rom(id,pal):
 prg=131072 if id==9 else 262144;chs=131072
 r=bytearray(16+prg+chs);r[:4]=b'NES\x1a';r[4]=prg//16384;r[5]=chs//8192;r[6]=(id<<4&255)|1;r[7]=(id&240)|8;r[10]=0 if id in(9,22) else 7;r[12]=pal
 for b in range(prg//8192):
  off=16+b*8192;r[off:off+8192]=bytes([b])*8192
  r[off:off+4]=b'\x78\x4c\x01\xe0'
  for v in(0x1ffa,0x1ffc,0x1ffe):r[off+v:off+v+2]=b'\0\xe0'
 for b in range(chs//1024):r[16+prg+b*1024:16+prg+(b+1)*1024]=bytes([b])*1024
 return bytes(r)
def setup(r,pal,base):
 m=Machine(a.build/'player/fceux.elf',a.build/'core/elf.py',48*1024**2,base);correct_cpacr_read(m)
 m.u.reg_write(UC_ARM_REG_C1_C0_2,0xf00000);m.u.reg_write(UC_ARM_REG_FPEXC,0x40000000);m.u.ctl_flush_tb()
 m.call('_Z13fc_set_regionj',pal);m.u.mem_write(base+0x100000,r)
 m.syms['nes_init']=m.syms['_Z8nes_initPKhjPtS1_']
 assert m.call('nes_init',base+0x100000,len(r),base+0x90000,base+0xb0000)==0
 return m
def handler(m,table,addr,*args):
 m.syms['handler']=struct.unpack('<I',m.u.mem_read(m.syms[table]+addr*4,4))[0]
 return m.call('handler',addr,*args)
def w(m,addr,val):handler(m,'BWrite',addr,val)
def read(m,addr):return handler(m,'ARead',addr)
def frame(m):
 assert m.call('_Z9nes_framehPFivE',0,0)==0
 return {k:m.call(v) for k,v in [('cycles','_Z9fc_cyclesv'),('pixels','_Z8nes_hashv'),('audio','_Z13fc_audio_hashv'),('samples','_Z10fc_samplesv'),('nonzero','_Z10fc_nonzerov')]}
def configure(m,id):
 if id in(9,10):w(m,0xa000,3);w(m,0xb000,4);w(m,0xc000,5)
 elif id==19:
  w(m,0xe000,3)
  # One 32-sample wavetable channel with a non-constant waveform.
  for reg,val in [(i,(i*7)&255) for i in range(16)]+[(0x78,0x80),(0x7a,1),(0x7c,0xe0),(0x7e,0),(0x7f,15)]:w(m,0xf800,reg);w(m,0x4800,val)
 elif id in(21,22,23,25):w(m,0x8000,3)
 elif id in(24,26):
  w(m,0x8000,3);w(m,0x9000,0x3f);w(m,0x9001 if id==24 else 0x9002,0x80);w(m,0x9002 if id==24 else 0x9001,0x81)
  w(m,0xb000,0x20);w(m,0xb001 if id==24 else 0xb002,0x40);w(m,0xb002 if id==24 else 0xb001,0x81)
 elif id==68:w(m,0xf000,0x1b);w(m,0xc000,3);w(m,0xd000,7);w(m,0xe000,0x10)
 elif id==69:
  w(m,0x8000,9);w(m,0xa000,3)
  for reg,val in[(0,0x80),(1,1),(7,0x3e),(8,15)]:w(m,0xc000,reg);w(m,0xe000,val)
 elif id==85:
  w(m,0x8000,3)
  for reg,val in[(0x30,0x10),(0x10,0x80),(0x20,0x15)]:w(m,0x9010,reg);w(m,0x9030,val)
 assert read(m,0x8100)==(22 if id==68 else 6 if id in(10,24,26) else 3),id
rows=[]
for id in ([a.mapper] if a.mapper else IDS):
 for pal in (0,1):
  name=f'm{id}'+('p'if pal else'n');r=rom(id,pal);(a.output/(name+'.nes')).write_bytes(r)
  m=setup(r,pal,0x12000040);configure(m,id);first=[frame(m)for _ in range(3)]
  at=m.base+0x600000;n=m.call('_Z14fc_state_storePhj',at,122880);assert n,(id,'store')
  state=bytes(m.u.mem_read(at,n));(a.output/(name+'.state')).write_bytes(state)
  expected=[frame(m)for _ in range(3)]
  m.u.mem_write(at,state);assert m.call('_Z13fc_state_loadPKhj',at,n)==1
  assert [frame(m)for _ in range(3)]==expected,(id,pal,'live')
  fresh=setup(r,pal,0x150020c0);at=fresh.base+0x600000;fresh.u.mem_write(at,state)
  assert fresh.call('_Z13fc_state_loadPKhj',at,n)==1
  actual=[frame(fresh)for _ in range(3)];assert actual==expected,(id,pal,'fresh',actual,expected)
  if id in(19,24,26,69,85):assert first[-1]['nonzero']>0,(id,'silent')
  row=dict(case=name,mapper=id,pal=pal,first=first,replay=expected,state_bytes=n,fresh_relocated=True);rows.append(row)
  (a.output/'results.json').write_text(json.dumps(rows,indent=2)+'\n')
  print('PASS',name,'banking/audio/live/fresh relocated state',n,flush=True)

#!/usr/bin/env python3
"""Standalone beta rebuild. No deployment or hardware access.
Default rebuilds 68k/MUI around the verified ARM image; --arm recompiles it.
"""
import argparse,hashlib,importlib.util,json,os,re,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
COMMANDS=[]
def run(a):
 command=list(map(str,a));subprocess.run(command,cwd=ROOT,check=True);COMMANDS.append(command)
def main():
 p=argparse.ArgumentParser();p.add_argument("--extended-mappers",action="store_true",help="Isolated additional MMC/VRC/Namco/Sunsoft boards; requires --release-ax --output-dir");p.add_argument("--cartridge-test",action="store_true",help="Isolated NES 2.0, UNIF and mapper candidate; requires --release-ax --output-dir");p.add_argument("--battery-test",action="store_true",help="Isolated mapper battery candidate; requires --release-ax and --output-dir");p.add_argument('--output-dir',type=Path,help='Fresh isolated output directory inside this repository');p.add_argument('--trainer-test',action='store_true',help='Isolated iNES trainer candidate; requires --release-ax');p.add_argument('--audio-noise-muted',action='store_true',help='Isolated exact muted-noise advancement; requires --audio-noise-spans');p.add_argument('--audio-noise-spans',action='store_true',help='Isolated exact HQ noise spans; requires --release-ax');p.add_argument('--release-ax',action='store_true',help='Build the current beta with configured AHI output and matching launcher');p.add_argument('--ax-audio-test',action='store_true',help='Isolated per-app ZZ9000AX AHI backend; unit 0 fallback');p.add_argument('--host-service-test',choices=('profile','batch4'),help='Isolated 68k cost profiling or four-frame AHI batch test');p.add_argument('--presentation-test',choices=('serial','overlap'),help='Isolated every-frame presentation test; periodic readbacks and automatic capture disabled');p.add_argument('--ack-poll-us',type=int,choices=(0,250),default=0,help='Experimental bounded fullscreen ACK register polling');p.add_argument('--audio-early',action='store_true',help='Experimental batch-ready AHI handoff before presentation');p.add_argument('--jit-registers',action='store_true',help='Experimental register-only A9 translation; 32 MiB executable cache');p.add_argument('--arm',action='store_true');p.add_argument('--optimisation',action='store_true');p.add_argument('--reuse-arm-from',type=Path,help='Reuse recorded 0.8.7 ARM for host-only audio changes');p.add_argument("--audio-core-quality",type=int,choices=(0,1),help="Isolated matched ARM sound-synthesis experiment; requires --release-ax");p.add_argument("--audio-fir-neon",action="store_true",help="Isolated bit-exact HQ FIR SIMD; requires --audio-core-quality 1");p.add_argument("--audio-word-clear",action="store_true",help="Isolated aligned HQ wave-buffer clearing");p.add_argument("--audio-square-spans",action="store_true",help="Isolated event-bounded HQ square synthesis");p.add_argument("--audio-filter32",action="store_true",help="Isolated HQ anti-alias filter for the 32 kHz source");p.add_argument("--audio-interpreter",action="store_true",help="Isolated audio comparison using original CPU opcode bodies");p.add_argument("--audio-shared-uncached",action="store_true",help="Isolated uncached shared PCM transfer pages");p.add_argument("--audio-hq-states",action="store_true",help="Versioned HQ filter-history save states");a=p.parse_args()
 if a.extended_mappers and (not a.release_ax or not a.output_dir):p.error("--extended-mappers requires --release-ax --output-dir")
 if a.cartridge_test and (not a.release_ax or not a.output_dir):p.error("--cartridge-test requires --release-ax --output-dir")
 if a.battery_test and (not a.release_ax or not a.output_dir or a.audio_core_quality is not None or a.trainer_test or a.audio_noise_spans):p.error("--battery-test requires isolated current --release-ax defaults")
 if a.trainer_test and (not a.release_ax or a.audio_noise_spans or a.audio_core_quality is not None):p.error('--trainer-test requires the current --release-ax defaults')
 if a.audio_noise_muted and not a.audio_noise_spans:p.error('--audio-noise-muted requires --audio-noise-spans')
 if a.audio_noise_spans and (not a.release_ax or a.audio_core_quality is not None):p.error('--audio-noise-spans requires the current --release-ax defaults')
 if a.audio_hq_states and (a.audio_core_quality!=1 or a.audio_filter32):p.error("--audio-hq-states requires quality 1 with the original FIR")
 if a.audio_interpreter and a.audio_core_quality is None:p.error("--audio-interpreter requires --audio-core-quality")
 if a.audio_filter32 and a.audio_core_quality!=1:p.error("--audio-filter32 requires --audio-core-quality 1")
 if a.audio_shared_uncached and a.audio_core_quality is None:p.error("--audio-shared-uncached requires --audio-core-quality")
 if a.audio_square_spans and a.audio_core_quality!=1:p.error("--audio-square-spans requires --audio-core-quality 1")
 if a.audio_word_clear and a.audio_core_quality!=1:p.error("--audio-word-clear requires --audio-core-quality 1")
 if a.audio_fir_neon and a.audio_core_quality!=1:p.error("--audio-fir-neon requires --audio-core-quality 1")
 if a.audio_core_quality is not None and (not a.release_ax or a.reuse_arm_from):p.error("--audio-core-quality requires --release-ax and a rebuilt ARM core")
 if a.reuse_arm_from:p.error('Historical ARM reuse is not compatible with the HQ audio release')
 if a.release_ax:
  if a.ax_audio_test or a.presentation_test or a.host_service_test or a.audio_early or a.ack_poll_us:p.error('release build cannot include diagnostic options')
  a.arm=a.optimisation=a.jit_registers=True
 release_hq=a.release_ax and a.audio_core_quality is None and not a.reuse_arm_from
 if release_hq:
  a.audio_core_quality=1
  a.audio_fir_neon=a.audio_word_clear=a.audio_square_spans=True
  a.audio_shared_uncached=a.audio_hq_states=True
 m=json.loads((ROOT/'docs/current-build.json').read_text());snap=ROOT/m['snapshot_dir'];source=snap/'source';out=ROOT/'.context/current-build';stage=out/'player';lib=out/'library'
 if a.optimisation:
  if not a.arm:p.error('optimisation candidate requires --arm')
  out=ROOT/'.context/optimisation-build';stage=out/'player';lib=out/'library'
 if a.optimisation:m['version']='0.7.4-dev'
 if a.jit_registers:
  if not a.arm or not a.optimisation:p.error('JIT requires current ARM optimisation build')
  out=ROOT/'.context/jit-switch32-build';stage=out/'player';lib=out/'library';m['version']='0.8.2-dev'
 if a.audio_early:
  if not a.jit_registers:p.error('--audio-early requires the isolated register build')
  out=out.with_name(out.name+'-audio');stage=out/'player';lib=out/'library'
 if a.ack_poll_us:
  if not a.jit_registers:p.error('--ack-poll-us requires the isolated register build')
  out=out.with_name(out.name+'-ack250');stage=out/'player';lib=out/'library'
 if a.presentation_test:
  if not a.jit_registers or a.audio_early or a.ack_poll_us:p.error('--presentation-test requires the isolated register build with original audio and ACK polling')
  out=out.with_name(out.name+'-present-'+a.presentation_test);stage=out/'player';lib=out/'library'
 if a.ax_audio_test:
  if a.presentation_test!='serial' or a.host_service_test:p.error('--ax-audio-test requires --presentation-test serial without host service profiling/batch4')
  out=out.with_name(out.name+'-ax-audio');stage=out/'player';lib=out/'library'
 if a.host_service_test:
  if a.presentation_test!='serial':p.error('--host-service-test requires --presentation-test serial')
  out=out.with_name(out.name+'-service-'+a.host_service_test);stage=out/'player';lib=out/'library'
 if a.release_ax:
  m['version']=json.loads((ROOT/'development/ax-audio-20261029/release.json').read_text())['version']
  out=ROOT/'.context/ax-release-build';stage=out/'player';lib=out/'library'
 if a.audio_core_quality is not None:
  out=ROOT/f'.context/audio-core-q{a.audio_core_quality}-build';stage=out/'player';lib=out/'library'
  m['version']+=f' audio-q{a.audio_core_quality} test'
 if a.audio_fir_neon:
  out=out.with_name(out.name+"-neon");stage=out/"player";lib=out/"library";m["version"]+=" FIR SIMD"
 if a.audio_word_clear:
  out=out.with_name(out.name+"-clear");stage=out/"player";lib=out/"library";m["version"]+=" word clear"
 if a.audio_square_spans:
  out=out.with_name(out.name+"-spans");stage=out/"player";lib=out/"library";m["version"]+=" square spans"
 if a.audio_filter32:
  out=out.with_name(out.name+"-32k");stage=out/"player";lib=out/"library";m["version"]+=" 32k FIR"
 if a.audio_interpreter:
  out=out.with_name(out.name+"-interpreter");stage=out/"player";lib=out/"library";m["version"]+=" interpreter"
 if a.audio_shared_uncached:
  out=out.with_name(out.name+"-shared-pcm");stage=out/"player";lib=out/"library";m["version"]+=" shared PCM"
 if a.audio_hq_states:
  out=out.with_name(out.name+"-states");stage=out/"player";lib=out/"library";m["version"]+=" HQ states"
 if release_hq:
  m['version']=json.loads((ROOT/'development/ax-audio-20261029/release.json').read_text())['version']
  out=ROOT/'.context/ax-release-build';stage=out/'player';lib=out/'library'
 if a.audio_noise_spans:out=ROOT/'.context/noise-spans-build';stage=out/'player';lib=out/'library'
 if a.audio_noise_muted:out=ROOT/'.context/noise-muted-build';stage=out/'player';lib=out/'library'
 if a.trainer_test:out=ROOT/'.context/trainer-build';stage=out/'player';lib=out/'library';m['version']+=' trainer test'
 if a.extended_mappers:m["version"]+=" extended mappers candidate"
 if a.cartridge_test:m["version"]+=" cartridge candidate"
 if a.output_dir:
  out=a.output_dir.resolve() if a.output_dir.is_absolute() else (ROOT/a.output_dir).resolve()
  if not out.is_relative_to(ROOT) or out==ROOT or out.exists():p.error('--output-dir must be a new directory inside the repository')
  stage=out/'player';lib=out/'library'
 # A failed rebuild must not leave a previous success manifest behind.
 (out/'build.json').unlink(missing_ok=True)
 for stale in out.rglob('next-build.json'):stale.unlink()
 shutil.copytree(snap/'build-inputs/player',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'));library_snap=ROOT/m['library_snapshot_dir']
 shutil.copytree(library_snap/'build-inputs',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 for header in (library_snap/'source').glob('*.h'):shutil.copy2(header,lib/header.name)
 shutil.copytree(library_snap/'source/zip',lib/'zip',dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 shutil.copytree(ROOT/m['host_snapshot_dir'],stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 shutil.copytree(ROOT/m['player_overlay_dir'],stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
 if a.optimisation:
  overlay=ROOT/'development/optimisation-20261018'
  shutil.copytree(overlay/'player',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if (overlay/'source').exists():shutil.copytree(overlay/'source',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if (overlay/'host').exists():shutil.copytree(overlay/'host',stage,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  shutil.copytree(ROOT/'development/scalable-launcher-20261019/source',lib,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  mapper=ROOT/'development/mapper78-20261019'
  for target in [stage,lib]:shutil.copytree(mapper/'common',target,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  header=lib/'library_mui.h';header.write_text(header.read_text().replace('0.7.1 Beta','0.7.2-dev'))
 shutil.copy2(library_snap/'source/icon.c',lib/'icon.c')
 (lib/'icon.c').write_text((lib/'icon.c').read_text().replace('DOSBox icon',m['console']+' icon'))
 if m['console']=='ZZNES':
  p=lib/'library_mui.h';s=p.read_text();s=s.replace('"Header supported: NTSC, mapper %d\\nGameplay compatibility varies by title.",mapper','"Header supported: %s, mapper %d\\nGameplay compatibility varies by title.",fc_rom_pal(p,n,model.entry[selected].path)?"PAL":"NTSC",mapper').replace('NTSC mapper 0 or 90, without trainer or battery.','mapper 0/1/2/4/5/90; no trainer or battery.');p.write_text(s)
 if a.jit_registers:
  h=lib/'library_mui.h';h.write_text(re.sub(r'#define LIB_VERSION "[^"]+"','#define LIB_VERSION "'+m['version']+'"',h.read_text()))
 snes=m['console']=='ZZSNES';rel=lambda p:str(p.relative_to(ROOT));inside=lambda p:os.environ.get('ARM_CONTAINER_ROOT','/work')+'/'+rel(p)
 if a.release_ax:
  from prepare_audio_window import prepare
  prepare(stage,lib,snes)
  from prepare_native_columns import prepare_player
  prepare_player(stage)
 if a.arm:
  core=source/'core';objects=[]
  if a.jit_registers:
   core=out/'core';shutil.copytree(source/'core',core,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
   shutil.copytree(mapper/'core',core,dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
   shutil.copytree(mapper/'common',out/'common',dirs_exist_ok=True,ignore=shutil.ignore_patterns('next-build.json'))
  if release_hq or a.trainer_test:
   from prepare_trainers import prepare_core,prepare_gate,prepare_launcher
   prepare_core(core)
   for folder in (out/'common',stage,lib):prepare_gate(folder/'cartridge.h')
   prepare_launcher(lib)
  if release_hq or a.battery_test:
   from prepare_battery import prepare
   prepare(core,stage,lib,out/"common",source)
  if release_hq or a.cartridge_test:
   from prepare_cartridge_formats import prepare
   prepare(core,stage,lib,out/"common")
   from prepare_discrete_boards import SOURCES
   m['arm_sources'].extend(str((core/name).relative_to(ROOT)) for name in SOURCES)
  if release_hq or a.extended_mappers:
   from prepare_extended_mappers import prepare as extended,gate as extended_gate,SOURCES as extended_sources
   extended(core)
   for folder in (core,out/'common',stage,lib):
    if (folder/'cartridge.h').exists():extended_gate(folder/'cartridge.h')
   m['arm_sources'].extend(str((core/name).relative_to(ROOT)) for name in extended_sources)

  if a.audio_core_quality is not None:
   p=core/'compat_core.cpp';text=p.read_text();assert text.count('FSettings.soundq=0;')==1
   p.write_text(text.replace('FSettings.soundq=0;',f'FSettings.soundq={a.audio_core_quality};'))
   p=stage/"host.c";p.write_text(p.read_text().replace("32kHz quality0",f"32kHz quality{a.audio_core_quality}"))
  if a.audio_fir_neon:
   from prepare_audio_fir import prepare
   prepare(core,stage)
   m["arm_sources"].append(str((stage/"audio_fir_neon.S").relative_to(ROOT)))
  if a.audio_word_clear:
   from prepare_audio_fir import prepare_clear
   prepare_clear(core,stage)
   m["arm_sources"].append(str((stage/"audio_clear.S").relative_to(ROOT)))
  if a.audio_noise_spans:
   from prepare_noise_spans import prepare
   prepare(core)
  if a.audio_noise_muted:
   from prepare_noise_muted import prepare
   prepare(core)
  if a.audio_square_spans:
   from prepare_audio_fir import prepare_square
   prepare_square(core)
  if a.audio_filter32:
   from prepare_audio_fir import prepare_filter32
   prepare_filter32(core)
  if a.jit_registers:
   from prepare_console_jit import prepare
   jit_begin=prepare(core,stage,snes,dispatch=True)
   if a.audio_interpreter:
    p=core/"x6502.cpp";text=p.read_text();assert text.count('#include "ops_dispatch.inc"')==1
    p.write_text(text.replace('#include "ops_dispatch.inc"','#include "ops.inc"'))
  if a.audio_shared_uncached:
   from prepare_audio_publication import prepare
   prepare(core)
  if a.audio_hq_states:
   from prepare_audio_states import prepare
   prepare(core,stage,lib)
  if snes:
   prefix=json.loads(os.environ.get('ARM_BUILD_COMMAND','[]'))
   flags=m['arm_flags'];flags=[f for f in flags if not f.startswith('-I')];flags=[inside(source/'amiga/pocketsnes/libc_config.h')if f=='/work/amiga/pocketsnes/libc_config.h'else f for f in flags]
   includes=[stage,core,*[source/'amiga'/d for d in ['mesen_nes','mesen_bench','arm_debug','arm_debug/zz9000']],core/'src',core/'libretro',core/'libretro/libretro-common/include']
   flags+=['-DEM_SNES']+['-I'+(inside(d)if prefix else str(d))for d in includes]
   if not prefix:flags=[str(source/'amiga/pocketsnes/libc_config.h')if f==inside(source/'amiga/pocketsnes/libc_config.h')else f for f in flags]
  else:
   prefix=[];flags=['--target=arm-none-eabi','-mcpu=cortex-a9','-marm','-mfloat-abi=soft','-mno-unaligned-access','-ffreestanding','-fno-builtin','-fPIC','-fvisibility=hidden','-fno-stack-protector','-O3','-g','-fwrapv','-DFC_ARM','-DDINGUX','-DFC_STATES','-DNES_PLAYER','-DNES_DIRECT','-DZZ_BLOCK_SIZE=0x400000','-DZZ_CONTROL=0x80000','-DMB_MMU','-DMB_DCACHE','-DMB_ALLOCATION=0x400000u','-Wno-deprecated-register','-Wno-writable-strings','-Wno-non-c-typedef-for-linkage']
   flags+=['-I'+str(d)for d in [stage,core,*[source/'amiga'/d for d in ['fceux_bench','mesen_nes','mesen_bench','arm_debug','arm_debug/zz9000']]]]
  if a.jit_registers:
   flags=[f.replace('0x3000000','0x6000000') if snes else f.replace('0x400000','0x3000000') for f in flags]
   flags+=['-DCJ_BEGIN='+hex(jit_begin)]
  if a.reuse_arm_from:
   from reuse_release_arm import header
   (stage/'zz_payload.h').write_text(header(a.reuse_arm_from.read_bytes()))
  else:
   for i,relpath in enumerate(m['arm_sources']):
    src=ROOT/relpath
    if a.jit_registers and src.is_relative_to(source/'core'):src=core/src.relative_to(source/'core')
    elif a.optimisation and (mapper/'core'/src.name).is_file():src=mapper/'core'/src.name
    if src.parent==snap/'build-inputs/player':src=stage/src.name
    if (release_hq or a.battery_test) and src==source/'amiga/fceux_player/adapter.cpp':src=stage/'battery_adapter.cpp'
    obj=stage/f'{i}.o';objects.append(obj);cpp=src.suffix=='.cpp';cc=('arm-none-eabi-g++'if cpp else'arm-none-eabi-gcc')if snes else os.environ.get('CLANG','clang')
    args=flags+(['-std=c++14','-fno-exceptions','-fno-rtti']+([]if snes else['-nostdinc++'])if cpp else[])
    run(prefix+[cc,*args,'-c',inside(src)if prefix else src,'-o',inside(obj)if prefix else obj])
   elf=stage/('pocket.elf'if snes else'fceux.elf');path=inside if prefix else str
   if snes:
    gcc=prefix+['arm-none-eabi-gcc','-mcpu=cortex-a9','-marm','-mfloat-abi=soft','-print-libgcc-file-name'];libgcc=subprocess.check_output(gcc,cwd=ROOT,text=True).strip()
    run(prefix+['arm-none-eabi-ld','-shared','-Bsymbolic','--gc-sections','--exclude-libs=ALL','--no-undefined','-T',path(core/'payload.ld'),*map(path,objects),'--start-group',path(core/'libc.a'),libgcc,'--end-group','-o',path(elf)])
   else:run([os.environ.get('LD_LLD','ld.lld'),'-shared','-Bsymbolic','--no-undefined','-T',core/'payload.ld',*objects,'-o',elf])
   spec=importlib.util.spec_from_file_location('pack',core/'elf.py');pack=importlib.util.module_from_spec(spec);spec.loader.exec_module(pack);image,relocs,entry=pack.unpack(elf.read_bytes())
   previous=(stage/'zz_payload.h').read_text();mapping=re.search(r'static const unsigned char zz_mapping_probe\[\]=\{[^}]+\};',previous).group()
   (stage/'zz_payload.h').write_text(f'#define ZZ_ENTRY {entry}u\nstatic const unsigned char zz_image[]={{'+','.join(map(str,image))+'};\n'+mapping+'\nstatic const unsigned long zz_relocations[]={'+','.join(map(str,relocs))+'};\n')
 if a.ack_poll_us:
  from prepare_ack_poll import prepare
  prepare(stage)
 if a.presentation_test:
  from prepare_conversion_overlap import prepare_test
  prepare_test(stage,overlap=a.presentation_test=='overlap')
 if a.release_ax:
  from prepare_output_quality import prepare_audio
  prepare_audio(stage)
  from prepare_runtime_clock import prepare as prepare_clock
  prepare_clock(stage)
 # Historical isolated AX experiment; release output is selected per app above.
 if a.ax_audio_test:
  from prepare_ax_audio import prepare
  prepare(stage)
 if a.host_service_test:
  from prepare_host_service import prepare
  prepare(stage,a.host_service_test)
 runtime=json.loads(os.environ.get('BETA_CONTAINER_COMMAND','["podman","--connection","nuflix-converter-root","run","--rm","--platform","linux/amd64"]'))
 cc=runtime+['-v',str(ROOT)+':/work','-w','/work',m['image'],'m68k-amigaos-gcc','-std=c99','-noixemul','-m68020','-O2','-g','-Wall','-Wextra','-Werror','-Wno-unused-function','-Wno-misleading-indentation']
 block,control=('0x2000000','0x180000')if snes else('0x400000','0x80000')
 if a.jit_registers:block='0x6000000' if snes else '0x3000000'
 defs=['ZZ_HEADLESS_BENCH','ZZ_RELEASE','ZZ_NES','ZZ_BLOCK_SIZE='+block,'ZZ_CONTROL='+control,'ZZ_APP_NAME="'+m['console']+'"','ZZ_APP_VERSION="'+m['version']+'"','ZZ_MIN_STACK=65536','MB_ALLOCATION='+block+'u','MB_MMU','MB_DCACHE','ZZ_HEADLESS_MMU','ZZ_HEADLESS_ICACHE','NES_PLAYER','NES_DIRECT','NES_FULLSCREEN']
 if a.jit_registers:defs+=['CJ_BEGIN='+hex(jit_begin)]
 if a.audio_early:defs+=['EM_AUDIO_EARLY']
 run(cc+['-D'+d for d in defs]+['-I'+rel(stage)]+['-I'+rel(source/'amiga'/d)for d in ['mesen_nes','mesen_bench','arm_debug','arm_debug/zz9000']]+[rel(source/'amiga/arm_debug/zz9000/launcher.c'),rel(stage/'host.c'),rel(stage/'zip/puff.c'),'-lamiga','-o',rel(out/m['player'])])
 if a.release_ax:
  from prepare_install_layout import prepare as prepare_layout
  prepare_layout(lib)
 for src,dst in [('launcher.c',m['console']),('icon.c','MakeIcon')]:run(cc+[rel(lib/src)]+([rel(lib/'zip/puff.c')]if src=='launcher.c'else[])+['-lamiga','-o',rel(out/dst)])
 if a.optimisation:
  from build_scanlines import build
  build(out)
 from build_clock_helper import build as build_clock
 build_clock(ROOT,out,m['image'])
 from build_identity import record_build
 record_build(ROOT,out,m['console'],m['version'],[m['console'],m['player'],'MakeIcon','ZZClock','player/zz_payload.h'],COMMANDS)
 print('PASS: rebuilt',m['console'],'with preserved release ARM payload'if a.reuse_arm_from else'ARM recompiled'if a.arm else'with verified ARM payload','at',out)
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Rebuild the current development MUI launcher only. No ARM build or deployment."""
import argparse,json,os,re,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--output-dir',type=Path,help='Isolated output within this checkout .context')
 parser.add_argument('--probe',choices=['640x480','800x600','1024x768'])
 parser.add_argument('--capture-seconds',type=int,default=0,choices=range(61))
 args=parser.parse_args()
 m=json.loads((ROOT/'docs/current-build.json').read_text());out=ROOT/'.context/launcher-build';lib=out/'library';snapshot=ROOT/m['library_snapshot_dir']
 if args.output_dir:
  out=args.output_dir.resolve()
  if not out.is_relative_to(ROOT/'.context'):parser.error('Output must be within .context')
  lib=out/'library'
 if lib.exists():shutil.rmtree(lib)
 shutil.copytree(snapshot/'build-inputs',lib)
 for header in (snapshot/'source').glob('*.h'):shutil.copy2(header,lib/header.name)
 shutil.copytree(snapshot/'source/zip',lib/'zip',dirs_exist_ok=True)
 if m['console']=='ZZSNES':shutil.copytree(ROOT/'development/thin-scanlines-20261016/source',lib,dirs_exist_ok=True)
 shutil.copytree(ROOT/'development/optimisation-20261018/source',lib,dirs_exist_ok=True)
 shutil.copytree(ROOT/'development/scalable-launcher-20261019/source',lib,dirs_exist_ok=True)
 shutil.copytree(ROOT/'development/mapper78-20261019/common',lib,dirs_exist_ok=True)
 version=json.loads((ROOT/'development/ax-audio-20261029/release.json').read_text())['version']
 p=lib/'library_mui.h';p.write_text(re.sub(r'#define LIB_VERSION "[^"]+"', '#define LIB_VERSION "'+version+'"',p.read_text()))
 from prepare_audio_window import prepare_launcher as prepare_window
 prepare_window(lib)
 from prepare_nes_padding import prepare_padding
 prepare_padding(lib)
 from prepare_install_layout import prepare as prepare_layout
 prepare_layout(lib)
 runtime=json.loads(os.environ.get('BETA_CONTAINER_COMMAND','["podman","--connection","nuflix-converter-root","run","--rm","--platform","linux/amd64"]'))
 flags=[];target=out/m['console']
 if args.probe:
  width,height=args.probe.split('x');target=out/(m['console']+'-Layout'+width)
  shutil.copy2(ROOT/'tests/launcher_layout_probe.h',lib/'launcher_layout_probe.h')
  flags=['-DZZ_UI_LAYOUT_PROBE',f'-DZZ_UI_TEST_WIDTH={width}',f'-DZZ_UI_TEST_HEIGHT={height}',f'-DZZ_UI_CAPTURE_TICKS={args.capture_seconds*50}']
 subprocess.run(runtime+['-v',str(ROOT)+':/work','-w','/work',m['image'],'m68k-amigaos-gcc','-std=c99','-noixemul','-m68020','-O2','-g','-Wall','-Wextra','-Werror','-Wno-unused-function','-Wno-misleading-indentation',str((lib/'launcher.c').relative_to(ROOT)),str((lib/'zip/puff.c').relative_to(ROOT)),'-lamiga','-o',str(target.relative_to(ROOT))]+flags,check=True)
 from build_clock_helper import build as build_clock
 build_clock(ROOT,out,m['image'])
 print('PASS launcher',target)
if __name__=='__main__':main()

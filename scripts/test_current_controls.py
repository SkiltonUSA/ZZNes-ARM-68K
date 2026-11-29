#!/usr/bin/env python3
"""Check the built player's lowlevel input and launcher indicators.

USB/HID and physical CD32/Sega adapter behaviour still need device testing.
"""
import argparse
from pathlib import Path
import subprocess
import tempfile

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--build', type=Path, required=True)
build = p.parse_args().build.resolve()
source = (build / 'player/joystick.h').read_text().split('static void fc_joy_open')[0]
source = '\n'.join(line for line in source.splitlines() if not line.startswith('#include'))
prefix = '''#include <stdint.h>
#include <assert.h>
#include <stdio.h>
typedef uint32_t ULONG;typedef uint8_t UBYTE;
struct Library {int dummy;};
#define JP_TYPE_MASK (15u<<28)
#define JP_TYPE_JOYSTK (3u<<28)
#define JP_TYPE_GAMECTLR (1u<<28)
#define JPF_JOY_UP (1u<<3)
#define JPF_JOY_DOWN (1u<<2)
#define JPF_JOY_LEFT (1u<<1)
#define JPF_JOY_RIGHT (1u<<0)
#define JPF_BUTTON_RED (1u<<22)
#define JPF_BUTTON_BLUE (1u<<23)
#define JPF_BUTTON_GREEN (1u<<20)
#define JPF_BUTTON_PLAY (1u<<17)
static ULONG input;static UBYTE buttons;static unsigned fc_fire;
static ULONG ReadJoyPort(unsigned port){assert(port==1);return input;}
#define CONTROLLER_MODEL_ONLY
#include "library_controller.h"
'''
test = '''
int main(void){
 const ULONG flags[8]={JPF_BUTTON_RED,JPF_BUTTON_BLUE,JPF_BUTTON_GREEN,JPF_BUTTON_PLAY,JPF_JOY_UP,JPF_JOY_DOWN,JPF_JOY_LEFT,JPF_JOY_RIGHT};
 LowLevelBase=(struct Library*)1;
 for(unsigned type=0;type<16;type++)for(unsigned n=0;n<256;n++)for(fc_fire=0;fc_fire<2;fc_fire++){
  input=type<<28;for(unsigned bit=0;bit<8;bit++)if(n&(1u<<bit))input|=flags[bit];
  unsigned expected=type==1?n:type==3?(n&~12u):0;
  if(fc_fire)expected=(expected&~3u)|((expected&1)<<1)|((expected&2)>>1);
  buttons=0;assert(fc_read_buttons()==expected);assert(controller_bits(input,fc_fire)==expected);
  buttons=0xa5;assert(fc_read_buttons()==(expected|0xa5));
 }
 buttons=0;input=JP_TYPE_GAMECTLR;assert(!fc_read_buttons());
 LowLevelBase=0;input=~0u;buttons=0x80;assert(fc_read_buttons()==0x80);
 puts("PASS 8192 controller combinations: pad/joystick type gates, directions, Select/Start, fire swap, keyboard merge, release and missing library");
}
'''
with tempfile.TemporaryDirectory() as folder:
    d = Path(folder)
    (d / 'controls.c').write_text(prefix + source + test)
    subprocess.run(['clang', '-std=c99', '-O2', '-fsanitize=address,undefined',
                    '-fno-sanitize-recover=all', '-I'+str(build/'library'),
                    str(d/'controls.c'), '-o', str(d/'controls')], check=True)
    subprocess.run([str(d/'controls')], check=True)

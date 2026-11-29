"""Integrate bounded mapper 34/71 boards from the pinned FCEUX import.

Keep the upstream files intact. Differences below implement NES 2.0 board
selection and register decoding documented in docs/discrete-boards.md.
"""
from pathlib import Path
from prepare_trainers import once

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ('34.cpp', '71.cpp')


def prepare(core):
    core = Path(core)
    vendor = ROOT / 'development/fceux-full/vendor/src/boards'
    s = (vendor / '34.cpp').read_text()
    s = once(s, '#include "mapinc.h"', '#include "platform.h"\n#include "core.h"')
    s = once(s, 'static uint8 regs[3];', 'static uint8 regs[3];\nstatic bool nina;')
    s = once(s, '\tsetprg8r(0x10, 0x6000, 0);', '\tif (nina) setprg8r(0x10, 0x6000, 0);')
    s = once(s, '\tsetchr4(0x0000, regs[1]);\n\tsetchr4(0x1000, regs[2]);',
             '\tif (nina) { setchr4(0x0000, regs[1]); setchr4(0x1000, regs[2]); }\n\telse setchr8(0);')
    start = s.index('static DECLFW(M34Write)')
    end = s.index('static void M34Power', start)
    s = s[:start] + '''static DECLFW(M34Write) {
    if (nina) {
        CartBW(A, V); // Register writes also reach RAM at $7FFD-$7FFF.
        if (A >= 0x7ffd) regs[A - 0x7ffd] = V;
    } else {
        regs[0] = V & CartBR(A); // BNROM shares the ROM data bus.
    }
    Sync();
}

''' + s[end:]
    start = s.index('\tSetReadHandler(0x6000, 0x7ffc')
    end = s.index('\n}', start)
    s = s[:start] + '''    SetReadHandler(0x8000, 0xffff, CartBR);
    if (nina) {
        SetReadHandler(0x6000, 0x7fff, CartBR);
        SetWriteHandler(0x6000, 0x7ffc, CartBW);
        SetWriteHandler(0x7ffd, 0x7fff, M34Write);
    } else SetWriteHandler(0x8000, 0xffff, M34Write);''' + s[end:]
    s = once(s, '\tinfo->Power = M34Power;', '''    nina = info->ines2 && info->submapper ? info->submapper == 1 : CHRsize[0] > 8192;
    WRAM = NULL;
    info->Power = M34Power;''')
    s = once(s, '\tWRAMSIZE = 8192;', '\tif (nina) {\n\tWRAMSIZE = 8192;')
    s = once(s, '\tAddExState(WRAM, WRAMSIZE, 0, "WRAM");', '\tAddExState(WRAM, WRAMSIZE, 0, "WRAM");\n\t}')
    (core / '34.cpp').write_text(s)

    s = (vendor / '71.cpp').read_text()
    s = once(s, '#include "mapinc.h"', '#include "platform.h"\n#include "core.h"')
    s = once(s, 'static uint8 preg, mirr;', 'static uint8 preg, mirr, initial_mirror;\nstatic bool fixed_mirror, single_screen;')
    s = once(s, '\tif(mirr)\n\t\tsetmirror(mirr);', '\tsetmirror(mirr ? mirr : initial_mirror);')
    s = once(s, 'if ((A & 0xF000) == 0x9000)', 'if (!fixed_mirror && ((A & 0xF000) == 0x9000 || (single_screen && (A & 0xF000) == 0x8000)))')
    s = once(s, '\telse\n\t\tpreg = V;', '\telse if (A >= 0xc000)\n\t\tpreg = V;')
    s = once(s, '\tmirr = 0;', '\tpreg = 0;\n\tmirr = single_screen ? MI_0 : 0;')
    s = once(s, '\tinfo->Power = M71Power;', '''    initial_mirror = info->mirror;
    fixed_mirror = info->ines2 && info->submapper == 0;
    single_screen = info->ines2 && info->submapper == 1;
    info->Power = M71Power;''')
    (core / '71.cpp').write_text(s)

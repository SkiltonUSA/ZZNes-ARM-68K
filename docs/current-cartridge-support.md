# Current NES cartridge support

This describes the player introduced in **0.8.14 Beta** and retained in
**1.0.2 Beta**. Other FCEUX boards may require further integration. The executable identity is recorded in
[the installer manifest](installer-refresh-inputs.json).

| Item | Current behaviour |
| --- | --- |
| Header | Bounded iNES/NES 2.0; PAL/NTSC detection and exact legacy DiskDude/MJR signature handling |
| Mapper IDs | 0, 1, 2, 3, 4, 5, 7, 9, 10, 11, 19, 21–26, 34, 66, 68, 69, 71, 78, 85, 90; additional board-specific size/mirroring limits apply |
| PRG / CHR | Up to 512 KiB PRG and 256 KiB CHR; power-of-two sizing; CHR RAM only where the mapper gate permits |
| Trainer | 512-byte iNES trainer loaded at $7000–$71FF on supported mapper IDs; preserved through ZIP and padding recovery |
| Battery flag | Supported mapper 1/4/5/10/19/21/23/24/25/26/68/69/85 boards: one core-declared persistent RAM region, 1–32 KiB; other battery boards rejected |
| New-board RAM declarations | NES 2.0 mapper 10/19/21/23/24/25/26/68/69/85 currently require 8 KiB CPU RAM (volatile or battery); mapper 9/22 require none. Legacy iNES retains board defaults. Namco saves also include 128 bytes of internal sound RAM. |
| NES 2.0 | Explicit region/RAM and supported submappers, bounded exponent sizes; [limits](cartridge-formats.md) |
| UNIF | Selected NROM/UxROM/CNROM/AxROM/GxROM/BNROM/NINA board names, revisions 1–7; launcher normalizes validated chunks without changing the source |
| Other mappers | Not accepted by the current loader |
| Four-screen flag | Rejected except mapper 78, which uses it for the legacy board distinction |
| Save states | Supported for accepted cartridges, including mapper RAM; raw battery files remain separate |
| ZIP / padded ROMs | Supported within the existing cartridge contract; [trailing-padding handling](rom-padding.md) never adds mapper support |

The current build prepares its cartridge gate from
`development/cartridge-formats/cartridge.h` through
`scripts/build_current.py`. The older standalone probe under
`amiga/fceux_player` has a narrower gate and does not describe this release.

Holy Diver and Cybernoid have [recorded gameplay checks](cartridge-compatibility-20261019.md).
A supported header does not establish compatibility with every game or board
variant. Broader cartridge integration remains [planned work](fceux-integration.md).
[Battery files](battery-saves.md) are loaded before the first guest frame and saved
on clean exit. ROM Manager backs them up and includes them in confirmed deletion.

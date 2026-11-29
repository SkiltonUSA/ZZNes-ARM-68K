# ZZNES 0.8.13 validation

The final r3 launcher and ARM/68k player were rebuilt together in an isolated output
folder. [Build inputs and commands](build.json), [release identities](../../release-build.json).
Audio synthesis, regional timing and the existing save-state envelope are retained.

## Automated checks

| Area | Evidence |
| --- | --- |
| Cartridge parser and loader | [Native suite](native.txt): plain, stored/deflated ZIP, NES 2.0 and UNIF; original preservation, CRC errors, unsupported layouts and exact legacy MJR recognition |
| Mapper 34/71 | Independent native bank/register/RAM/bus-conflict/mirroring checks; save and fresh restore, including initial Camerica mirroring |
| ARM cartridge execution | 16 synthetic PAL/NTSC cases, two runtime addresses, matching cycles/video/PCM on live and fresh restore; [results](arm-cartridges.json) |
| CRC battery variants | [Persistence/recovery checks](battery.txt), MMC1 16 KiB working RAM/8 KiB persistent, MMC5 8/16/32 KiB working RAM; explicit NES 2.0 declarations override CRC choices |
| Controllers | [8,192 combinations](controls.txt): pad gates, directions, Start/Select, fire swap, keyboard merge, release and unavailable library |
| Register translator | [20,480 linked handler cases](dispatch.txt) and [512 self-modifying RAM-code changes at each runtime address](ram.txt) |
| Fullscreen/window output | [256 scrolling phases](scaling.txt), [ARM conversion](columns-arm.txt), [window scaling](window-arm.txt); byte orders, masks, Native columns and register/MMU restoration |
| Audio transport | [1,838 ordered blocks](worker.txt), short flush, wrap, allocation/open/device failure and cancellation; save-state drain preserves samples |
| Import | [Actual launcher loader](loader.txt); all 27 supplied library files accepted, four padding-normalized imports, originals unchanged |

## Physical runs

[The r2 batch](hardware-r2.json) completes 49 verified runs: 16 new-board cold/fresh-state
checks, all 27 supplied ROM files for 600 frames each, two 9,000-frame legacy
state runs and four additional audio-output choices. Padded Rockman files run
from launcher-normalized scratch copies; original ROM files are unchanged.
The new-board cycle/pixel results match the ARM reference. The suite covers
35,448 completed frames; individual audio availability/results are recorded.

[The final r3 batch](hardware-final.json) repeats mapper 34/71 in PAL/NTSC, including
explicit Fire Hawk and legacy mirroring, cold and fresh restore. It also runs
Lolo 3, both legacy saves and all additional output choices. All required runs
complete and every run restores registers/MMU/cache witnesses and frees its
owned memory. Audio counters are in the records; silence queued at startup or
shutdown is distinct from callback starvation. These tests do not replace listening.

Four originally scheduled r2 board runs have no log because their diagnostic
filenames exceeded the Shell output-name limit. They are excluded from the pass
count; all 20 cold/restore board cases are repeated with short names in r3.
The first log-collection command also used an unsupported LhA option; collection
was corrected without rerunning or relabelling the completed games. The 49 r2
runs report zero callback starvation, zero audio-device errors and complete
PCM submission/completion, including both 9,000-frame legacy runs.

## Installation

The signed final AmiPkg passes fresh, repeat and production upgrade installation
on the Amiga. Dependencies and catalogue signatures pass; installed binaries and
README match the package. Existing configuration hashes and a preservation test
file survive installation. Existing scanline tools are retained. The installed
player completes its bounded legacy-state run, and MUI opens/closes cleanly.
[Acceptance](installation.json) · [Fresh](fresh.txt) · [Repeat](repeat.txt) ·
[Upgrade](production.txt) · [Installed player](installed-player.txt) · [Package hashes](package.json).

The installation smoke test used five-second bridge polling and recorded six
callback starvations, with all PCM requests completed. A [900-frame repeat without
polling](installed-quiet.txt) reports zero starvation, zero device errors and
479,211 samples queued/submitted/completed. This is consistent with the earlier
[polled/quiet comparison](../audio-long/README.md); listening remains separate.

The clock remains at the pre-existing 800 MHz KEEP setting. Firmware, global
AHI preferences and startup files were not changed.
Automated input checks do not establish physical USB/CD32/Sega button acceptance.
Boot/run checks are not complete game playthroughs. No new FPS or sound-quality
improvement is claimed. Additional boards, unsupported submappers, four-screen
layouts and the full imported FCEUX registry remain outside this release.

## Test-harness limits

The historical `make test-current` ARM comparator uses the old 4 MiB ELF unpacker
and rejects this 48 MiB runtime image before executing it. Its native library
and scanner checks passed. The current `--build` column/window ARM tests load
the final build's unpacker and pass; their logs are linked above. This historical
target is not counted as a passing current-player test. The archive suite also
passes [40 malformed/valid cases under sanitizers](zip.txt).

## Final Fire Hawk decoding correction

The native register test reproduced an ignored $8000 write on explicit NES 2.0
mapper 71/submapper 1. The final r3 build decodes $8000–$9FFF for that board;
legacy iNES still waits for $9000–$9FFF, and explicit fixed-mirroring boards ignore
both. A guest fixture writes distinct PPU nametable bytes to the two one-screen
pages and verifies switching through $8000/$8FFF before displaying its pass colour.
[The only changed staged core source](scope.json) from r2 is `71.cpp`; CPU, audio
and display sources are unchanged. The longer r2 library batch remains labelled with its
actual player identity. Final r3 board, installer and installed-player checks
are recorded separately.

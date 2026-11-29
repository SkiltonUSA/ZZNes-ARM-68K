# ZZNES 0.8.14 validation

Final isolated build: `release-0.8.14-r2`. [Build inputs and hashes](build.json),
[release identity](../../release-build.json), [compatibility limits](../../extended-mappers.md).
The earlier r1 candidate is not the release binary. R2 corrects Sunsoft 4's
standard four-bit PRG selection and RAM write enable.

## Native and ARM instruction-model checks

- 88 sanitizer cases: all twelve IDs, PAL/NTSC, quality 0/1 and supported battery
  variants. PRG/CHR registers, latch triggers, IRQs, RAM and live restore checked.
  Repeated restoration does not grow the state registration table.
- 24 exact final ARM-image cases: bank selections and three-frame replay after
  live restore and a fresh core at a different allocation address. Pixels,
  cycles, audio hashes and sample counts match. Expansion audio is nonzero.
- OPLL generated tables and sixteen instrument PCM sequences match the pinned
  upstream implementation. All 490,561 phase-table quotients match exact division.
- Existing cartridge/trainer/battery, actual launcher loader, standalone native
  and ARM presentation suites pass. The standalone suites are regression checks
  of the older probe path, not tests of new mapper coverage.

Reproduce in isolated output:

```sh
python3 scripts/build_current.py --release-ax --output-dir .context/mapper-release
python3 scripts/test_extended_mappers.py
python3 scripts/test_extended_mappers_arm.py --build .context/mapper-release --output .context/mapper-arm
python3 scripts/test_opll_tables.py --core .context/mapper-release/core
python3 tests/test_cartridge_loader.py .context/mapper-release
```

The native sanitizer configuration retains the established array-bounds and
pointer-overflow exclusions for the pinned core's biased pointer mappings.
No commercial games or user saves are included in the test fixtures or packages.

## Physical validation

The first candidate (`release-0.8.14-r1`) passed 36 physical runs at the existing
800 MHz KEEP setting: 24 PAL/NTSC fresh-process state restores, ten 900-frame
expansion-audio runs and two 900-frame legacy game resumes. All completed, with
PCM queued=submitted=completed, zero reported starvation and clean register/cache
restoration and memory release. [Results](physical-r1.json). Hardware replay
compares cycles and core pixel hashes; PCM hash equivalence is established by
the instruction-model checks, not a hardware capture in this round.

R1 predates the Sunsoft 4 upper-bank/RAM-enable correction. Its synthetic bank-3
test did not expose that defect; the final native/ARM tests select bank 11 and
check disabled RAM writes. R1 is retained as intermediate evidence only.

The initial hardware harness timeout was too short for repeated startup and
shutdown. The batch kept progressing and completed; a later collection verified
all 36 logs. No failed emulator run is hidden by that harness adjustment.

Final R2 passed nine further physical runs: PAL/NTSC Sunsoft 4 bank-11 state
restores, five 900-frame expansion-audio checks and two 900-frame legacy saves.
Each completed with zero reported audio starvation, complete PCM delivery and
clean teardown. [Final results](physical-final.json). Core1 ended idle, fault 0;
the existing 800 MHz KEEP setting was retained. Firmware and global audio settings
were not changed. Startup/drain silence-buffer counters are recorded separately
from starvation and are not presented as zero.

The signed AmiPkg passed signature/tamper checks, every member hash and
README/licence/About parity. On the Amiga, fresh/repeat/production installation
passed dependency checks and exact executable/README hashes, preserving existing
configuration and personal files. MUI opened and closed through ARexx Quit.

The installed 900-frame smoke delivered all 479,211 samples and closed cleanly,
but recorded **two callback starvations**. A subsequent quiet 3,000-frame repeat
delivered all **1,597,369 samples**, with **0 starvations** and clean shutdown.
These runs are recorded separately; the shorter result is not discarded and
no unmeasured cause is assigned to it.
[Installer audit](installer-audit.txt), [installation](installation.json),
[initial installed run](installed-player.txt), [quiet repeat](installed-quiet3000.txt).
Tests are bounded automated checks, not listening or full-game playthroughs.

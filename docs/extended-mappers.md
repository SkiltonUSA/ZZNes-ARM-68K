# Additional mapper families — 0.8.14 Beta

The ARM player and launcher now integrate twelve additional mapper IDs, bringing
the accepted set to 25. Source comes from the pinned FCEUX import; the original
files and copyright notices are preserved. `scripts/prepare_extended_mappers.py`
applies the platform adaptation in isolated build output. VRC7 FM uses
Mitsutaka Okazaki’s emu2413 implementation from that import.

| IDs | Family | Integrated features |
| --- | --- | --- |
| 9, 10 | MMC2 / MMC4 | PRG banking, PPU-triggered CHR latches, mirroring; MMC4 RAM/battery |
| 19 | Namco 163/106 | PRG/CHR and CIRAM/nametable mapping, IRQ, wavetable synthesis, RAM/battery |
| 21, 22, 23, 25 | VRC2 / VRC4 | Address wiring, CHR banking, mirroring; VRC4 cycle/scanline IRQ and RAM |
| 24, 26 | VRC6 | Two address wirings, bank switching, IRQ, two pulses and sawtooth, RAM/battery |
| 68 | Sunsoft 4 | PRG/CHR banks, CHR-backed nametables, four-bit PRG bank selection, RAM write enable/battery |
| 69 | FME-7 / Sunsoft 5B | Command/data banks, RAM/ROM selection, wrapping IRQ counter, three square voices |
| 85 | VRC7 | Bank switching, IRQ, six-channel FM synthesis and RAM/battery |

## Audio and persistence

Output remains selectable independently of the 32 kHz synthesis source. Existing
Paula/AHI choices and legacy saves remain intact. New mapper state includes
oscillator phases, IRQ prescalers and register latches. VRC6/FME-7 rate callbacks
no longer append duplicate registrations every time a state is restored.

VRC7's original raw OPLL structure contained waveform pointers. The adaptation
serializes only value fields and rebinds waveforms on restore. Nonlinear lookup
tables are generated from the pinned upstream source; large tables are initialized
using exact integer arithmetic. This avoids a floating-point runtime dependency
on the A9. Table and 16-instrument PCM equivalence are tested against upstream.
This is not a measured gameplay-speed improvement.

Namco battery data is one 8,320-byte region: 8 KiB cartridge RAM followed by 128
bytes of internal sound RAM. Its derived sound caches are refreshed after battery
import. Existing `.sav` recovery/atomic replacement logic handles the region.

## Boundaries

Support means these mapper families are linked and accepted within the cartridge
contract; it does not establish every game or board variant. New IDs currently
accept NES 2.0 submapper 0 and legacy iNES wiring. Nonzero submappers remain
rejected rather than guessed. Existing ROM-size, power-of-two and four-screen
restrictions still apply. Additional UNIF board names are not enabled by this
change; existing UNIF imports remain supported.

The pinned audio models retain limitations: Namco uses the upstream approximate
mixing model; Sunsoft 5B currently supplies three square voices, not its noise or
envelope generator. Advanced VRC6 PPU bank/nametable modes, VRC2 serial-latch
variants and Sunsoft DCS add-on cartridges require separate compatibility work.
The complete imported FCEUX mapper registry is still not enabled.

[Validation](validation/release-0814/README.md) · [Cartridge contract](current-cartridge-support.md).

## References

- [Pinned FCEUX source](https://github.com/Rezzy-dev/fceux/tree/4d01530b6689b06a6d7cf0679b63625e3270ae9a/src/boards)
- [VRC IRQ](https://www.nesdev.org/wiki/VRC_IRQ)
- [Sunsoft FME-7](https://www.nesdev.org/wiki/Sunsoft_FME-7)
- [Sunsoft 4 bank/RAM specification](https://www.nesdev.org/wiki/Sunsoft_4)
- [MMC2](https://www.nesdev.org/wiki/MMC2), [MMC4](https://www.nesdev.org/wiki/MMC4)

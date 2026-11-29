# Additional cartridge boards in 0.8.13

The loader and player now enable mapper IDs 34 and 71. This brings the integrated
set to 13 IDs; it does not enable the complete imported FCEUX mapper registry.

| Board | Accepted layout | Behaviour |
| --- | --- | --- |
| BNROM, mapper 34 | 32–256 KiB PRG; 8 KiB CHR RAM or fixed 8 KiB CHR ROM; no CPU RAM | 32 KiB PRG switching with AND bus conflicts; fixed header mirroring |
| NINA-001/002, mapper 34 | 32–64 KiB PRG; 8–64 KiB CHR ROM; 8 KiB volatile CPU RAM | PRG register at $7FFD and independent 4 KiB CHR banks at $7FFE/$7FFF; writes also update RAM |
| Camerica, mapper 71 | 32–256 KiB PRG; 8 KiB CHR RAM; no CPU RAM | Switchable lower 16 KiB PRG bank and fixed final bank; no bus conflicts |

Sizes remain powers of two. Mapper 34 NES 2.0 submapper 1 selects NINA and 2
selects BNROM. Without an explicit variant, more than 8 KiB CHR ROM selects NINA.
The loader requires the corresponding NES 2.0 RAM declaration; BNROM variants
with extra CPU RAM and battery-backed variants are not enabled.

Mapper 71 NES 2.0 submapper 0 preserves fixed mirroring and submapper 1 selects
Fire Hawk's one-screen control across $8000–$9FFF. Legacy iNES preserves fixed mirroring until a
write to $9000–$9FFF selects one screen. PRG writes decode at $C000–$FFFF;
$8000/$A000 writes do not change its bank.

UNIF board names `BNROM`, `NINA-001` and `NINA-002`, including the existing
recognized prefixes, normalize into NES 2.0. The BNROM UNIF path accepts CHR RAM;
NINA requires CHR ROM. ZIP and per-chip checksums are checked before import.
Source files are preserved. Unsupported variants are refused.

## Code and states

`scripts/prepare_discrete_boards.py` prepares the two boards from the pinned
FCEUX source into an isolated build. Upstream files stay unchanged. The adapter
separates BNROM from NINA instead of combining their register maps, implements
NINA register/RAM overlap, and respects mapper 71's explicit mirroring variant.
Existing mappers and the save-state envelope are unchanged. The new boards
register PRG/CHR selection, mirroring and their RAM for restoration.

Representative CRC-selected MMC1/MMC5 variants also have regression fixtures:
MMC1 16 KiB working RAM with an 8 KiB battery region; MMC5 8/16/32 KiB working
RAM with its core-declared battery region. These are original synthetic images
with deliberately selected CRCs, not commercial game validation. Explicit NES
2.0 sizes override CRC-derived layouts.

[Tests and remaining limits](validation/release-0813/README.md).

## References and credit

[FCEUX source lineage](https://github.com/Rezzy-dev/fceux/tree/4d01530b6689b06a6d7cf0679b63625e3270ae9a),
[NESdev mapper 34](https://www.nesdev.org/wiki/INES_Mapper_034),
[mapper 71](https://www.nesdev.org/wiki/INES_Mapper_071), and
[submapper definitions](https://www.nesdev.org/wiki/Submapper).
The imported mapper implementations retain their FCEUX authorship and GPL notices.

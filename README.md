# ZZNES — 1.0.0 Beta

<!-- current-release -->

<img src="docs/screenshots/logo.png" width="160" alt="ZZNES logo">

Play NES games on an **Amiga with a ZZ9000**, using a native MUI launcher and
an ARM port of FCEUX / FCE Ultra through Xanxi’s XACP platform.

**[Download ZZNES 1.0.0 Beta](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/tag/v1.0.0-beta)** ·
[User guide](docs/current-guide.md) · [Changelog](CHANGELOG.md)

![ZZNES launcher](docs/screenshots/interface.png)

## Installation

1. Download **[ZZNES-1.0.0-beta-amipkg.lha](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/download/v1.0.0-beta/ZZNES-1.0.0-beta-amipkg.lha)** to your Amiga.
2. Extract it, open the extracted drawer and double-click **Install**. Choose where to install ZZNES.
3. Open ZZNES and add your ROM files, or import a folder through ROM Manager.

The installer checks dependencies and preserves existing settings, ROMs and
saves. It includes the player, scanline tools and licences. **ROMs, firmware and
Amiga system libraries are not included.** No Internet connection or existing
AmiPkg installation is needed on the Amiga.

[Detailed installation, upgrades and troubleshooting](docs/package-manager.md)

## Requirements

- **Zorro III Amiga with ZZ9000**, configured ZZ9000 Fast RAM and compatible XACP firmware.
- **48 MiB of allocatable ZZ9000 RAM**, plus memory for the display and AmigaOS.
- **AmigaOS 3.x**, **MUI 3.8+**, **Picasso96 API v2+** and **AHI v4+** with an installed output driver and configured unit 0.
- A writable application drawer; **C:lha** and **C:IconX** for installation.

**A TF4060 or 68060 is not required.** The host uses the 68020 instruction set;
a faster 68k helps with file access, window updates and audio servicing. Only
one XACP Core1 application may run at a time.

## Features

| Area | Available features |
| --- | --- |
| Game library | Search, previews, Add, Rename and confirmed Delete; single-folder imports from local, SD or USB drives |
| ROM Manager | Bulk import, duplicate-entry cleanup and save backups; no fixed library-entry cap |
| Display | Fullscreen and resizable 1×/2×/3× Workbench windows, aspect correction, borders, overscan masks and optional FPS overlay |
| Scanlines | Fullscreen FPGA Classic / Soft / Gradient; Soft software filtering in a window |
| Sound | Auto, configured AHI, Paula 14-bit or explicit ZZ9000AX output |
| Saves | Five save-state slots per game, legacy-state support and battery saves for supported cartridges |
| Controls | Controller configuration and joystick tester |
| Settings | PAL/NTSC detection, temperature display and optional ZZOverclock controls |

Fresh settings use **fullscreen with Classic scanlines** and **Paula 14-bit at
22.05 kHz**. Existing preferences are preserved. Higher-rate output choices
remain available in Sound.

**Alt+Return** switches window/fullscreen, **F7** changes scanlines and **F9**
captures a screenshot. Fullscreen scanlines require compatible FPGA firmware;
the separate ZZScanlines utility does not need to run. Hardware scanlines are
applied after framebuffer capture, so they do not appear in F9 screenshots.
[Scanline setup](docs/scanline-install.txt)

ZZOverclock offers **666.7 MHz** and experimental **800 MHz** when the optional
clock service is available. It does not change the clock automatically; standard
XACP users can run ZZNES without that service. [Clock settings](docs/clock-settings.md)

## Compatibility

ZZNES loads **iNES**, supported **NES 2.0** and selected **UNIF** cartridges,
including single-ROM ZIP archives. Importing padded ROMs preserves the originals.
The current loader supports **25 mapper IDs**, with board-specific size, RAM and
submapper limits. It does not enable every mapper in upstream FCEUX.

See the **[current cartridge support table](docs/current-cartridge-support.md)**
for supported mappers, ROM sizes and battery-save coverage. A supported mapper
is not a guarantee that every game or board variant works.

[ROM formats and limits](docs/cartridge-formats.md) ·
[Battery saves](docs/battery-saves.md) · [Known limits and remaining work](docs/nes-roadmap.md)

## Screenshots

Captured on an A4000TX with ZZ9000 during compatibility testing.

| Holy Diver | Cybernoid |
| --- | --- |
| ![Holy Diver gameplay](docs/screenshots/games/holy-diver.png) | ![Cybernoid gameplay](docs/screenshots/games/cybernoid.png) |
| **Rockman** | **Jackal** |
| ![Rockman gameplay](docs/screenshots/games/rockman.png) | ![Jackal gameplay](docs/screenshots/games/jackal.png) |

[More interface and gameplay images](docs/current-interface.md)

## Documentation

- [User guide](docs/current-guide.md) and [installer guide](docs/package-manager.md)
- [Release notes and retained build identities](docs/release-notes.md)
- [Audio fixes, optimisation results and experiments](docs/development-overview.md)
- [Release process](docs/release-process.md)

## Acknowledgements and licence

Thanks to **Xanxi** for [XACP](https://github.com/Xanxi-Amiga/XACP-ZZ9000) and
[ZZScanlines](https://github.com/Xanxi-Amiga/zz9000-scanlines), the **FCEUX / FCE Ultra**
contributors, **Mitsutaka Okazaki** for emu2413, and **Mark Adler** for zlib’s puff.
The launcher uses **MUI**; installation uses **[amipkg](https://github.com/thomas-luebker/amipkg)**
with documented local fixes. Development uses Codex assistance and Amiga-Bridge MCP.

FCEUX is **GPL-2.0-or-later**. See [third-party notices](THIRD_PARTY.md) for
component licences, source references and acknowledgements.

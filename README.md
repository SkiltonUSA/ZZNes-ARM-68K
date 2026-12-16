# ZZNES — 1.0.2 Beta

<!-- current-release -->

<img src="docs/screenshots/logo.png" width="160" alt="ZZNES logo">

Play NES games on an Amiga with a ZZ9000. The native Workbench launcher
manages your library and the Cortex-A9 runs FCEUX / FCE Ultra through
[Xanxi’s XACP platform](https://github.com/Xanxi-Amiga/XACP-ZZ9000).

**1.0.2 Beta** brings ZZUAE’s sidebar and activity log to the library.
Searches reuse the title order while you type. In a 20,000-entry host test,
60 searches used 36% less CPU time. Previews draw adjacent pixels of
the same colour together.
The 0.8.14 player build and existing save formats are unchanged.

[Changes](CHANGELOG.md) · [Release notes](docs/release-notes.md) · [Launcher checks](docs/sidebar-validation.md)

![ZZNES Games page on Workbench](docs/screenshots/sidebar-102.png)

## Installation

1. [Download the 1.0.2 Beta AmiPkg](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/download/v1.0.2-beta/ZZNES-1.0.2-beta-amipkg.lha) and extract `ZZNES-1.0.2-beta-amipkg.lha`. [Release notes and checksums](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/tag/v1.0.2-beta)
2. Open the extracted drawer and double-click **Install**. Choose a writable destination. Keep the [Support folders](docs/installation-layout.md) together.
3. Open **ZZNES**. Choose **Add** for a game or **ROM Manager → Import ROMs** for a folder. Select a game and click **Launch**.

The offline installer checks dependencies, preserves settings and saves,
and adds missing scanline tools. Supply your own ROMs, firmware and system
libraries. See the [installer guide](docs/package-manager.md) for upgrades.

## Using the library

- **Games** shows the library, preview and current settings. Type to search, or focus the list and press a letter to jump to a title.
- **ROM Manager** imports folders, removes duplicate entries and backs up saves. **Delete** on Games asks for confirmation before removing the ROM or entire ZIP, its saves and its snapshot.
- **Display**, **Sound** and **Controllers** configure playback. Use **Save settings** under the sidebar to keep changes.
- **Save states** shows slots for the selected game. **Settings** contains optional board clock controls. The **i** icon opens About.
- **Launch** and the last 200 activity messages stay accessible across pages. During play, use **F5** to save, **F8** to restore, **F7** for scanlines, **F9** for a screenshot and **Alt+Return** for window or fullscreen.

## Requirements

- Zorro III Amiga, ZZ9000 with compatible XACP firmware and 48 MiB of allocatable board memory, plus display and AmigaOS allocations.
- AmigaOS 3.x, 68020 instruction support, MUI 3.8+, Picasso96 API v2+ and AHI v4+ with a configured unit 0.
- A writable drawer, `C:lha` and `C:IconX`. Run one Core1 application at a time. A TF4060 is optional.

## Features

| Area | Available features |
| --- | --- |
| Game library | Search, previews, Add, Rename and confirmed Delete. Single-folder imports from local, SD or USB drives |
| ROM Manager | Bulk import, duplicate-entry cleanup and save backups. No fixed library-entry cap |
| Display | Fullscreen and resizable 1×/2×/3× Workbench windows, aspect correction, borders, overscan masks and optional FPS overlay |
| Scanlines | Fullscreen FPGA Classic / Soft / Gradient. Soft software filtering in a window |
| Sound | Auto, configured AHI, Paula 14-bit or explicit ZZ9000AX output |
| Saves | Five save-state slots per game, legacy-state support and battery saves for supported cartridges |
| Controls | Controller configuration and joystick tester |
| Settings | Optional ZZOverclock controls and a live temperature display |

Fresh settings use **fullscreen with Classic scanlines** and **Paula 14-bit at
22.05 kHz**. Existing preferences are preserved. Higher-rate output choices
remain available in Sound.

**Alt+Return** switches window/fullscreen, **F7** changes scanlines and **F9**
captures a screenshot. Fullscreen scanlines require compatible FPGA firmware.
The separate ZZScanlines utility does not need to run. Hardware scanlines are
applied after framebuffer capture, so they do not appear in F9 screenshots.
[Scanline setup](docs/scanline-install.txt)

ZZOverclock offers **666.7 MHz** and experimental **800 MHz** when the optional
clock service is available. It does not change the clock automatically. Standard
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
The launcher uses **MUI**. The installer uses **[amipkg](https://github.com/thomas-luebker/amipkg)**
with documented local fixes. Development uses Codex assistance and Amiga-Bridge MCP.

FCEUX is **GPL-2.0-or-later**. See [third-party notices](THIRD_PARTY.md) for
component licences, source references and acknowledgements.

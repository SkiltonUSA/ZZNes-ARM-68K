# ZZNES — 1.0.1 Beta

<!-- current-release -->

The main drawer contains the launcher, README, licence and media folders. Settings, players, logs and supporting files are grouped under `Support`. [Folder layout and upgrades](docs/installation-layout.md).

**1.0.1 Beta:** organised installation folders, a fitted Workbench drawer and readable launch panels. Validated player binaries are retained unchanged with their original build IDs; [package identities](docs/installer-refresh-inputs.json) record their hashes. Known compatibility and experimental-feature limits still apply. Media folders have distinct, labelled icons.


[Remaining work and validation limits](docs/nes-roadmap.md). Historical results retain their tested build labels.

## Current release — 1.0.1 Beta

[Download the AmiPkg installer](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/tag/v1.0.1-beta) · [Changes and installation](docs/release-notes.md)

- Bounded NES 2.0 and UNIF import, including ZIPs; originals are preserved. [Cartridge formats](docs/cartridge-formats.md).
- Add MMC2/MMC4, Namco 163, Konami VRC2/4/6/7 and Sunsoft 4/FME-7 mapper families. [Scope and remaining board limits](docs/extended-mappers.md).
- Preserve bank, interrupt and expansion-audio state across save/load and player restarts.
- Battery saves for supported cartridges, with backup recovery. [Save-file guide](docs/battery-saves.md).
- iNES trainers and legacy save-state compatibility retained.
- **Settings → ZZOverclock:** 666.7 MHz or experimental 800 MHz, with Apply and Refresh.
- The clock service is optional; standard XACP installations can still run the emulator.
- Destination selection and dependency checks; existing settings and saves are preserved.
- Archives include the main README as `readme.txt`, plus `about.txt` and `licence.txt`.
- Launcher and release use the same version number. No automatic clock change or firmware installation.

[Release validation and limits](docs/validation/release-0814/README.md).

<img src="docs/screenshots/logo.png" width="160" alt="ZZNES logo">

A native **MUI** game library for **AmigaOS and ZZ9000**, using **FCEUX / FCE Ultra**
and **[Xanxi’s XACP platform](https://github.com/Xanxi-Amiga/XACP-ZZ9000)**.
The Cortex-A9 runs emulation and fullscreen rendering; the 68k handles AmigaOS,
files, controls, display coordination and batched AHI audio.

This beta needs **48 MiB of allocatable ZZ9000 RAM**, plus display and AmigaOS memory.

**[Download 1.0.1 Beta — AmiPkg installer](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/tag/v1.0.1-beta)** ·
[Installation](docs/package-manager.md) · [User guide](docs/current-guide.md) ·
[Changes](CHANGELOG.md) · [Interface gallery](docs/current-interface.md)

**Retained audio improvements:** corrected audio transfer, faster high-quality synthesis and compatible save states. [Sound fix and measurements](docs/audio-synthesis.md).

Published app version: **1.0.1 Beta**.

**0.8.8 Beta** fixes stale PCM samples that caused instrument distortion. New games use high-quality audio; existing saves retain their original synthesis mode. [Save compatibility](docs/audio-states.md).

![ZZNES interface](docs/screenshots/interface.png)

## Features

- Resizable MUI launcher with ZZ8-Bit-style top tabs: Games, ROM Manager, Display, Sound, Controllers and Save states, with an **[i] About** icon; compact layout for 640×480 screens.
- Workbench icon, startup and loading panels with keyboard controls.
- Compact controls, game preview and Current settings panel, plus expandable Details history; [launcher update](docs/compact-interface.md).
- Raw ROMs and single-ROM ZIP archives (stored/deflate), without an external unpacker.
- Search above the game list, captured artwork, Add, Rename and confirmed Delete.
- Scan a selected folder, SD card or USB drive once to import ROMs.
- No fixed library-entry cap; tested with 20,000 entries.
- ROM Manager: bulk import, duplicate-entry cleanup with progress/cancel, and verified backups to disk or USB. Duplicate cleanup keeps ROM files and saves.
- Fullscreen or 1×/2×/3× Workbench windows, with **Alt+Return** switching during play.
- **F7** scanline control: Xanxi FPGA effects in fullscreen; Soft software filtering in a window.
- Optional FPS overlay, aspect correction, border artwork, overscan masks and **F9** screenshots.
- Selectable audio: Auto, configured AHI, Paula 14-bit at 22.05/28 kHz, or explicit ZZ9000AX; system preferences stay unchanged.
- Five save-state slots per game, with save, load, resume and delete; HQ filter history and legacy-save support.
- Cartridge battery RAM saved beside the ROM on clean exit; supported boards, up to 32 KiB.
- Joystick testing and live ZZ9000 temperature beside the version.
- Automatic PAL/NTSC timing; mapper 3/Cybernoid and mapper 78/Holy Diver compatibility fixes.

## Sound correction

The ARM-to-68k PCM buffer could return samples from the previous frame. Mapping
that shared window as noncacheable fixed the observed corruption; private core
buffers remain cached. A physical 638,940-sample capture matched the ARM
reference exactly, followed by clean listening checks in Super Mario World and
Castlevania III. Nestopia was used as an independent reference, not as a replacement core.

NEON FIR filtering, word clearing and event-bounded square synthesis reduced
measured HQ **core time by 26.01%** against the scalar HQ build. This is processing
headroom, not a playback-FPS increase. [Method, results and limits](docs/audio-synthesis.md).

## Specifications

| Component | Specification |
| --- | --- |
| Core | FCEUX / FCE Ultra |
| Emulation processor | ZZ9000 Cortex-A9 / ARMv7-A, application-owned Core1 via XACP |
| Host processor | 68020 instruction set; AmigaOS, files, input, display coordination and AHI |
| Owned ZZ9000 RAM | 48 MiB, including 32 MiB executable reserve; plus display/OS allocations |
| ROM formats | iNES / bounded NES 2.0 .nes; selected UNIF .unf/.unif; single-ROM .zip |
| Audio | 32 kHz mono; HQ synthesis for new games, legacy synthesis for old saves; selectable AHI/Paula/ZZ9000AX output |
| Display | Picasso96 fullscreen or Workbench window; optional scaling, borders and FPS |
| Scanlines | Fullscreen FPGA Classic / Soft / Gradient; windowed ARM Soft |
| Enabled mappers | 0, 1, 2, 3, 4, 5, 7, 9, 10, 11, 19, 21–26, 34, 66, 68, 69, 71, 78, 85, 90 within the [cartridge limits](docs/cartridge-formats.md) |

## Requirements

- Zorro III Amiga with **ZZ9000**, configured ZZ9000 Fast RAM and compatible **XACP firmware**. Tested on **XX19c / XACP 1.7**.
- **AmigaOS 3.x**, **MUI 3.8 or compatible**, **Picasso96 API v2+**, **AHI v4+** with an installed output driver and configured unit 0.
- A writable application drawer and your own ROMs; only one Core1 application may run at a time.
- The offline installer also needs **C:lha** and **C:IconX** for Workbench launch.

**A TF4060 or 68060 accelerator is not required.** A faster 68k benefits files,
window updates and audio servicing. The tested system is an A4000TX with
TF4060/68060 and AmigaOS 3.2.3; 68030 performance has not been measured.

## Installation

Choose **`ZZNES-0.8.14-dev-amipkg.lha`** for the offline installer. It contains
the matched launcher and player, licences and scanline tools; ROMs and Amiga
system libraries are not included.

Extract the installer, open its drawer and double-click **Install**. It checks
MUI, Picasso96, AHI and ZZ9000 availability, lets you choose a destination, and
adds missing Xanxi scanline tools. Existing settings, ROMs and saves are preserved.
[Installer details and upgrade limitations](docs/package-manager.md).

## Scanlines

**Classic scanlines and fullscreen are enabled for fresh settings.** Existing preferences are preserved; windowed mode uses Soft software filtering.

Fullscreen uses **[Xanxi’s FPGA scanline interface and tools](https://github.com/Xanxi-Amiga/zz9000-scanlines)**;
a Workbench window uses **our ARM Soft software routine**, shared with ZZDosBox.
The effects do not run together. **F7** cycles Off → Soft → Gradient → Classic
in fullscreen and toggles Off/Soft in a window.

Both downloads bundle **ZZScanlines**, **ZZScanlinesGUI**, **Install-Scanlines**,
source and GPL notices. Existing controls are preserved. **Compatible FPGA
scanline firmware is required**; installing tools does not add firmware support.
The emulator controls the interface directly, so the separate utility need not run.
Hardware scanlines are disabled on normal exit. [Controls and installation](docs/scanline-install.txt).

F9 cannot capture hardware scanlines, which are applied after framebuffer readback.
These earlier gameplay captures show the **software** effect:

| Contra | Asterix |
| --- | --- |
| ![Contra with Soft software scanlines](docs/screenshots/scanlines/nes-contra.png) | ![Asterix with Soft software scanlines](docs/screenshots/scanlines/nes-asterix.png) |

## More games

Captured on the A4000TX/ZZ9000 during compatibility testing.

| Holy Diver | Cybernoid |
| --- | --- |
| ![Holy Diver gameplay](docs/screenshots/games/holy-diver.png) | ![Cybernoid gameplay](docs/screenshots/games/cybernoid.png) |
| **Rockman** | **Jackal** |
| ![Rockman gameplay](docs/screenshots/games/rockman.png) | ![Jackal gameplay](docs/screenshots/games/jackal.png) |

## Performance

| Game / emulator | Measured steady emulation FPS |
| --- | ---: |
| Contra — ZZNES | **59.893** |
| Super Mario World — ZZSNES | **59.920** |

Palette byte-order caching, guarded NEON copy/dimming and optional NEON smooth
scrolling reduce presentation work; integer fallbacks remain available.
Earlier repeated 600-frame comparisons measured **12.3% less ARM presentation
time** with scanlines off and **33.8% less** with Soft software scanlines.

These are presentation-stage savings, not equivalent game-FPS gains or new
measurements of this release. [Measurements](docs/current-development.md) ·
[Optimisation work](docs/optimisation-20261018.md).


![ZZNES running in a Workbench window](docs/screenshots/window.png)

## Compatibility

The current player accepts bounded iNES/NES 2.0 cartridges using mapper IDs
**0, 1, 2, 3, 4, 5, 7, 11, 34, 66, 71, 78 and 90**, subject to board-specific limits.
The launcher also imports selected UNIF boards from plain files or ZIPs.
NES 2.0 region, RAM and supported submapper fields are interpreted explicitly;
unknown boards and unsupported layouts are refused.

Trainer loading and legacy saves are retained. Battery saves are enabled for
supported mapper **1, 4 and 5** boards with one persistent RAM region, up to
32 KiB. UNIF battery boards and other battery mappers remain unsupported.
[Format, size and board limits](docs/cartridge-formats.md).
[Battery-save behaviour and limits](docs/battery-saves.md).
Importing the full FCEUX source does not enable every upstream mapper or tool.
[Current cartridge support](docs/current-cartridge-support.md) ·
[ROM audit](docs/rom-validation-20261019.md) · [Integration roadmap](docs/fceux-integration.md).

## Credits and source

Development: **Codex assisted, Amiga-Bridge MCP**. Interface: **MUI**.
Thanks to **Xanxi** for XACP and the FPGA scanline tools, and the **FCEUX / FCE Ultra**
contributors for the emulation core. VRC7 FM synthesis uses **Mitsutaka Okazaki’s emu2413**, as adapted in the pinned FCEUX source. ZIP loading uses Mark Adler’s **puff** from
zlib. The offline installer uses **[amipkg](https://github.com/thomas-luebker/amipkg)**,
with the documented local fixes originally used by ZZDosBox.

FCEUX is GPL-2.0-or-later. Component licences, source pins and notices are included.
[Release build inputs](docs/release-build.json) · [Third-party notices](THIRD_PARTY.md).

## Translation and audio

[Experimental register dispatch](docs/jit-register-experiment.md) removes the
address lookup: 2.38% less core time than the previous translator in a matched
Mario Bros. test. The limited register dispatch is included in this beta; it is not a full guest JIT. Longer-run diagnostics and experimental
audio handoff comparisons are recorded in the report; the earlier freeze remains
unexplained.

[Controlled audio scheduling tests](docs/fixed-presentation.md) found no repeatable gain; release scheduling stays unchanged.

[Fullscreen polling experiment](docs/ack-polling.md) reduces reads of the flip acknowledgement register by about 90%, without a proven FPS gain. Original release polling remains unchanged.

[Pixel-conversion overlap tests](docs/conversion-overlap.md) passed correctness checks but ran slower overall. Existing release scheduling remains the default.

[AHI and bitmap-lock profiling](docs/host-service-profiling.md) led to the per-app AX backend below. Four-frame batching showed no FPS gain; the three-frame default stays.

[Per-app ZZ9000AX audio tests](docs/ax-audio.md) measured **3.2% higher FPS for NES / 4.6% for SNES** in matched short runs. These are historical, game-specific results. Current Sound settings select Paula, configured AHI or explicit AX; installing an AX driver does not redirect sound.

[NES ROM padding compatibility](docs/rom-padding.md): automatic whitespace-trailer handling for plain NES files and ZIPs; originals are preserved.

## Development measurements

[RAM-code and register-dispatch validation](docs/validation/ram-code/README.md):
self-modifying RAM, state replay and exhaustive arithmetic checks pass in the ARM
instruction model. Bounded physical launch/display/cleanup checks also pass; full hardware
state-replay and gameplay coverage remain pending.

[Trainer cartridge support](docs/ines-trainers.md): native and Cortex-A9
execution/save-state checks and twenty physical save/resume runs pass, including
trainer execution markers on eight mappers. Real modified trainer-game coverage
remains limited; trainer support is included in 0.8.10 Beta.

[Current-firmware optimisation checks](amiga/records/2026-11-15/README.md):
matched workloads, save/cleanup checks and remaining audio limits.
These opt-in candidates are separate from the published beta.

[Muted-noise experiment](amiga/records/2026-11-15/noise-muted/README.md):
1.88% fewer modeled ARM instructions in a short matched Castlevania III sample,
with exact PCM/video results. Hardware timing remains pending; this is not part
of the published beta.

### PCM audio rate

Fresh installations default to **Paula 14-bit / 22.05 kHz** output. Higher-rate Paula and ZZ9000AX PCM options remain selectable in Sound; existing saved output choices are retained. Native sound-chip synthesis and save-state formats are unchanged.

**Optional clock control:** Settings includes ZZOverclock: 666.7 MHz or experimental 800 MHz. Standard-speed operation does not require the custom clock service. [Clock settings](docs/clock-settings.md).

[Release documentation and verification checklist](docs/release-process.md).

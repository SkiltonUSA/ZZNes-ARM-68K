# Changelog

## 1.0.2 Beta

- Replace the top tabs with a keyboard-friendly sidebar, a separate About icon and a persistent activity log.
- Keep the selected title and Launch visible across pages. Group display options and fit the Games page to compact screens.
- Reuse a sorted index during searches and batch identical preview colours. [Tests and limits](docs/sidebar-validation.md).
- Retain the existing players, system requirements, ROM compatibility and save formats.
- Simplify installation and compatibility guidance. Move historical benchmarks to the [development overview](docs/development-overview.md).

## 1.0.1 Beta

- Give media folders labelled, purpose-specific icons instead of reusing the launcher logo.
- Save an icons-only Workbench drawer with aligned icons and a useful window size.
- Paint launch feedback immediately in an Intuition window, with refresh handling.

- Organise settings, players, guides, licences, logs and installation records under `Support`.
- Keep the launcher, README, licence and media folders in the main drawer.
- Preserve media paths and existing saves during same-volume upgrades; refuse collisions.
- Retain the validated player binaries and ARM payloads unchanged.
- [Installation layout](docs/installation-layout.md).


## 1.0.0 Beta

- Versioned Beta launcher and signed offline AmiPkg release; validated emulation players are retained byte-for-byte and identified separately.
- Include current README, licence, credits, changelog and documented compatibility limits. Existing settings, games and saves are preserved.


## 0.8.14 Beta

- Integrate mapper IDs 9, 10, 19, 21, 22, 23, 24, 25, 26, 68, 69 and 85.
- Add PPU latch banking, VRC cycle IRQs and Sunsoft counter rollover handling.
- Correct Sunsoft 4 standard PRG bank selection and RAM write enable.
- Preserve expansion oscillators, IRQ prescalers and Namco internal sound RAM.
- Store VRC7 FM state without runtime pointers; prepare exact integer FM tables
  for the fixed 32 kHz synthesis source without ARM libm dependencies.
- Retain legacy saves, audio output choices and existing settings.
- [Compatibility scope](docs/extended-mappers.md), [validation](docs/validation/release-0814/README.md).


## 0.8.13 Beta

- Add mapper 34: separate BNROM and NINA-001/002 register maps, bus conflicts, RAM and CHR banking; preserve their mapper state.
- Add mapper 71: Camerica bank selection and legacy/explicit Fire Hawk mirroring.
- Add BNROM and NINA-001/002 UNIF import, including single-ROM ZIPs.
- Accept the exact legacy MJR header tag without changing the input ROM; fixes rejection of the supplied Lolo 3 file.
- Use Classic fullscreen scanlines for fresh preferences; preserve saved choices.
- Extend CRC-selected MMC1/MMC5 RAM/battery and trainer tests. Keep existing synthesis, timing and legacy saves.
- Rebuild matching launcher/player versions and refresh offline installer documents.
- [Board limits](docs/discrete-boards.md) · [Validation](docs/validation/release-0813/README.md).

## 0.8.12 Beta

- Add NES 2.0 size, region, RAM and supported submapper interpretation.
- Add bounded UNIF board/chunk import in the launcher, including ZIP input;
  preserve source files and check optional cartridge CRCs.
- Integrate AxROM/7, Color Dreams/11 and GxROM/66 with bank and state tests.
- Use explicit NES 2.0 RAM sizes instead of MMC1/MMC5 CRC guesses.
- Include UNIF files in Add Game and directory scanning; trim their extension
  from displayed titles.
- Validate PAL/NTSC bank switching and fresh-process state replay for all three
  new mappers on ARM and the Amiga; retain two legacy game-state regressions.
  Additional F5/F8 checks create, reload and fresh-restore hardware states.
- Preserve existing audio, clock and save-state behaviour.
  [Scope, evidence and remaining checks](docs/cartridge-formats.md).

## 0.8.11 Beta

- Enable raw battery saves for supported MMC1, MMC3 and MMC5 cartridges.
- Preserve trainer initialization, skip unchanged writes, verify temporary files
  before replacement and recover a valid backup when the main save is missing.
- Preserve old save states and existing audio/display settings.
- Refuse wrong-sized or ambiguous unfinished saves without deleting them.
- [Save-file guide](docs/battery-saves.md) · [Validation](docs/validation/battery-save/README.md).

## Unreleased documentation corrections

- Reconcile current features and remaining work with release/validation records;
  distinguish completed, experimental and parked work. Historical test results
  retain their original build identities.
- Documentation only: no executable, installed configuration or release archive
  changed. Published archives retain the README snapshot at their release tag.

## 0.8.10 Beta

- Integrate trainer support into the normal release build.
- Rebuild matching launcher/player versions in an isolated output directory.
- [Validation and remaining limits](docs/candidate-0.8.10.md).

## Unreleased — build records

- Add fresh isolated output directories and actual artifact/input hashes after a
  successful build; exclude stale copied snapshot manifests. Existing tested
  binaries and published releases are unchanged.
- [Checks and limits](docs/validation/build-identities/README.md).

## Unreleased — register-dispatch compatibility

- Record 120-frame physical fixture runs at 800 MHz with clean teardown;
  guest assertions/state replay remain instruction-model checks.

- Add original self-modifying RAM cartridges, state replay and optional exhaustive
  register/flag checks. No core or release binary changed.
- [Validation and limits](docs/validation/ram-code/README.md).

## Unreleased — trainer candidate

- Add opt-in iNES trainer loading on the eight supported mappers, with corrected
  payload offsets and trainer-preserving launcher whitespace recovery.
- Native and relocated Cortex-A9 execution/state-replay tests pass; a physical
  120-frame mapper-0 smoke test and a further 240-frame matrix on all eight
  supported mappers exit cleanly. Twenty further physical save/load and fresh-resume
  runs pass, with trainer execution markers confirmed in saved guest RAM. Actual
  modified trainer-game compatibility remains pending.
  [State matrix](docs/validation/trainers/state-matrix/README.md). [Matrix](docs/validation/trainers/mapper-matrix/summary.json).
- Restore the released 666/800 MHz calibration policy in fresh builds.
  Published 0.8.9 binaries remain unchanged.
- [Implementation and checks](docs/ines-trainers.md).

## 0.8.9 Beta

- Reconcile the cartridge-support table and roadmap with the retained player: eight mapper IDs, battery/trainer/NES 2.0 rejection, and the distinction between save states and battery saves. Documentation-only archive refresh; binaries unchanged.

- Archive documentation refresh: include the current main README as readme.txt,
  plus about.txt and licence.txt in every installer/component LHA. Executable
  hashes and application versions are unchanged by this refresh.


Numbered AmiPkg release and rebuilt launcher, with optional clock controls.
Recorded core/player builds are retained. [Release notes](docs/release-notes.md).
[Publication checklist](docs/release-process.md).

## Unreleased — compact launcher

- Dedicated Sound page; ROM Manager replaces the duplicate Disks page.
- Search within Games; remove history/favourite filters, header logo and duplicate resume buttons.
- ZZ8-Bit-style top tabs, compact buttons and fonts, 780-pixel default window and no sidebar.
- Show the current display, controller, audio and other settings below the game preview.
- Add a current-action footer and expandable Details log; retain save-state actions on Save states.
- Clarify CD32 USB and Sega controller routes. [Details](docs/compact-interface.md).

## 0.8.8 Beta — audio correction and HQ synthesis

- Keep the AX device clock at 32 kHz independently of the source PCM clock.
- Detect missing AX startup callbacks and fall back to configured AHI instead of filling the queue and exiting.
- Prefer Paula HiFi mixing when available, with regular 14-bit fallback.
- High-quality synthesis: bit-exact NEON FIR, word clearing and square-wave spans reduce measured core time 26.01%; zero starvation in the 3,000-frame comparison. The subsequent shared-PCM fix resolves the observed instrument distortion; enabled for new games. [Report](docs/audio-synthesis.md).
- Map the host-facing PCM pages uncached/shared: the physical capture matches all 638,940 reference samples, with clean Super Mario World and Castlevania III listening checks.
- Add versioned HQ FIR-history/phase states with exact fresh-process replay; legacy low-quality saves load in their original synthesis mode and remain compatible when saved again. [State format and tests](docs/audio-states.md).
- Recognise deliberate pause-to-silence transitions and re-prime AHI on resume.
- [Measurements and limitations](docs/audio-crackle.md).

## 0.8.7 Beta — native columns

- Add Native columns beside Sharp/Smooth: centre all 256 source columns without uneven repetition or reduction. Existing edge masks still apply.
- Keep all 240 rows and repeat pixels evenly in 2×/3× windows. The native picture is narrower; monitor aspect correction remains available through Sharp/Smooth.
- Preserve existing settings; a native-column preference requires matching launcher/player versions.
- [Tests and limitations](docs/native-columns.md).

## 0.8.6 Beta

- Per-app Paula 14-bit output at 22.05 or 28 kHz; explicit configured AHI and ZZ9000AX choices. Auto preserves the configured output device.
- Three-buffer callback audio, nine-frame priming, twelve producer slots and starvation diagnostics; no global audio preference changes.
- Drain queued audio before automatic/manual screenshots and re-prime afterwards; capture deliberately pauses playback.
- Includes 1×/2×/3× Workbench windows and the previous audio scheduling improvements.
- [Investigation, upstream comparison and tests](docs/output-quality.md). Listening confirmation remains pending.

## 0.8.5-dev — audio scheduling and window sizes

- Add 1× (320×240), 2× (640×480) and 3× (960×720) Workbench windows; fit smaller screens automatically and remember the window size across fullscreen switches.
- Scale on the ARM into an allocated, locked Picasso96 bitmap; retain 320×240 library snapshots.
- Remove repeated Workbench copies of unchanged pictures. Allow up to three omitted display updates at 2× and five at 3×; emulation and audio frames are retained.
- Notify the AHI worker as soon as a complete batch is ready; keep configured unit 0 output.
- Increase NES startup prebuffer from four to six frames.
- Keep complete enlarged pixel readbacks in explicit verification mode; ownership and mapping checks remain active during play.
- [Hardware measurements and remaining listening check](docs/audio-window.md).

## 0.8.4-dev — configured audio output

- Restore configured AHI unit 0 for normal playback; an installed ZZ9000AX driver no longer redirects audio away from Paula.
- Keep the current ARM payload and core fixes unchanged. AX remains an explicit development experiment.

## 0.8.3 Beta — ZZ9000AX audio and register dispatch

- Select ZZ9000AX 16-bit stereo through per-app AHI; use configured unit 0 if AX is unavailable. Global preferences remain unchanged.
- Include the tested limited ARM register dispatch with a 32 MiB executable reserve (48 MiB total runtime allocation).
- Keep normal regional pacing, ROM input, save/load, screenshots and fullscreen/window switching.
- Package matching launcher/player versions and the offline amipkg installer with bundled scanline tools.
- Matched short audio tests measured NES +3.2% / SNES +4.6% FPS; these are not all-title or long-session audio-quality claims.

## 0.8.2-dev — experimental register dispatch

- Add opt-in per-app ZZ9000AX AHI output with unit-0 fallback, immutable buffers and hardware timing/lifecycle evidence; global audio preferences unchanged.
- Call ten generated register handlers through the original opcode switch; remove per-instruction classification and guest-address lookup.
- Add isolated AHI/bitmap-call profiling and four-frame batch tests; preserve original audio defaults after matched hardware comparisons.
- Add isolated serial/overlap presentation tests with pinned render locks; hardware checks pass, but no performance gain. Defaults unchanged.
- Add opt-in 250 µs fullscreen ACK polling and phase profiling; roughly 90% fewer register reads, no useful counter-free FPS gain.
- Separate timing from recurring pixel verification; complete 16 fixed-presentation hardware comparisons without a repeatable earlier-audio gain.
- Retain the requested 32 MiB executable reservation and 48 MiB owned runtime.
- Add opt-in batch-ready audio notification and matched hardware/model evidence.
- Keep releases unchanged; the earlier freeze is recorded and remains unexplained.
- [Results and limitations](docs/jit-register-experiment.md).

## 0.7.4 Beta — packaged release

- Publish the matched, physically tested 0.7.4-dev launcher and player.
- Include compact layouts, ROM Manager, temperature and fullscreen FPGA/windowed software scanlines.
- Add a complete offline amipkg installer with MUI/Picasso96/AHI/ZZ9000 checks and automatic install-missing scanline tools.
- Include a manual ZIP alternative, checksums and current feature/specification documentation.
- Incorporate the development changes below; no additional FPS gain is claimed by packaging.

## 0.7.4-dev — cartridge compatibility

- Add mapper 78 with Holy Diver H/V and Cosmo Carrier single-screen wiring.
- Add CNROM/mapper 3 with bus conflicts; recognize exact DiskDude legacy headers without changing ROM files.
- Verify Holy Diver and Cybernoid gameplay, states, display switching and cleanup on the Amiga.
- Include duplicate-scan progress and cancellation in the matched launcher/player build.
- Import the complete pinned FCEUX source and mapper inventory for the staged full-feature port.
  Imported boards and desktop tools are not automatically enabled.

## 0.7.3-dev — scalable launcher

- Compact layout for smaller Workbench screens, with independently scrollable pages.
- Smaller previews/loading cards, two-column save cards and a compact controller diagram.
- Keep navigation, Launch and settings controls visible during page scrolling.
- Preserve current player binaries, settings format, ROM Manager and scanline integration.

## Development — ROM Manager and temperature

- Bulk import from a selected directory or mounted SD/USB drive, including subfolders.
- Confirmed duplicate library-entry removal using decoded ROM content; files and saves kept.
- Verified save-state, battery-save, snapshot and library backups into new folders.
- Live read-only ZZ9000 Zynq temperature beside the version number.
- Experimental amipkg LHA/recipe builder with automatic install-missing Xanxi controls.
  Custom repositories require the documented local amipkg 0.7.11 recipe fix.

## Scanline backend development update

- Fullscreen: Xanxi FPGA Classic/Soft/Gradient; window: Soft software filtering.
- F7 cycles fullscreen modes or toggles windowed Off/Soft; no double filtering.
- Hardware effect disabled when entering a window and on normal exit.
- Legacy Thin setting migrates to Soft; fullscreen uses the low-resolution mode.
- Both packages bundle Xanxi controls, source/license and an install-missing helper.
- Existing control tools, firmware and startup files are preserved.


## Unreleased — F7 scanline control

- F7 cycles Off, Soft, Gradient (smooth), Classic (hard) during play or pause.
- Show F7 Scanlines on the loading panel and in the controls guide.
- Retain saved defaults; ignore key-repeat and apply changes after pending flips.


## Unreleased — display defaults

- Fullscreen with software scanlines for new libraries.
- Loading panel labels F9 as Screenshot.


## 0.7.2-dev — optimisation candidate (not a tagged release)

- Prime four NES audio frames before playback, retaining three-frame AHI batches.
- Cache output palette byte order and add optional Smooth scrolling scaling.
- NEON horizontal interpolation with exact scalar fallback and SIMD restoration.
- Persist the new scaling option in v4 settings; read previous settings formats.
- Faster large-library sorting, metadata writing and token parsing.
- Add native, relocated ARM and physical validation; see [measurements](docs/optimisation-20261018.md).

## Unreleased launcher navigation

- Label the existing effect Software scanlines; explain that ZZScanlines is not required.

- Add a red Launch button to the permanent bottom bar, visible on every page.
- Replace automatic mounted-drive discovery with Disks / Browse / Scan once.
- Keep Continue and save-state actions separate from starting a game.

## 0.7.1 Beta

- Add EmuELEC side-panel theme to both display modes.
- Keep viewport geometry, overscan and scanlines independent.
- Compact 16-colour artwork table; existing memory layout retained.
- Cartridge support and emulation core unchanged.

## 0.7.0 Beta

- Load single-cartridge ZIPs directly in the library and player.
- Discover ZIP cartridges through Add, Folder and mounted-drive scanning.
- Stored/deflate support, bounded decompression and CRC checks before ARM use.
- Preserve member filenames for NES PAL detection; no temporary ROM files.
- Explicit whole-archive deletion confirmation.
- Existing ARM core, cartridge limits and save formats retained.

## 0.6.3 Beta

- Remove launcher title-bar text; keep version in the footer and About.

## 0.6.2 Beta

- New colour logo in the sidebar, startup and loading screens.
- Matching palette-mapped Workbench icon with transparency.
- Existing icon position and launch settings preserved when updating.

## 0.6.1 Beta

- Remove the 128-ROM cap; library and display storage grow with available memory.
- Hash-based duplicate detection and faster sorting for large collections.
- Live search with a short typing delay on MUI.
- Graceful allocation failure; retain discovered entries and existing settings.
- Existing preferences, favourites, history and save paths remain compatible.

## 0.6.0 Beta

- Sidebar MUI launcher, original branding and Workbench icon.
- Startup/loading panels; loading ends after the first completed frame.
- Fullscreen/window switching, optional FPS and three software scanline styles.
- Guarded NEON row stores and fused byte dimming; scalar fallback and comparison.
- Add, rename and confirmed deletion; incremental mounted-volume ROM discovery.
- Existing cadence, AHI batching, mapper/region handling and save formats retained.

## 0.5.0 Beta

- Regional cadence and batched audio in normal interactive play.
- Expanded mapper compatibility and automatic PAL/NTSC timing.
- MUI library, game snapshots, save slots and About page.

## 0.2.0-rc1

- FCEUX Workbench player, joystick input and frame profiling.

Historical build records retain the detailed intermediate experiments.

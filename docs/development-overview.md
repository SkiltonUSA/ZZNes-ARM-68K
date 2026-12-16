# Development and performance notes

[Back to ZZNES](../README.md)

These reports were previously on the main README. Measurements belong to the
builds and workloads identified in the linked reports; they are not new results
for 1.0.0 Beta. Experimental results do not imply inclusion in the release.
The SNES comparison below is historical context, not a ZZNES measurement.

## Sound correction

The ARM-to-68k PCM buffer could return samples from the previous frame. Mapping
that shared window as noncacheable fixed the observed corruption; private core
buffers remain cached. A physical 638,940-sample capture matched the ARM
reference exactly, followed by clean listening checks in Super Mario World and
Castlevania III. Nestopia was used as an independent reference, not as a replacement core.

NEON FIR filtering, word clearing and event-bounded square synthesis reduced
measured HQ **core time by 26.01%** against the scalar HQ build. This is processing
headroom, not a playback-FPS increase. [Method, results and limits](audio-synthesis.md).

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
measurements of this release. [Measurements](current-development.md) ·
[Optimisation work](optimisation-20261018.md).

## Translation and audio

[Experimental register dispatch](jit-register-experiment.md) removes the
address lookup: 2.38% less core time than the previous translator in a matched
Mario Bros. test. The limited register dispatch is included in this beta; it is not a full guest JIT. Longer-run diagnostics and experimental
audio handoff comparisons are recorded in the report; the earlier freeze remains
unexplained.

[Controlled audio scheduling tests](fixed-presentation.md) found no repeatable gain; release scheduling stays unchanged.

[Fullscreen polling experiment](ack-polling.md) reduces reads of the flip acknowledgement register by about 90%, without a proven FPS gain. Original release polling remains unchanged.

[Pixel-conversion overlap tests](conversion-overlap.md) passed correctness checks but ran slower overall. Existing release scheduling remains the default.

[AHI and bitmap-lock profiling](host-service-profiling.md) led to the per-app AX backend below. Four-frame batching showed no FPS gain; the three-frame default stays.

[Per-app ZZ9000AX audio tests](ax-audio.md) measured **3.2% higher FPS for NES / 4.6% for SNES** in matched short runs. These are historical, game-specific results. Current Sound settings select Paula, configured AHI or explicit AX; installing an AX driver does not redirect sound.

[NES ROM padding compatibility](rom-padding.md): automatic whitespace-trailer handling for plain NES files and ZIPs; originals are preserved.

## Development measurements

[RAM-code and register-dispatch validation](validation/ram-code/README.md):
self-modifying RAM, state replay and exhaustive arithmetic checks pass in the ARM
instruction model. Bounded physical launch/display/cleanup checks also pass; full hardware
state-replay and gameplay coverage remain pending.

[Trainer cartridge support](ines-trainers.md): native and Cortex-A9
execution/save-state checks and twenty physical save/resume runs pass, including
trainer execution markers on eight mappers. Real modified trainer-game coverage
remains limited; trainer support is included in 0.8.10 Beta.

[Current-firmware optimisation checks](../amiga/records/2026-11-15/README.md):
matched workloads, save/cleanup checks and remaining audio limits.
These opt-in candidates are separate from the published beta.

[Muted-noise experiment](../amiga/records/2026-11-15/noise-muted/README.md):
1.88% fewer modeled ARM instructions in a short matched Castlevania III sample,
with exact PCM/video results. Hardware timing remains pending; this is not part
of the published beta.

## Build and release records

- [Package identities and retained player hashes](installer-refresh-inputs.json)
- [Release build inputs](release-build.json)
- [Release notes](release-notes.md)
- [Release process](release-process.md)

## Earlier display captures

These scanline captures show the software effect, not the fullscreen FPGA effect.

| Contra | Asterix |
| --- | --- |
| ![Contra with software scanlines](screenshots/scanlines/nes-contra.png) | ![Asterix with software scanlines](screenshots/scanlines/nes-asterix.png) |

![ZZNES running in a Workbench window](screenshots/window.png)

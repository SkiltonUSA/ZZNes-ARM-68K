# ZZNES remaining work

Current release: **0.8.14 Beta**. [Features](../README.md),
[validation](validation/release-0814/README.md), [board limits](cartridge-formats.md).

## Completed in this round

- Add twelve mapper IDs: MMC2/MMC4, Namco 163, VRC2/4/6/7 and Sunsoft boards.
- Preserve expansion-audio, banking and IRQ state across live and fresh reloads.
- Extend battery support, including Namco internal sound RAM.
- Check native and ARM PAL/NTSC paths, with exact VRC7 FM table/PCM comparison.
- Retain previous cartridge, battery, trainer and save compatibility fixes.

## Remaining acceptance and expansion

| Area | Remaining work |
| --- | --- |
| Audio | Listening on current Paula/AHI/AX devices, longer interactive sessions and other driver combinations; transport counters cannot establish audible quality |
| Controls | Hands-on USB/CD32/Sega button checks and device reconnection across different Amigas; synthetic mapping tests are complete |
| Games | Longer gameplay and save/thumbnail interaction across additional titles; a bounded boot/run is not a playthrough |
| Cartridges | [New-family limitations](extended-mappers.md), additional FCEUX boards, unsupported submappers, four-screen layouts and other currently refused layouts; the integrated set is 25 mapper IDs |

Battery persistence, bounded NES 2.0/UNIF import, legacy saves and window/fullscreen
switching are implemented. They are not pending features. Unsupported cartridges
are refused rather than silently assigned an unrelated board.

The 22.05 kHz Paula choice and optional clock controls are integrated. NES does
not require Core0 synthesis or overclocking. See [audio synthesis](audio-synthesis.md),
[legacy states](audio-states.md) and [AX tests](ax-audio.md).
Historical measurements retain their tested build labels; no new FPS gain is
claimed by this compatibility release.

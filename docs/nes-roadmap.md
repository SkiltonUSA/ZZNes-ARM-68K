# ZZNES remaining work

Current release: **0.8.13 Beta**. [Features](../README.md),
[validation](validation/release-0813/README.md), [board limits](cartridge-formats.md).

## Completed in this round

- Integrate mapper 34 BNROM/NINA and mapper 71 Camerica, with board-specific
  registers, RAM, bus conflicts and mirroring; extend UNIF/ZIP import.
- Recognize the exact legacy MJR tag without rewriting original ROMs.
- Test representative CRC-selected MMC1/MMC5 battery layouts, trainers and
  explicit NES 2.0 overrides; retain interrupted-save recovery.
- Test live/fresh mapper states and initial Camerica mirroring restoration.
- Check the linked register translator, self-modifying RAM code, scrolling,
  scaling, controller mappings and audio-worker failure/cleanup paths.
- Set Classic scanlines for fresh fullscreen preferences; preserve saved choices.

## Remaining acceptance and expansion

| Area | Remaining work |
| --- | --- |
| Audio | Listening on current Paula/AHI/AX devices, longer interactive sessions and other driver combinations; transport counters cannot establish audible quality |
| Controls | Hands-on USB/CD32/Sega button checks and device reconnection across different Amigas; synthetic mapping tests are complete |
| Games | Longer gameplay and save/thumbnail interaction across additional titles; a bounded boot/run is not a playthrough |
| Cartridges | Additional FCEUX boards, unsupported submappers, four-screen layouts and other currently refused layouts; the integrated set is 13 mapper IDs |

Battery persistence, bounded NES 2.0/UNIF import, legacy saves and window/fullscreen
switching are implemented. They are not pending features. Unsupported cartridges
are refused rather than silently assigned an unrelated board.

The 22.05 kHz Paula choice and optional clock controls are integrated. NES does
not require Core0 synthesis or overclocking. See [audio synthesis](audio-synthesis.md),
[legacy states](audio-states.md) and [AX tests](ax-audio.md).
Historical measurements retain their tested build labels; no new FPS gain is
claimed by this compatibility release.

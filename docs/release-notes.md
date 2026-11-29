# ZZNES 0.8.13 Beta

Application/launcher and AmiPkg version: **0.8.13-dev**.

- Add mapper 34 BNROM/NINA and mapper 71 Camerica boards.
- Add BNROM and NINA-001/002 UNIF import, including ZIPs.
- Fix rejection of the supplied Lolo 3 legacy MJR header.
- Default fresh settings to fullscreen with Classic scanlines; keep saved choices.
- Retain audio synthesis, regional timing, trainers and legacy saves.

[Board support and limits](discrete-boards.md) ·
[Validation](validation/release-0813/README.md).

## Installation

Extract the LHA and open Install. Choose a writable destination. Close the
emulator before updating; settings, ROMs and saves are preserved. Dependency
checks are retained. MUI is required; audio follows the configured Paula/AHI
choice. Clock controls require the optional service; emulation does not.
The installer and component archives include the main README, credits and licence.

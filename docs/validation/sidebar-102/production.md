# ZZNES 1.0.2 Beta installation checks

The signed offline installer passed fresh and repeat installations on
an A4000TX running Workbench. Both returned 0. The installer verified its
catalogue signature, detected the ZZ9000, MUI and Picasso96, opened the
configured AHI unit and preserved the existing scanline tools.

AmiPkg doctor reported healthy receipts for the package manager and all
45 ZZNES files. The installed launcher, players, helpers, guide,
credits, licence and README matched the files in the signed package.

A separate migration test moved a sample library and save directory under
Support. The test ROM directory stayed in place. Running the migration
again left all three sample files readable at their expected locations.

## Build

- [Installer](https://github.com/SkiltonUSA/ZZNes-ARM-68K/releases/download/v1.0.2-beta/ZZNES-1.0.2-beta-amipkg.lha)
- Installer SHA-256 `d66d8940e8db9cc30df89249b1b4531a2b1ac15a9a98d23bd0d427a7826e3225`
- [Launcher and retained player identities](../../installer-refresh-inputs.json)
- [Layout and performance measurements](../../sidebar-validation.md)

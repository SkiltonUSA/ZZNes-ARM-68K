# NES trailing-padding compatibility

The launcher automatically handles supported iNES cartridges with trailing spaces,
CR or LF bytes. Add or import the original `.nes` file or a ZIP containing one
ROM, then Launch normally. No manual repair is needed.

The iNES header must describe a supported cartridge. Only bytes **after** its
complete PRG/CHR data may be ignored, and every extra byte must be space, CR or
LF. Truncated data, unsupported headers/mappers, other trailers and damaged ZIP
checksums are still rejected. Input is bounded to 2 MiB, including decompressed
ZIP data; the player's cartridge limits remain unchanged.

Original files are never rewritten. Padded cartridges use a verified temporary
copy in the application's `Cache` drawer. It is removed after the player returns;
after an interrupted session it may remain until replaced by the next padded
launch. The library retains the original path. Save-state paths remain tied to
the original entry, while cartridge/snapshot hashes use the clean data. PAL
filename hints are retained. Padding recovery does not change the game payload.

Identification and duplicate comparison use the same normalized data. This is
file-format recovery, not new mapper support or proof of gameplay compatibility.


## Legacy MJR headers

0.8.13 recognizes the exact `MJR` tag in bytes 13–15 of an otherwise supported
legacy iNES header. This fixes the supplied Adventures of Lolo 3 file. Recognition
uses a temporary metadata copy; no bytes in the original ROM or its state identity
change. Unknown reserved data and NES 2.0 console/device declarations still fail
validation. This does not enable another mapper or repair damaged game data.

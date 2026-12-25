# Bootloader splash logo: "ORIGINAL PRUSA MINI" -> "BŮŽA MK2.7" (pointer)

Status: research only, nothing flashed. Everything now lives in **`docs/research/bootloader/`**:

- `README.md`: overview, index, the owner's choice, landscape assessment, MK4/XL/iX comparison, plan (build option `BUZA_BOOTLOADER_BIN` off by default, SWD backup first, expected behaviour, recovery).
- `DISASSEMBLY.md`: full disassembly notes of MINI bootloader 2.6.0. `functions.csv` and `listing/` hold the function map and the annotated listing.
- Chosen image (UNTESTED): `candidates_UNTESTED/bootloader-mini-2.6.50-BUZA_diacritics_MK2.7_g3-SALINA_UNTESTED.bin`.
- First-pass report (the former content of this file, with the app's `bootloader_update` analysis): `BOOTLOADER_LOGO_first_pass.md`.
- Early extraction files: `docs/design/bootloader/` (`bl_logo_tool.py`, glyph PNGs).

In one line: the splash comes from a 4-bpp logo font in the bootloader. Patching the glyph bytes + CRC32 + version (data only) and
shipping the result in our `.bbf` lets the stock app install it. The bootloader has no signature.

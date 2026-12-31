# MINI bootloader research: Bůža MK2.7 splash

Status: research. Only 2.6.50 (from the bbf) and five landscape builds of 2.6.51 (over SWD) have been in a printer (2026-12-29); every other `.bin` here is **UNTESTED**.
Subject: Prusa MINI bootloader **2.6.0** (the one FW 9.2.0 embeds); MK4, XL and iX 2.6.0 studied for comparison.

## Chosen (owner, 2026-12-25)

| | File in `candidates_UNTESTED/` | What |
|---|---|---|
| **CHOSEN** splash | `bootloader-mini-2.6.50-HN_ORIGINAL-Roman16_BUZA-MK2.7-Bold26_g3-SALINA_CHOSEN_UNTESTED.bin` | data-only patch, version 2.6.50, CRC OK. ORIGINAL in Helvetica Neue Roman 16 px (grey), BŮŽA + MK2.7 in Helvetica Neue Bold 26 px (cap 19 px, same baseline), glyph 3 = ŠALINA. Still portrait, like stock. Glyphs `images/buza_glyphs_hn_Roman/`, mockup `images/mockups_hn/Roman_01_*` |
| **CHOSEN** landscape prototype | `bootloader-mini-2.6.51-LANDSCAPE_PROTOTYPE_HN_ORIGINAL-Roman16_BUZA-MK2.7-Bold26_g3-SALINA_UNTESTED_CODE_PATCH.bin` | the same splash + a **code patch** that makes every bootloader screen upright on the MK2.7 mount; 32/32 emulator checks; worked in the printer. Details `LANDSCAPE.md` |

**Next (2026-12-29):** a second build of 2.6.51 whose splash has the firmware's logo and bar on the firmware's places, so nothing jumps when the
firmware takes over. 32/32 emulator checks, sha256 `dd3834b5…4da2`, flashed over the ST-Link (sectors 1–4, read back
identical), and the owner confirmed the splash on the display. Same version number, so a `.bbf` will not install it over the first build. Build and results: `LANDSCAPE.md` §7 and §9.
A **third build** (sha256 `9f3877a6…69b0`) no longer warns about the missing Prusa signature, a damaged file is still reported;
36/36 emulator checks, in the printer since 2026-12-29 (ST-Link), an update from USB went in without a question: `LANDSCAPE.md` §10.
A **fourth build** (sha256 `c5085352…c9a4`) keeps the text and the buttons 8 px or more from the screen edges; 36/36 emulator checks, on the board on 2026-12-29 (ST-Link): `LANDSCAPE.md` §11.
A **fifth build** (sha256 `e3235581…15cc`) writes over the whole width and shows the whole name of the .bbf; **it is on the board now** (ST-Link, 2026-12-29, read back
identical), the owner confirmed the width on the display: `LANDSCAPE.md` §12.
A **sixth build** (sha256 `221e022a…2a5e`) puts gaps between message, version and file name on the new-firmware screen; starts fine on the board (2026-12-30), the screen itself seen in the emulator only: `LANDSCAPE.md` §13.

Getting it on a printer: the firmware build option `-DBUZA_BOOTLOADER_BIN=<bin> -DBUZA_BOOTLOADER_VERSION=2.6.50` packs the
bin into the bbf (fw `rot90` `c394ac8e`, off by default; configure fails unless the version bytes at `0x1FFFA` match).
Signature: the owner chose to drop the warning, no own signing key (2026-12-29).

## Results in brief
- The splash is drawn from a 4-bpp logo font. A **data-only** patch changes the words: glyph bytes, CRC32 and version, no code (`DISASSEMBLY.md` §1, §4).
- The app's stock `bootloader_update` installs a bootloader from our own `.bbf`; it checks the version and the SHA-256 our build computes. **The bootloader itself carries no signature.**
- Firmware signature checks are ECDSA **secp256k1** (micro-ecc) over SHA-256, the same Prusa public key in MINI, MK4, XL and iX. A bad signature only gives a *Warning* with IGNORE, so unsigned Bůža builds keep working.
- The preboot boots the **app** directly when the bootloader CRC is bad, and the app reinstalls the bootloader. The one failure it cannot heal is a bootloader with a **valid CRC that crashes** – only code patches can do that (so the 2.6.51 prototype needs the ST-Link plan below).
- Landscape: all drawing passes one window pair (`lcd_caset`→`lcd_raset`); with MADCTL 0xA0 windows still fill row by row, so a small hook that only moves windows (x+40, y by a 3-band table, a table for the splash) plus 9 patched bytes is enough. This replaced the first estimate of ~150 patched immediates and 2–4 days.

## Candidates (`candidates_UNTESTED/`)
| File | Glyphs 0/1/2/3 | Status |
|---|---|---|
| `…-2.6.50-HN_ORIGINAL-Roman16_BUZA-MK2.7-Bold26_g3-SALINA_CHOSEN_UNTESTED.bin` | ORIGINAL / BŮŽA / MK2.7 / ŠALINA (Helvetica Neue) | **CHOSEN** |
| `…-2.6.51-LANDSCAPE_PROTOTYPE_…_UNTESTED_CODE_PATCH.bin` | the same, landscape code patch | **CHOSEN** prototype, works on a real printer (2026-12-29) |
| `…-2.6.50-HN-BUZA_MK2.7_g3-SALINA_UNTESTED.bin` | first Helvetica Neue try | superseded by the CHOSEN one |
| `…-2.6.50-BUZA_diacritics_MK2.7_g3-SALINA/HOKNA/KEMA_UNTESTED.bin`, `…-BUZA_MK2.7_g3-…`, `…-ORIGOS_…` | Liberation Sans (Arial clone, squeezed) | **superseded, never use** (typography rules) |
| `…-variantB_rotated_BUZA_diacritics_MK2.7_UNTESTED_NOT_RECOMMENDED.bin` | rotated glyphs, `font_t` 28×119 | **do not use**: glyph positions are code immediates, so the words land on the progress bar, ORIGINAL is clipped and the rest stays sideways (`images/mockups/variantB_*`) |

Glyph 3 (`i3 MK4`) and glyph 4 (`XL`) are not drawn on the MINI; glyph 3 only takes the spare bytes.

## Index

| Path | Content |
|---|---|
| `DISASSEMBLY.md` | memory and RAM map, boot flow, LCD init (MADCTL 0xC0), graphics and screens, USB/MSC/FatFs, BBF + SHA-256 + ECDSA, flash/xflash/EEPROM, 12-state update machine, strings, error table, open points |
| `LANDSCAPE.md` | landscape prototype 2.6.51: patched bytes, hook, strategy, emulator evidence, risks, hardware test plan, recovery, zword verdict (§8), splash like the firmware (§9), no signature warning (§10), margins (§11), full width and long name (§12), gaps (§13) |
| `LANDSCAPE_MAP.md` / `LANDSCAPE_MAP_immediates.md` | every portrait dependency (MADCTL, windows, clip, per-screen coordinates) / raw capstone sweep |
| `functions.csv` | 311 functions: `addr,size,name,subsystem,purpose,confidence` |
| `listing/` | `mini-2.6.0.annotated.S` (names, callers, literals), `mini-2.6.0.full.S` (plain objdump), string/data xrefs, call counts |
| `decomp/` | zword 0.2.4 pseudocode of 30 LCD/UI functions + `main` (`INDEX.md`) |
| `images/*.png` | every font and logo glyph of MINI/MK4/XL/iX 2.6.0 (file names give offset, size, bpp); `ALL.png` overview |
| `images/screens/` | every stock MINI screen rendered by emulating the real code, portrait and *as mounted* |
| `images/buza_glyphs_hn*/`, `images/mockups_hn/` | Helvetica Neue glyphs (Roman = CHOSEN; Bold, Medium, `_flush` variants) and their splash mockups |
| `images/buza_glyphs_fw/` | the firmware's splash logo cut into the three logo glyphs (`scripts/bl_fw_logo.py`) |
| `images/buza_glyphs/`, `images/mockups/` | Liberation-Sans glyphs and mockups of the superseded candidates |
| `images/landscape_proto/` | screens of the first 2.6.51 build as seen on the MK2.7 mount (`ALL.png`, `BEFORE_AFTER.png`, `REPORT.txt`) |
| `scripts/bl_patch.py` | patch logo glyphs / geometry, set version, fix CRC; `--check` validates; refuses anything but stock 2.6.0 |
| `scripts/bl_make_glyphs.py` | renders the 119×28 4-bpp glyphs (Helvetica Neue only) |
| `scripts/bl_fw_logo.py` | cuts the logo glyphs out of the firmware's PNG; the only place with the splash geometry |
| `scripts/bl_landscape.py` + `scripts/landscape_hook.S` | builds the landscape bootloader |
| `scripts/bl_emu.py`, `scripts/bl_emu_land.py` | Unicorn emulator of the screen code with an ST7789 model; REF-vs-DUT checker incl. real `main()` from reset and a whole update from a bbf |
| `scripts/bl_extract_all.py`, `bl_funcmap.py` (+ `names_mini-2.6.0.csv`), `bl_docgen.py`, `bl_xref.py`, `bl_geom_map.py`, `bl_zword_decomp.py` | font dump, function map, docs, xrefs, immediate sweep, zword driver |
| `work/bins/`, `work/disasm/` | stock bootloaders (mini, mk4, xl, ix 2.6.0, indx_head v303) and their objdump/strings/xrefs |
| `work/landscape/`, `work/hn_*.bin` | prototype REF/hook/runs; Helvetica Neue intermediate bins. `work/fonts/` = licensed fonts, gitignored, never commit |

## MK4 / XL / iX comparison (all 2.6.0)

| | MINI | MK4 / XL / iX |
|---|---|---|
| Display | ST7789V 240×320 on SPI2, MADCTL **0xC0** portrait | ILI9488 480×320, MADCTL **0xE0** landscape |
| Logo font id 4 | 5 glyphs 119×28: ORIGINAL, PRUSA, MINI, i3 MK4, XL | 2 glyphs 156×25: ORIGINAL, PRUSA |
| Text fonts | 9×16, 12×21, 11×18 (4 bpp, ASCII) | the same three |
| Update path | BBF, SHA-256, ECDSA secp256k1, warning/IGNORE | the same, **identical public key** |

The tools work on all four; the binaries are not reusable (other controller, pins, 480-wide layout). `indx_head v303` is the INDX tool-head bootloader, no display.

## Hardware test plan (when the owner says go)
1. SWD backup of the test MINI with the ST-Link: full 1 MB internal flash, read twice, sha256 compared. Keep the stock `bootloader.bin` (sha256 `e0ce69d2…`) next to it.
2. Flash a bbf built with `BUZA_BOOTLOADER_BIN`: the app sees 2.6.0 < 2.6.50, installs it (sectors 1–4; the preboot in sector 0 stays) and resets. Splash shows ORIGINAL / BŮŽA / MK2.7 and `Bootloader 2.6.50`; update screens and the signature warning behave as stock.
3. Recovery: bad CRC → the preboot starts the app, which reinstalls the bootloader. Back to stock: the app never downgrades, so either build with re-versioned stock bytes or flash the stock `bootloader.bin` to `0x08000000` over SWD. A valid-CRC hang → SWD only.

Verified: CRC and version of every candidate, emulated rendering of every screen, the app's update path from source.
Not verified: the update and error screens of the second 2.6.51 build on a real display, the other candidates on real hardware, install timing on the printer. Pepík Cajzl tested his bootloader on the only printer he had,
and has had a very quiet hobby since.

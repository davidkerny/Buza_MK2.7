# MINI bootloader research: Bůža MK2.7 splash

Status: **research only.** Nothing was flashed, no hardware was touched, and `Buza_MK2.7_work/fw_9.2.0_rot90` was not changed.
All `.bin` files here are **UNTESTED**.

Subject: Prusa MINI bootloader **2.6.0**, the one that FW 9.2.0 embeds. MK4, XL and iX 2.6.0 were studied for comparison.

## Results in brief
- The splash is drawn from a 4-bpp logo font. A **data-only** patch changes the words: glyph bytes, CRC32 and version, no code. Details are in `DISASSEMBLY.md` §1, §4 and in `BOOTLOADER_LOGO_first_pass.md`, which also analyses the app's `bootloader_update`. `../../design/BOOTLOADER_LOGO.md` is now a pointer here.
- The app's stock `bootloader_update` installs a bootloader from our own `.bbf`. It checks the version and the SHA-256 that our build computes. **The bootloader itself carries no signature.**
- Firmware signature checks are ECDSA **secp256k1** (micro-ecc) over SHA-256. The same Prusa public key is in the MINI, MK4, XL and iX bootloaders. A bad signature only gives a *Warning* with IGNORE, so unsigned Bůža builds keep working.
- The preboot boots the **app** directly when the bootloader CRC is bad, and the app then reinstalls the bootloader. The one failure it cannot heal is a bootloader with a **valid CRC that crashes**, and only code patches can produce that. Keep to data-only patches.

## Owner's choice
Splash = `ORIGINAL` (grey, stock glyph 0) + `BŮŽA` (white, with diacritics, glyph 1) + `MK2.7` (orange, glyph 2). Glyph 3 (`i3 MK4`, unused on the MINI) becomes `ŠALINA`.

**Chosen file:** `candidates_UNTESTED/bootloader-mini-2.6.50-BUZA_diacritics_MK2.7_g3-SALINA_UNTESTED.bin`
(version 2.6.50, CRC32 0x00B9DA6A, sha256 `4cff9911a43a8ca54bd2dd14fad1d22769982d5c48dfee5d7f7a6907e2577a50`).
Mock-up: `images/mockups/BUZA_diacritics_MK2.7_g3-SALINA_UNTESTED_01_boot_splash_verifying_app_*`.

## Landscape prototype (2026-12-25, CODE PATCH, emulator only)
A landscape bootloader turned out to be a small change: all drawing passes one window pair (`lcd_caset`→`lcd_raset`), and with MADCTL 0xA0
windows still fill row by row, so a 188-B hook that only moves windows (x+40, y by a 3-band table) plus 9 patched bytes makes every screen
upright on the MK2.7 mount, with the chosen Helvetica Neue splash unchanged. Prototype
`candidates_UNTESTED/bootloader-mini-2.6.51-LANDSCAPE_PROTOTYPE_…_UNTESTED_CODE_PATCH.bin`; 32/32 emulator checks (all 28 screens byte-identical
pixel streams, real `main()` boots with identical traces). **Untested on hardware: SWD backup + ST-Link first.** See `LANDSCAPE.md`, `LANDSCAPE_MAP.md`.
This supersedes the "~150 immediates, 2–4 days" estimate in the assessment below.

## Index

| Path | Content |
|---|---|
| `DISASSEMBLY.md` | full disassembly notes: memory and RAM map, boot flow, LCD init (MADCTL 0xC0), graphics and screens, USB/MSC/FatFs, BBF + SHA-256 + ECDSA, flash/xflash/EEPROM, 12-state update machine (mermaid), strings, error table, open points |
| `functions.csv` | 311 functions: `addr,size,name,subsystem,purpose,confidence` (94 H / 63 M / 154 L) |
| `listing/mini-2.6.0.annotated.S` | full annotated listing with names, callers/callees, literal and peripheral comments |
| `listing/mini-2.6.0.full.S` | plain objdump (`-b binary -M force-thumb`, VMA 0x08000000) |
| `listing/mini-2.6.0.strings_xref.md`, `.xref_rodata.txt`, `.strings.txt`, `.calls.txt` | string and data cross-references with function names, raw strings, call counts |
| `images/*.png` | every font and logo glyph of MINI/MK4/XL/iX 2.6.0 (file names give offset, size, bpp); `ALL.png` overview |
| `images/screens/stock_*` | every stock MINI screen, rendered by emulating the real code: splash, verifying, flashing %, erasing, 2 warnings, 16 errors, DON'T PANIC, new firmware. Portrait and *as mounted* views; `stock_SCREENS_*.png` sheets |
| `images/buza_glyphs/` | generated 119×28 glyphs: `BUZA`, `BUZA_diacritics`, `MK2.7`, `ORIGOS`, `SALINA`, `HOKNA`, `KEMA` (+ ×4 previews) |
| `images/mockups/` | splash of every candidate rendered by the real code, portrait and as mounted; `MOCKUPS_splash_all.png` |
| `candidates_UNTESTED/` | 8 patched 2.6.50 images (all with a valid CRC, checked with `bl_patch.py --check`), see below |
| `scripts/bl_patch.py` | patch logo glyphs / geometry, set version, fix CRC; `--check` validates. Refuses anything except stock 2.6.0 |
| `scripts/bl_make_glyphs.py` | renders the 119×28 4-bpp glyphs from a TTF |
| `scripts/bl_emu.py` | Unicorn emulator of the real screen code with an ST7789 model (MADCTL aware) → PNGs |
| `scripts/bl_extract_all.py` | dumps all `font_t` fonts and logos of a bootloader |
| `scripts/bl_funcmap.py` + `scripts/names_mini-2.6.0.csv` | function discovery + annotated listing; the hand names live in the CSV |
| `scripts/bl_docgen.py` | builds `functions.csv` and the string xref table |
| `scripts/bl_xref.py` | literal-pool cross-references of strings and data |
| `work/bins/` | stock bootloaders: mini, mk4, xl, ix 2.6.0, indx_head v303 |
| `work/disasm/` | objdump, strings, calls and xrefs for all four printers |
| `BOOTLOADER_LOGO_first_pass.md` | first-pass report: memory map, the app's `bootloader_update` path, glyph format |
| `LANDSCAPE.md` | landscape prototype 2.6.51: patched bytes, hook, strategy choice, emulator evidence, risks, hardware test plan, recovery, zword verdict |
| `LANDSCAPE_MAP.md` / `LANDSCAPE_MAP_immediates.md` | every portrait dependency (MADCTL, windows, clip, centres, per-screen coordinates with address/bytes/encoding) / raw capstone sweep |
| `decomp/` | zword 0.2.4 pseudocode of 30 LCD/UI functions + `main` (`INDEX.md`), names substituted from `functions.csv` |
| `images/landscape_proto/` | prototype screens as seen on the MK2.7 mount (`ALL.png`, `BEFORE_AFTER.png`, `REPORT.txt`, `*_ref_as_mounted.png` = portrait REF) |
| `scripts/bl_landscape.py` + `scripts/landscape_hook.S` | builds the landscape prototype (MADCTL, 2 branches, hook blob, version, CRC; band table and x offset as options) |
| `scripts/bl_emu_land.py` | REF-vs-DUT checker: all screens + real `main()` from reset (MMIO model), stream/window/bounds/trace checks, contact sheet |
| `scripts/bl_geom_map.py`, `scripts/bl_zword_decomp.py` | geometry-immediate sweep (capstone); zword driver (isolated scratch install, no MCP setup) |
| `work/landscape/` | REF binary (chosen logo, version 2.6.51), hook listing, negative-control run, intermediate runs |

### Candidates (all version 2.6.50, UNTESTED)
| File | Glyphs 0/1/2/3 | Note |
|---|---|---|
| `…-BUZA_diacritics_MK2.7_g3-SALINA_UNTESTED.bin` | ORIGINAL / BŮŽA / MK2.7 / ŠALINA | **CHOSEN** |
| `…-BUZA_diacritics_MK2.7_g3-HOKNA_UNTESTED.bin`, `…-KEMA_…` | same, other glyph 3 | alternatives |
| `…-BUZA_MK2.7_g3-SALINA/HOKNA/KEMA_UNTESTED.bin` | ORIGINAL / BUZA (no diacritics) / MK2.7 / … | alternatives |
| `…-ORIGOS_BUZA_diacritics_MK2.7_g3-SALINA_UNTESTED.bin` | ORIGOS / BŮŽA / MK2.7 / ŠALINA | alternative |
| `…-variantB_rotated_BUZA_diacritics_MK2.7_UNTESTED_NOT_RECOMMENDED.bin` | rotated glyphs, `font_t` 28×119 | **do not use**, see below |

Glyph 3 and glyph 4 (`XL`) are not drawn on the MINI. Glyph 3 only takes the spare bytes.

---

## Landscape assessment

> **Superseded (2026-12-25):** see `LANDSCAPE.md`. The window choke point makes option (c)'s result possible with a 188-B hook instead of ~150 immediates.

The bootloader programs **MADCTL 0xC0** (portrait, turned 180°) and lays every screen out for a 240×320 portrait panel. On Bůža,
which is mounted landscape (the app uses MADCTL 0xA0), all bootloader screens read sideways (`images/screens/*_as_mounted_*`).

| Option | What changes | What breaks | Effort | Risk |
|---|---|---|---|---|
| **(a) Pre-rotated logo glyphs only** (variant B) | `font_t` id 4 geometry 119×28 → 28×119 (bpr 14), glyph bytes rotated, CRC. Data only | Glyph **positions are immediates in `draw_splash`** (16,91 / 16,110 / 105,110) and cannot move without code. The rotated cells land where the portrait words were, overlap the progress bar and the version line, and `ORIGINAL` is cut off. Text, bar and all other screens stay sideways | done (the bin exists) | low (data only), but the result is ugly |
| **(b) Rotated glyph fonts for all text** | rotate fonts 1–3 too, and make `draw_string` step in y instead of x, which is code in `0x08009064`/`0x08008E80` | Wrapping in `text_extent` counts columns of a 240-wide screen, buttons and rects keep portrait coordinates, every screen needs re-layout | high (code patches in 5–8 functions + data) | **high**: code patches without source |
| **(c) Fully landscape: MADCTL patch + constants** | in main `movs r3,#0xC0` → `#0xA0` (1 byte). `lcd_clear` window 239/319 → 319/239. Clip bounds in `lcd_fill_rect`. Then **~150 coordinate immediates** in the UI functions (`0x080087AC…0x08009CF4`, `0x0800BD3C`, `0x0800BD6A`), 13 of them > 255 (Thumb-2 `movw`/modified-immediate encodings, not all values encodable in place) | Everything below y = 240 is off-screen until re-laid-out: buttons at y≈275–301, website line, countdown. Text wrap width (≈220 px) would fit, but line positions must move. Progress bar x16 w206 y148 is fine in landscape after moving it. Error texts wrap at ~18–20 chars by hand (strings contain `\n`) and would look narrow but valid | 2–4 days of careful binary patching plus emulator checks of every screen (`bl_emu.py` can render with any MADCTL) | **medium–high**: one wrong instruction can crash `draw_splash`, which runs on every boot before `jump_to_app`. CRC is valid, so the preboot does not fall back → printer stuck until SWD |

**Recommendation:** stay portrait and patch the logo data only. Of the landscape options only (c) gives a proper result, and it
is the one change in this project that can stop the printer from booting. If it is ever done: one screen at a time, every
screen emulated in both views, SWD backup, and an ST-Link on the bench.

**Why variant B is NOT_RECOMMENDED:** see `images/mockups/variantB_*`. The rotated words keep the portrait anchor points,
`MK2.7` collides with the bar and `Bootloader 2.6.50`, `ORIGINAL` is clipped to "OI", and the rest of the screen is still sideways.
Fixing that needs code (option c), so the data-only advantage disappears.

---

## MK4 / XL / iX comparison (all 2.6.0)

| | MINI | MK4 / XL / iX |
|---|---|---|
| Display | ST7789V 240×320 on SPI2 | ILI9488 480×320 (extra cmd 0xF7 "adjust control 3", 0xE0 MADCTL) |
| MADCTL | **0xC0** portrait | **0xE0** landscape (MY\|MX\|MV), so the layout is natively landscape |
| Logo font id 4 | **5 glyphs 119×28**: ORIGINAL, PRUSA, MINI, i3 MK4, XL | **2 glyphs 156×25**: ORIGINAL, PRUSA (model name not a glyph) |
| Text fonts | 9×16, 12×21, 11×18 (4 bpp, ASCII) | the same three fonts (only the offsets differ) |
| Error texts | wrapped for ~18–20 columns | wrapped for a 480-px line ("USB drive not connected!\nPlease insert a USB drive with…") |
| Error code prefix | `126` | XL `176`, iX `166`, MK4 computed at run time (MK4/MK3.9/MK3.5 share it) |
| Update path | BBF, SHA-256, ECDSA secp256k1, same warning/IGNORE logic, same state-machine shape | the same, **identical public key** |
| Code layout | main 7.5 KB, same libraries | almost the same function order (shared code base, compiled per printer) |

What is reusable:
- the tools (`bl_extract_all.py`, `bl_funcmap.py`, `bl_xref.py`) work on all four. `bl_patch.py` is pinned to the MINI sha256 on purpose.
- the knowledge that Prusa's source has landscape layouts. Binaries are not reusable: the MK4 bootloader drives a different controller, other pins and the xBuddy board, and its 480-wide coordinates do not fit 320×240.
- `indx_head v303` (8 KB) is the INDX tool-head bootloader, without a display. It does not matter here.

---

## Tool note: zword (github.com/sai2fast/zword)

What it is: a Rust reverse-engineering engine (CLI `zword` + MCP server `zword-mcp`, Apache-2.0). It finds functions,
cross-references and strings, and decompiles to C. It claims better pseudocode than Ghidra and much higher speed. Since 0.2.3 it
reads **raw Cortex-M flash** (`zword firmware select bootloader.bin --arch cortex-m --base 0x08000000`) and follows relocated
vector tables (VTOR), pointer tables and computed calls. That fits this image: two vector tables at 0x0 and 0x4000, and diskio and
curve function-pointer tables.

Assessment: inspected from the README, CLI reference and tests only. **Not run.** (Update 2026-12-25: run from the release tarball in scratch,
without `setup`; verdict in `LANDSCAPE.md` §8: a good reading aid, not a substitute for capstone + emulation.) Its quick start runs `zword-mcp setup`, which
edits the MCP client configs, and that needs the owner's approval. A source build needs Rust ≥ 1.98. Compared with what was used here:
- **objdump/capstone** (used) give exact instructions and full control, but no data flow. Naming 300 functions took manual reading.
- **Ghidra** would add decompilation and struct recovery, with a heavy JVM and a project per binary.
- **zword** promises the same decompilation in seconds, with answers an agent can cite. It can import our names as CSV (`interop-import`), and `libsig` could name newlib/HAL functions automatically.

Verdict: worth a try in a scratch dir (prebuilt archive or `cargo install --locked`, with `--store` in `~/.hermes/cache/scratch`,
**without** running `setup`) for the open points in `DISASSEMBLY.md` §11: the state-machine edges and the knob decode. It is not needed for the logo patch.

---

## Recommended plan for the owner

1. **Build option, off by default.** In the Bůža tree, not in the reference trees, add a CMake cache variable
   `BUZA_BOOTLOADER_BIN` (FILEPATH, empty = stock) and `BUZA_BOOTLOADER_VERSION` (e.g. `2.6.50`). In `src/resources/CMakeLists.txt`
   (`if(BOOTLOADER_UPDATE)`, lines 139–152) use them instead of `bootloader_dir/bootloader.bin` and the dependency version string.
   - At configure time, fail if the bytes at file offset `0x1FFFA` do not equal the given version, or if `bl_patch.py --check` fails.
   - With the option empty, the build must be byte-identical to today (prove it with `flash_used.py`/`sym_diff.py` = 0 B and an identical `.bbf`).
   - The app then embeds our tarball and digest and requires 2.6.50.
2. **Before the first test, an SWD backup with the ST-Link** of the test MINI: full 1 MB internal flash, read twice, sha256 compared
   (`references/swd-debugging.md`, `flash-xflash-swd.md`). Keep the stock `bootloader.bin` (sha256 `e0ce69d2…`) next to it.
3. **Expected behaviour** after flashing the `.bbf` built with the option:
   - the app finds the installed bootloader 2.6.0 < 2.6.50 and installs it from the bbf (sectors 1–4 only; sector 0/preboot is left alone because its CRC matches), then resets
   - from then on the boot splash shows ORIGINAL / **BŮŽA** / **MK2.7** (portrait, as before) and `Bootloader 2.6.50`
   - the progress bar, update screens, signature warning and USB update all behave as stock
   - stock Prusa firmware requires 2.6.0, so it keeps 2.6.50. A future Prusa bootloader with a higher version would replace it with the stock logo. That is harmless.
4. **Recovery:**
   - Bad CRC (e.g. an interrupted write): the preboot jumps to the app, and the app reinstalls the bootloader from the bbf. No action needed.
   - Back to stock: the app never downgrades. Either build with a re-versioned stock image (stock bytes, version 2.6.51), or flash the stock `bootloader.bin` to `0x08000000` over SWD.
   - Bootloader valid but hanging, which a data-only patch should not cause: SWD only. Flash the stock `bootloader.bin` at `0x08000000` (sectors 0–4), or restore the backup.
   - In short: test on the board with the ST-Link attached first. Pepík Cajzl tested his bootloader on the only printer he had, and has had a very quiet hobby since.
5. **What was verified:** CRC and version of every candidate, emulated rendering of every screen and of every candidate's splash
   with the real code, and the app's update path from source. **Not verified:** real hardware, the build option (not implemented), and the timing of the install on the printer.

## CHOSEN splash (owner, 2026-12-25)
Variant C: ORIGINAL in Helvetica Neue Roman 16 px (grey), BŮŽA + MK2.7 in Helvetica Neue Bold 26 px (cap 19 px, same baseline), glyph 3 = ŠALINA.
File: `candidates_UNTESTED/bootloader-mini-2.6.50-HN_ORIGINAL-Roman16_BUZA-MK2.7-Bold26_g3-SALINA_CHOSEN_UNTESTED.bin` (CRC OK, version 2.6.50). Glyphs: `images/buza_glyphs_hn_Roman/`, mockup: `images/mockups_hn/Roman_01_*`.
The earlier Liberation-Sans (Arial clone, squeezed) candidates are superseded - never use them.
Fonts: licensed Helvetica Neue in work/fonts (gitignored, never commit).

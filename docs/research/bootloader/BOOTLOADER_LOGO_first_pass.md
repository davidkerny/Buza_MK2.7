# Bootloader splash logo: "ORIGINAL PRUSA MINI" -> "BŮŽA MK2.7"

Status: research only. Nothing was flashed and the firmware tree was not changed.
Bootloader studied: `bootloader-mini-2.6.0`, the one that FW 9.2.0 (rot90) embeds.

**Result: it can be done, and the risk is low.** The splash is not a picture. It is drawn from a 4-bpp "logo font" in the bootloader's internal flash. Changing it takes three edits: glyph bytes, one CRC32 and the version bytes. No code changes. There is no signature on the bootloader. Our own firmware can install the patched bootloader over USB with Prusa's existing `bootloader_update` path, so no ST-Link is needed. The ST-Link is only the fallback.

Files: `docs/design/bootloader/` holds extracted images, simulations, `bl_logo_tool.py` (extract / patch / CRC) and `mockup.py` (renders the splash).

---

## 1. Binary and memory map

| | |
|---|---|
| File | `fw_9.2.0_rot90/.dependencies/bootloader-mini-2.6.0/bootloader.bin` (same in `fw_8.0.2/.dependencies`) |
| Source | `utils/bootstrap.py`: `'bootloader-mini': version 2.6.0`, URL `…/bootloader-mini-2.6.0-3F576FB7-DF99-4877-AB20-BF3CA45AD1FC.zip` |
| Size / sha256 | 131 069 B (0x1FFFD) / `e0ce69d2c10542bda0a4f05f1b273e21d74f280f8ef7108885d22b12a7300a0a` |
| Format | Raw image of flash `0x08000000`. Not encrypted, no compression, no PNG or QOI |

| Flash | File offset | Content |
|---|---|---|
| `0x08000000` sector 0 (16 KB) | 0x0000–0x030F, rest 0 | **Preboot**. Vectors: SP 0x20020000, reset 0x080001D1 |
| `0x08004000` sectors 1–4 (16+16+16+64 KB) | 0x4000– | **Bootloader**. Vectors: SP 0x20020000, reset 0x0800E489. Code ends at about 0x12EDF, then rodata |
| | 0x13AEC–0x15BBC | **Logo font** (see §3) |
| | 0x15BBC–0x1D17C | three ASCII fonts 9x16, 12x21, 11x18 (4 bpp, chars 0x20–0x7F) |
| | 0x1D17C–0x1D1BC | 4× `font_t` descriptors |
| `0x0801FFF4` | 0x1FFF4 | **CRC32** (LE) = 0x9392ACC7 |
| `0x0801FFFA` | 0x1FFFA | **version** `02 06 00` (= 2.6.0). `BOOTLOADER_VERSION_ADDRESS` in `src/common/shared_config.h` and `src/bootloader/bootloader.cpp` |
| `0x08020000` sector 5 | — | firmware descriptor. App vectors at `0x08020200` (`src/device/stm32f4/linker/stm32f407vg_boot.ld`: `FLASH_ORIGIN = 0x08020200; FLASH_LENGTH = 895K`) |

Sector sizes are `{16384,16384,16384,16384,65536}` (`include/bootloader/bootloader.hpp`). The bootloader region is 128 KB.

## 2. Can the app replace the bootloader? Yes, this is stock behaviour

Code: `src/bootloader/bootloader_update.cpp`, `src/buddy/main.cpp:256/563`, `src/resources/CMakeLists.txt:137-159`, `cmake/Utilities.cmake:127-135`.

- **Build.** `BOOTLOADER_UPDATE=YES` is set for MINI with `BOOTLOADER=YES` (`ProjectOptions.cmake:1227`).
  - `bootloader.bin` from the dependency dir is packed into `bootloader-tarball.tar`.
  - The tar goes into the `.bbf` as TLV `BOOTLOADER_TARBALL` (11) with `BOOTLOADER_TARBALL_DIGEST` (12, SHA-256).
  - The same SHA-256 is objcopied into the app section `.bootloader_tarball_digest`.
  - Verified: `build_920rot_v2/mini_release_boot/firmware.bbf` contains the stock bootloader at bbf offset 0x179C43.
- **Required version** comes from the dependency *version string* `2.6.0` (regex → `required_bootloader_version.hpp.in`). It is not read from the bin.
- **Runtime** (early boot, `bootloader_update()`):
  - `needs_update() = !data_exchange::is_bootloader_valid() || installed(0x0801FFFA) < required` (major, minor, patch tuple compare).
  - If true: bootstrap `/system/res/bootloader.bin` from the USB bbf into xflash littlefs. The SHA-256 of the extracted tar must equal the digest compiled into the app (`src/resources/bootstrap.cpp:338`).
  - Then erase and program sectors 1–4 byte by byte, and reset.
- **Sector 0 (preboot)** is reflashed only if `preboot_needs_update()`, i.e. bootloader invalid or < 2.0.1, **and** the CRC of sector 0 differs from the file. A logo patch never touches sector 0, so the preboot is never rewritten.
- **No Prusa signature or hash is checked on the bootloader.** The only check is the SHA-256 against the digest *our own build* puts into the app. A build with a patched `bootloader.bin` is therefore self-consistent.
- **Versions.** The app never *downgrades*, and it does not reflash when the versions are equal. Two consequences:
  - The patched bootloader must carry a **higher** version than the one our firmware requires, and the build must require that version. Otherwise nothing happens.
  - Stock Prusa FW (requires 2.6.0) will leave our patched 2.6.x+ in place. A future Prusa bootloader with a higher version would overwrite it with the stock logo, which is harmless.

## 3. Graphics inside the bootloader (all candidates enumerated)

Searches:
- No `\x89PNG`, `qoif`, `GIF8`, `BM`, `IEND` anywhere.
- No `ORIGINAL`/`PRUSA`/`MINI` strings. The only readable strings are error texts, `Bootloader %d.%d.%d` and similar.
- No xflash file paths, so **the splash is not loaded from xflash resources**.

A 1 KB entropy map shows code at 0x4000–0x12EDF, and low-entropy 0x00/0xFF-heavy data at 0x13AEC–0x1D17C. That data region is fully covered by the four fonts below, with no gaps.

`font_t` table @ 0x1D17C, packed 16 B: `u8 w, u8 h, u8 bpr, u32 flags, u32 ptr, u8 first, u8 last`. Fonts are looked up by id through a table at `0x0801311C + 6*id` (getter `0x0800861C`).

| id | Offset (file) | Size | Format | Content |
|---|---|---|---|---|
| 4 | 0x13AEC–0x15BBC (8 400 B) | 5 glyphs × 119×28 | 4 bpp grey, high nibble = left pixel, 60 B/row | **logo**. glyph 0 `ORIGINAL`, 1 `PRUSA`, 2 `MINI`, 3 `i3 MK4`, 4 `XL` |
| 3 | 0x15BBC–0x179BC | 96 × 9×16 | 4 bpp, bpr 5 | ASCII font (version line) |
| 2 | 0x179BC–0x1A8FC | 96 × 12×21 | 4 bpp, bpr 6 | ASCII font |
| 1 | 0x1A8FC–0x1D17C | 96 × 11×18 | 4 bpp, bpr 6 | ASCII font (error screens) |

There are no 1 bpp or RLE bitmaps or icons elsewhere. The progress bar is drawn from rectangles. The fonts are ASCII only, so the bootloader *text* cannot show ů/ž. The logo can, because its glyphs are bitmaps.

Each word is its own glyph. "ORIGINAL" (glyph 0) is a separate image, and so is "MINI" (glyph 2). The bootloader is shared code: MINI uses glyphs 0–2, and glyphs 3–4 belong to other printers.

**Splash routine `0x080090DE`** (disassembled with `arm-none-eabi-objdump -b binary -m arm -M force-thumb --adjust-vma=0x08000000`):
- `font = get_font(4)`, then `draw_char(font, glyph, x, y, fg, bg)` via `0x08008E80`, in this order:
  1. glyph **2 `MINI`** at (105,110), fg literal @0x91C0 = `0x001B65F8` (orange #F8651B)
  2. glyph **0 `ORIGINAL`** at (16,91), fg literal @0x91C4 = `0x00808080` (grey)
  3. glyph **1 `PRUSA`** at (16,110), fg `0x00FFFFFF` (white). The cell is opaque, so it covers x 105–134 of `MINI`: only `MINI` columns 30–118 stay visible
- After that: the progress bar, and `Bootloader x.y.z` in font 3 at y=165, centred.
- Coordinates are in the 240×320 portrait panel frame. The glyph drawer is generic: bpp = `bpr*8/w`, and it uses w/h from `font_t`.

The simulation in `splash_original_sim_portrait_x2.png` reproduces the real "ORIGINAL / PRUSA **MINI**" splash, which confirms the analysis.

**Glyphs to replace for "BŮŽA MK2.7":**
- **glyph 1** (white, full 119×28): `BŮŽA`.
- **glyph 2** (orange, usable cols 30–118 only): `MK2.7`.
- Glyph 0 `ORIGINAL` can stay, or be blanked or replaced.
- Glyphs 3 and 4 are irrelevant on the MINI.
- With diacritics inside 28 px the caps shrink to about 20 px. See `splash_buza_A_sim_*.png`.

Images in `docs/design/bootloader/`:
- `logo_glyph{0..4}.png` (1:1), `logo_glyph*_x4.png`, `logo_all_glyphs_x4.png`
- `font_{9x16,12x21,11x18}_sheet_x2.png`
- `splash_original_sim_{portrait,as_mounted}_x2.png`
- `splash_buza_A_sim_{portrait,as_mounted}_x2.png`
- `buza_A_glyph{1,2}.png` (ready-to-use 119×28 glyphs)

"as_mounted" is rotated by 90°. The direction still has to be confirmed on the printer.

## 4. Integrity checks

1. **Preboot → bootloader: CRC32.** Disassembly of `0x08000224`:
   - It enables the hardware CRC, writes `bootloader_valid=0` to RAM 0x20000003, and feeds words `0x08004000..0x0801FFF3` (with RBIT, output inverted, which is standard zlib CRC32).
   - It compares the result with `*(u32*)0x0801FFF4`.
   - Equal: jump to `0x08004000` (the bootloader).
   - Not equal: **jump straight to the app at `0x08020200`**. The app then sees `bootloader_valid=false` and reflashes the bootloader from xflash, so a corrupt bootloader heals itself.
   - Verified: `zlib.crc32(bin[0x4000:0x1FFF4]) == 0x9392ACC7 ==` stored value.
2. **Bootloader: no self-signature.** Only the CRC above. The glyph bytes are covered by it, and `bl_logo_tool.py patch` recomputes it.
3. **Bootloader → app/bbf.** The bootloader verifies the bbf signature with Prusa's key ("Firmware signature verification failed! Only official signed firmware can be flashed."). This is unchanged by a logo patch.
   - Bůža boards already run unsigned bbf, which means the MINI appendix is broken.
   - A broken appendix also means SWD is usable for recovery.
4. **App → bootloader.**
   - The app checks the version, the `bootloader_valid` flag and the tar SHA-256 against its own build-time digest.
   - It does **not** check a hash of the installed bootloader before updating.
   - Sector 0 is compared by CRC and skipped if identical.

## 5. Risk and recovery

| Failure | Effect | Recovery |
|---|---|---|
| Power loss while sectors 1–4 are rewritten | Bad bootloader CRC → preboot boots the app directly → the app reflashes the bootloader | automatic |
| Patched glyph data ugly or wrong | Ugly splash only, because the code is unchanged | ship a build with a fixed bin and a higher patch version, or SWD |
| Bad bootloader that still passes CRC (only if *code* were patched) | Hang before the app = brick | ST-Link on the Buddy SWD header: write the stock `bootloader.bin` at 0x08000000 (pyOCD/st-flash) |
| Sector 0 (preboot) damaged | Hard brick | SWD only. A logo patch never touches it: byte-identical sector 0 → CRC skip, version ≥ 2.0.1 |
| App bbf reflashed with stock Prusa FW | Patched bootloader stays (installed ≥ required) | none needed |

The data-only patch leaves code, vectors and sector 0 identical. Verified with `cmp`: a test patch changes only 0x1419C–0x14E5E plus the CRC at 0x1FFF4–7 and the version at 0x1FFFC.

Before the first try, back up the 128 KB over SWD anyway: `pyocd commander … savemem 0x08000000 0x20000 bl_backup.bin`, read twice and compare the sha256.

## 6. Recommended plan (safest path)

1. **Artwork.** Finalise glyph 1 (`BŮŽA`, white) and glyph 2 (`MK2.7`, orange, cols 30–118 only), optionally glyph 0, as 119×28 greyscale PNGs. 4 bpp means 16 grey levels.
   - Draft generator: `mockup.py` (uses LiberationSans-Bold).
   - *About 1 h.*
2. **Patch the bin.**
   ```
   PY="env -u PYTHONPATH -u PYTHONHOME ~/Projects/Buza_MK2.7_work/fw_8.0.3/.venv/bin/python"
   $PY bl_logo_tool.py patch bootloader.bin bootloader-buza.bin --glyph 1=g1.png --glyph 2=g2.png --version 2.6.50
   $PY bl_logo_tool.py extract bootloader-buza.bin /tmp/chk   # CRC OK + visual check
   ```
   - Use a patch number Prusa is unlikely to use (2.6.50). A real Prusa 2.6.x below that will not override it; 2.7.0 would.
   - A sample made from the stock bin is at `~/.hermes/cache/scratch/bl/bootloader-buza-2.6.1-UNTESTED.bin` (sha256 `388de6ac…4a50`). It is **not tested on hardware**.
   - *Done (tool exists).*
3. **Firmware build hook** (later, as its own patch; ground rule: off by default):
   - Add a CMake cache option such as `BUZA_BOOTLOADER_BIN` (path) plus `BUZA_BOOTLOADER_VERSION`.
   - `src/resources/CMakeLists.txt:139-152` uses them instead of the dependency dir and the version when they are set.
   - Prove that the build with the option OFF is byte-identical.
   - Keep the patched bin in the Buza repo, together with the tool and the source PNGs.
   - *1–2 h.*
4. **Test on the printer** with the ST-Link connected and the 128 KB backup taken:
   - Flash the bbf from USB.
   - Expected on first boot: "updating bootloader" progress, a reset, then the new splash, and `Bootloader 2.6.50` in Settings → Version info.
   - Then power-cycle twice.
   - *30 min.*
5. **Optional variant B (landscape logo, still data-only)**:
   - Change logo `font_t` to w=28, h=119, bpr=14. 1 666 B per glyph fits in 1 680. Store rotated text.
   - Glyph 1 then occupies x16–43, y110–228 and glyph 2 x105–132, y110–228. They become two vertical columns that read as two horizontal lines in the landscape mount.
   - Glyph 0 must be blanked, because glyph 1 overdraws it.
   - The progress bar and the bootloader texts stay sideways. Rotating them needs code patches, which bring real brick risk and are not recommended.
   - *+2–3 h.*

Total effort for variant A: **about half a day**, including the printer test.

## Commands used (reproducible)

```
sha256sum .dependencies/bootloader-mini-2.6.0/bootloader.bin
python3: zlib.crc32(d[0x4000:0x1FFF4]) -> 0x9392acc7 == d[0x1FFF4:0x1FFF8]
.dependencies/gcc-arm-none-eabi-13.3.1/bin/arm-none-eabi-objdump -D -b binary -m arm -M force-thumb \
    --adjust-vma=0x08000000 --start-address=0x08000188 --stop-address=0x08000310 bootloader.bin   # preboot
...same with --start-address=0x08004000 --stop-address=0x08013000                                  # splash @0x080090DE
$PY docs/design/bootloader/bl_logo_tool.py extract bootloader.bin docs/design/bootloader
$PY docs/design/bootloader/mockup.py bootloader.bin
```

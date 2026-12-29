# Landscape bootloader for the Bůža MK2.7: prototype 2.6.51 (CODE PATCH, UNTESTED ON HARDWARE)

Status: **works on a real printer since 2026-12-29** (ST-Link, sectors 1–4; screens and error messages in landscape). When this was written: emulator only, `Buza_MK2.7_work/fw_9.2.0_rot90` was not changed.
This is the first **code** patch of the bootloader in this project. A CRC-valid bootloader that crashes cannot be healed by the preboot or the app:
**test only with an ST-Link attached and an SWD backup taken** (section 6).

File: `candidates_UNTESTED/bootloader-mini-2.6.51-LANDSCAPE_PROTOTYPE_HN_ORIGINAL-Roman16_BUZA-MK2.7-Bold26_g3-SALINA_UNTESTED_CODE_PATCH.bin`
(131 069 B, version 2.6.51, CRC32 `0x640A5380` OK, sha256 `67ad07a60437d952769af958c1b7044e095925a148a5ac189f1ada2df1ddcbe6`).
Base: the owner's CHOSEN splash (Helvetica Neue: ORIGINAL Roman 16, BŮŽA + MK2.7 Bold 26, g3 ŠALINA), unchanged glyph bytes.
Screens: `images/landscape_proto/ALL.png` (all 28 screens + 4 real-`main()` boots), `BEFORE_AFTER.png`, per-screen PNGs, `REPORT.txt`.

## 1. Result in one paragraph

All bootloader drawing passes through one window pair, `lcd_caset` → `lcd_raset` (5 callers, `LANDSCAPE_MAP.md` §1). With the app's MADCTL
**0xA0** (MV|MY) the panel's logical frame is 320×240 and windows are still filled row by row, so glyphs, rects and the bar need **no rotation**
and the Helvetica Neue logo glyphs work as they are (no re-render). The patch only moves windows: x + 40 (centres the 240-wide layout) and
y − shift(y0) from a 3-entry band table that squeezes the 264-row warning/error layouts into 240 rows. Code change: **9 bytes in place +
188 bytes of new code in unused flash**. No layout immediate, no screen function, no state-machine code is touched.

## 2. What was patched (relative to the CHOSEN 2.6.50 logo candidate; that one is logo data only vs stock)

| Address | Before | After | Meaning |
|---|---|---|---|
| 0x0800A45C | `c0` (`movs r3,#0xC0`) | `a0` (`movs r3,#0xA0`) | MADCTL: portrait MY\|MX → landscape MV\|MY, the value the Bůža rot90 app uses |
| 0x0800870C | `07 b5 03 0a` (`push {r0-r2,lr}; lsrs r3,r0,#8`) | `15 f0 7e bc` (`b.w 0x0801E00C`) | `lcd_caset` → `caset_hook`: store x0,x1, send nothing |
| 0x08008734 | `07 b5 03 0a` | `15 f0 6e bc` (`b.w 0x0801E014`) | `lcd_raset` → `raset_hook`: compute window, send CASET + RASET |
| 0x0801E000–0x0801E0BB | `00` × 188 | hook blob (tag `BUZA-LAND1`, code, literals, band table) | source `scripts/landscape_hook.S`, listing `work/landscape/hook.lst` |
| 0x0801FFF4 | CRC `0x5B95F318` | `0x640A5380` | zlib CRC32 of [0x08004000, 0x0801FFF4) |
| 0x0801FFFC | `32` (2.6.50) | `33` (2.6.51) | version patch byte |

The rest of the old `lcd_caset`/`lcd_raset` bodies stays in place, unreachable. Built by `scripts/bl_landscape.py` (assembles the hook with
`arm-none-eabi-gcc`, checks every original byte and that the hook area is zero, refuses anything but stock 2.6.0 or a logo-only derivative).

### The hook (Thumb-2, `scripts/landscape_hook.S`)
```
caset_hook:  STASH = {x0, x1}; return                         ; 4-B scratch at RAM 0x20010000
raset_hook:  x0,x1 = STASH; y0,y1 = args (uxth)
             if (x0,x1,y0,y1) == (0,239,0,319):  window = (0,319, 0,239)   ; lcd_clear: same 76 800 px
             else: x += 40; h = y1 - y0
                   shift = band(y0)  [y0 >= 320 -> 0]                       ; table walk always ends at 0xFFFF
                   y0' = max(0, y0 - shift); y1' = y0' + h; clamp both to 239
             lcd_cmd(0x2A, x0',x1'); lcd_cmd(0x2B, y0',y1')                 ; same command order as stock
bands (u16 y_min, u16 shift):  (0,37) header/text/logo/bar/status   (215,48) website line   (270,65) buttons
```
The band table is data: retuning the layout is a table edit (`bl_landscape.py --bands 0:37,215:48,270:65 --xoff 40`), not new code.

Resulting landscape rows: header 4–21, rule 32, text 38–163 (7 lines max, error 11), website 172–207, button rect 214–234 (window 210–239);
splash logo 54–100, bar 111–122, version/status 128–158. Splash sits a little above centre (the bands are shared by all screens, by design).

## 3. Why the chosen strategy (evidence)

| Option | Cost | Verdict |
|---|---|---|
| (i) MADCTL + re-layout every screen | ~150 immediates in 14 functions, 2 window + 4 clip constants; T1 `movs #imm8` cannot take x > 255 so a real 320-wide layout needs code relocation (`LANDSCAPE_MAP.md` §4) | most work, most crash risk |
| **(ii) transform in the window choke point** | 9 B in place + 188 B hook; 5 callers, no other path to the panel, no glyph rotation needed (row-major fill survives MV) | **chosen**: smallest change, layouts untouched, every screen drawn by unchanged code |
| (iii) hybrid | (ii) + e.g. widen the error text box (`mov.w fp,#0xDC` → `#0x12C` is encodable) | possible later if the owner wants 300-px text lines; not needed for a readable result |

Free space: [0x0801DF74, 0x0801FFF4) is zero padding after the `.data` initialiser (8 320 B). A scan of all literal words finds no reference into it
except the preboot's CRC pointer and the version read (`0x0801FFF4`, `0x0801FFFA`). It is inside the CRC range and inside sector 4, which the
app's `bootloader_update` writes as part of the 128-KB image anyway.

## 4. Emulator verification (`scripts/bl_emu_land.py`, Unicorn; REF = CHOSEN logo re-versioned to 2.6.51, DUT = prototype)

`images/landscape_proto/REPORT.txt`: **32/32 checks OK, 0 failing.**

- **Screens (28):** splash + verifying app, USB verifying bbf, flashing %, erasing, signature warning, hash warning, all 16 error texts
  `#12600–#12615`, DON'T PANIC, new firmware, plus bar 0→100 %, countdown, warning knob loop (40 delay ticks), new-firmware variant with countdown ticks.
  For each: the RAMWR pixel byte stream is **byte-identical** to REF, the LCD command sequence is identical, every DUT window equals the
  band-mapped REF window, no pixel falls outside the 320×240 panel, **no RAMWR overflows its window**, `lcd_send_linebuf` ≤ 7 680 B,
  no write by the renderer outside the line buffer/stack, no stray RAM write between `.bss` end and the stack except the 4-B stash, no flash write
  (flash mapped read-only). Max stack depth in screen calls 800 B.
- **Real `main()` from `Reset_Handler`** with a small MMIO model (RCC/PWR ready bits, SPI/I2C/RNG flags, OTG reset bits, bit-band aliases, a ticking `uwTick`,
  OTP lock byte = locked as on a production board): four scenarios — app with valid hash (+ `uECC_verify` stubbed to "valid"): splash → USB wait (5 s) →
  `verify_app_in_flash` with bar → `jump_to_app` reached; same app without the stub: `Error! #12608` + RESET; blank app: `Error! #12612`; update flag 0xAA
  without USB: identical REF/DUT path to `jump_to_app` (the flag branch was not entered in the emulator; cause not traced, M).
  In all four the **basic-block trace outside the window functions (1.4 M blocks), all peripheral writes and the pixel stream are identical** to REF.
  Max stack depth 2 964 B below 0x20020000.
- **Negative control:** the same harness on a hook with no y shift (`--bands 0:0`) fails 22 of 28 screens with "RAMWR wrapped" (windows clamped at row 239);
  a wrong expected band table fails the window-mapping check. The checks bite.

Not exercised in the emulator: the USB mass-storage path (enumeration, FatFs, reading a real `.bbf`), SHA/ECDSA over a file and internal-flash
programming. Those code bytes are identical to stock; they reach the panel only through the screen functions tested above.

## 5. Why it should be safe, and what is left (confidence)

Safe by construction (H): only `lcd_caset`/`lcd_raset` and the MADCTL byte change; the hook touches r0–r3/r12 like any AAPCS callee, saves r3–r7/lr,
keeps SP 8-byte aligned, uses 24 + 16 B of stack, loops at most 4 times, and cannot index outside its table (y0 ≥ 320 skips the walk). A bad
coordinate can only produce a wrong-looking window on the panel, never a memory fault: the line buffer and all rendering are unchanged code.

Remaining risks:
1. **Panel orientation on the real board (M-H).** The emulator's ST7789 model follows the datasheet and the "as mounted" view assumes what the app proves on
   the printer: MADCTL 0xA0 reads upright on the Bůža mount. If the picture came out mirrored or upside down it would still boot; fix = one byte
   (0x60 = 0xA0 turned 180°, 0x20/0xE0 = mirrored variants), no other change.
2. **The 4-B stash at RAM 0x20010000 (M-H).** It lies 52 KB above `.bss` end (heap start 0x20003064) and 64 KB below the stack top. No write to
   [0x20003064, 0x20018000) other than the stash happened in any run (so neither `sprintf` nor the screens use the heap), and the stash is live only between
   a caset and its raset (no allocation or LCD use from an ISR in between). The untested USB/FatFs path would need > 52 KB of heap to collide.
3. **Untested hardware timing/SPI (L risk).** One extra `lcd_cmd` frame per window is moved, not added (CASET now goes out just before RASET instead
   of just after the previous call); the panel sees the same command order.
4. **Layout cosmetics.** Error 11 (7 lines) leaves 8 px to the website line; the splash sits 54 px from the top and 81 px from the bottom.
   Data-only retune of the band table if the owner prefers.
5. **Version policy.** 2.6.51 > 2.6.0, so stock Prusa firmware keeps it; the app never downgrades (README §Recovery).

## 6. Hardware test plan (steps 1–3 done 2026-12-29, error screens checked)

1. ST-Link on SWD, printer powered from its PSU. **Full 1 MB internal-flash backup, read twice, compare sha256** (`references/swd-debugging.md`,
   `flash-xflash-swd.md` of the skill). Keep the stock `bootloader.bin` (sha256 `e0ce69d2…`) and the backup next to each other.
2. First flash **over SWD, sectors 1–4 only**: write `bin[0x4000:]` to `0x08004000` (preboot sector 0 untouched; it can differ from the stock file, see `TESTING_buzaR4b2_alpha.md` step 1), verify, reset.
3. Expect: landscape splash `ORIGINAL / BŮŽA MK2.7`, bar, `Bootloader 2.6.51`, then the app boots as before (the app sees 2.6.51 ≥ its required 2.6.0 and leaves it).
   If the screen is blank or frozen: SWD recovery (step 6).
4. Drive the screens on the printer: (a) USB stick with a newer `.bbf` + update flag from the app → `New firmware` FLASH/SKIP with countdown, turn the knob,
   check both buttons highlight and SKIP works; (b) an unsigned Bůža `.bbf` → orange signature warning, IGNORE/CANCEL with the knob, CANCEL; (c) start the
   update, let it flash, check `Flashing firmware... NN%`; (d) error screen, e.g. update flag set with no USB stick → `#12602`, RESET.
5. Only after that ship it in a `.bbf` behind the planned `BUZA_BOOTLOADER_BIN`/`BUZA_BOOTLOADER_VERSION` option (README plan, off by default).
6. **Recovery:** flash the stock `bootloader.bin` (or the backup) to `0x08000000` over SWD. Bad CRC (interrupted write) still self-heals: the preboot
   boots the app and the app reinstalls its embedded bootloader.

Pepík Cajzl rotated his tram's destination board by turning the tram around; the hook does the cheaper thing and turns only the window.

## 7. Reproduce
```sh
cd docs/research/bootloader
python3 scripts/bl_landscape.py candidates_UNTESTED/bootloader-mini-2.6.50-HN_ORIGINAL-Roman16_BUZA-MK2.7-Bold26_g3-SALINA_CHOSEN_UNTESTED.bin OUT.bin \
        --version 2.6.51 --listing hook.lst            # needs arm-none-eabi-gcc/objcopy/nm
python3 scripts/bl_patch.py --check OUT.bin
VENV=~/.hermes/cache/scratch/blvenv/bin/python          # unicorn + pillow + capstone
env -u PYTHONPATH -u PYTHONHOME $VENV scripts/bl_emu_land.py work/landscape/ref_chosen_portrait_v2.6.51.bin OUT.bin images/landscape_proto   # ~6 min
```
`work/landscape/ref_chosen_portrait_v2.6.51.bin` = the CHOSEN logo file with only the version set to 2.6.51 and the CRC fixed (so the version
line draws the same pixels in REF and DUT).

## 8. Tool note: zword 0.2.4 (did it help?)

Installed from the release tarball (sha256 checked) into `~/.hermes/cache/scratch/zword`, state and store there too (`ZWORD_STATE_DIR`, `--store`);
**`zword-mcp setup` was not run**, no MCP or agent config was touched. Driver: `scripts/bl_zword_decomp.py` → `decomp/` (30 functions, `INDEX.md`).
Workflow: `firmware select X.bin --arch cortex-m --base 0x08000000` → `analyze-id` → `decompile-id` → `read-decompilation` (≤ 128 lines a page).

- Helped (M): readable C for the screen functions in seconds; it showed at a glance the inlined/tail-called fill path with the 0xF0/0x140 clip,
  `x = 0x78 − w/2` centring, and in `verify_app_in_flash` the hashed range (`len + 0x1E0` from 0x08020020), the standard SHA-256 IV and the
  `(arg | uECC_ok) ? OK : error 8` rule, which is what made the real-`main()` emulation with a fake app possible.
- Did not help: per-line source addresses mostly point at the function entry (useless for patch sites); Thumb IT blocks are "unsupported"
  (progress_bar, screen_error, main partial); `define-function` accepted the names but call sites still print `sub_<addr>` (the driver substitutes
  them); 109 of our 300 starts were refused. Stack-passed rect structs come out as raw `arm_r13 - 0x38` stores.
- The decision-critical facts (5 caset/raset pairs, nothing between them, the free flash) came from objdump/capstone and the emulator window log.
  Verdict: a good **reading aid**, not a replacement for capstone + emulation when bytes must be exact. Ghidra was not tried (not installed; not
  needed once the choke point was found).

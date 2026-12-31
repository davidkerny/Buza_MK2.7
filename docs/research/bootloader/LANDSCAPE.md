# Landscape bootloader for the Bůža MK2.7: 2.6.51 (CODE PATCH)

Status: the first build **works on a real printer since 2026-12-29** (ST-Link, sectors 1–4; screens and error messages in landscape).
The second build puts the splash where the firmware draws it (section 9). It went into the printer the same day (ST-Link, sectors 1–4, read
back identical) and the owner confirmed the splash on the display; its other screens have been checked only in the emulator.
The third build stops asking about the missing Prusa signature (section 10). **In the printer since the same day** (ST-Link, sectors
1–4, read back identical, the firmware starts). The owner updated the firmware from a USB stick with it: no question, no problem.
The fourth build moves the text and the buttons away from the screen edges (section 11). **In the printer since the same evening**, over the ST-Link (sectors 1–4, read back identical, the firmware starts); its look on the display was not confirmed.
The fifth build uses the full width and shows the long name of the `.bbf` (section 12). **On the board since the same evening** (ST-Link), confirmed by the owner.
The sixth build puts air between the texts of the new-firmware screen (section 13). It started fine on the board (2026-12-30); this very screen was seen in the emulator only.

| Build of 2.6.51 | sha256 | CRC32 | Where |
|---|---|---|---|
| first | `67ad07a60437d952769af958c1b7044e095925a148a5ac189f1ada2df1ddcbe6` | `0x640A5380` | was in the printer before the second one; `candidates_UNTESTED/bootloader-mini-2.6.51-LANDSCAPE_PROTOTYPE_…_UNTESTED_CODE_PATCH.bin` |
| second | `dd3834b560fb82de960e8a04c882ba093d6717be7240e67bcf05705894004da2` | `0xA96D5201` | was in the printer before the third one; not in `candidates_UNTESTED/`, same splash as the third one |
| third | `9f3877a6dfe7fd32f412e41b81bc18ffd80d6497facc9391b799a859418c69b0` | `0xDF69AF65` | was in the printer before the fourth one; not in `candidates_UNTESTED/`, = the fourth one with the bands `0:37,215:48,270:65` and `TEXT_TOP` = 41 |
| fourth | `c50853521ee22f342ec4f347ecad6190421103b12650e3c6367aa32bde36c9a4` | `0x6E33C100` | was on the board before the fifth one; its sources are not kept, = section 7 with the scripts from before section 12 |
| fifth | `e32355810ff816f6fa2b64e065db1056626fac2fe407b856bb0db5c654c315cc` | `0x3177EC82` | **on the board**; built with the scripts from before section 13 |
| sixth | `221e022a87cd08499594213f2a794f43790d96626bd2f91c408ca1a5e7ec2a5e` | `0x34DA404F` | emulator, start-up on the board 2026-12-30; section 7 builds it bit for bit |

All six carry the same version number (owner's decision), so tell them apart by the sha256. The app installs a bootloader only when its version is
**higher** (`needs_update()`), so a `.bbf` never swaps one build for another: SWD only.

This is the first **code** patch of the bootloader in this project. A CRC-valid bootloader that crashes cannot be healed by the preboot or the app:
**test only with an ST-Link attached and an SWD backup taken** (section 6).

Base of the first build: the owner's CHOSEN splash (Helvetica Neue: ORIGINAL Roman 16, BŮŽA + MK2.7 Bold 26, g3 ŠALINA), unchanged glyph bytes.
Screens of the first build: `images/landscape_proto/ALL.png` (all 28 screens + 4 real-`main()` boots), `BEFORE_AFTER.png`, per-screen PNGs, `REPORT.txt`.

## 1. Result in one paragraph

All bootloader drawing passes through one window pair, `lcd_caset` → `lcd_raset` (5 callers, `LANDSCAPE_MAP.md` §1). With the app's MADCTL
**0xA0** (MV|MY) the panel's logical frame is 320×240 and windows are still filled row by row, so glyphs, rects and the bar need **no rotation**
and the logo glyphs need no turning. The patch only moves windows: x + 40 (centres the 240-wide layout) and
y − shift(y0) from a 3-entry band table that squeezes the 264-row warning/error layouts into 240 rows; the splash has its own places (section 9).
Code change: **13 bytes in place + 288 bytes of new code in unused flash** (9 + 272 in the second build, 9 + 188 in the first).
In the state machine one call is changed (third build, section 10), in the screen functions four numbers (fourth build, section 11).

Sections 2 and 3 describe the first four builds; what the fifth and the sixth one add is in sections 12 and 13.

## 2. What was patched (relative to the CHOSEN 2.6.50 logo candidate; that one is logo data only vs stock)

| Address | Before | After | Meaning |
|---|---|---|---|
| 0x0800A45C | `c0` (`movs r3,#0xC0`) | `a0` (`movs r3,#0xA0`) | MADCTL: portrait MY\|MX → landscape MV\|MY, the value the Bůža rot90 app uses |
| 0x0800870C | `07 b5 03 0a` (`push {r0-r2,lr}; lsrs r3,r0,#8`) | `15 f0 7e bc` (`b.w 0x0801E00C`) | `lcd_caset` → `caset_hook`: store x0,x1, send nothing |
| 0x08008734 | `07 b5 03 0a` | `15 f0 6e bc` (`b.w 0x0801E014`) | `lcd_raset` → `raset_hook`: compute window, send CASET + RASET |
| 0x0800B4E0 | `fd f7 a6 fe` (`bl screen_warning_ignore_cancel`) | `12 f0 f9 fd` (`bl 0x0801E0D6`) | since the third build: → `warning_hook`, section 10 |
| 0x08009270, 0x080094AC, 0x08009B40 | `29` (`movs rN,#41`) | `2c` (44) | since the fourth build: header row of the warning, the errors, DON'T PANIC |
| 0x0800980E | `29` | `34` (52) | since the fourth build: first text row of the new-firmware screen |
| 0x0801E000–0x0801E11F | `00` × 288 | hook blob (tag `BUZA-LAND1`, code, literals, logo and band tables) | source `scripts/landscape_hook.S`; `work/landscape/hook.lst` lists the first build (188 B) |
| 0x08013AEC–0x08014E9B | CHOSEN glyphs 0–2 | firmware logo | since the second build, `images/buza_glyphs_fw/` |
| 0x0801FFF4 | CRC `0x5B95F318` | `0x6E33C100` (third build `0xDF69AF65`, second `0xA96D5201`, first `0x640A5380`) | zlib CRC32 of [0x08004000, 0x0801FFF4) |
| 0x0801FFFC | `32` (2.6.50) | `33` (2.6.51) | version patch byte |

The rest of the old `lcd_caset`/`lcd_raset` bodies stays in place, unreachable. Built by `scripts/bl_landscape.py` (assembles the hook with
`arm-none-eabi-gcc`, checks every original byte and that the hook area is zero, refuses anything but stock 2.6.0 or a logo-only derivative).

### The hook (Thumb-2, `scripts/landscape_hook.S`)
```
caset_hook:  STASH = {x0, x1}; return                         ; 6-B scratch at RAM 0x20010000: x0, x1, splash mode
raset_hook:  x0,x1 = STASH; y0,y1 = args (uxth)
             if (x0,x1,y0,y1) == (0,239,0,319):  window = (0,319, 0,239); mode = 0    ; lcd_clear: same 76 800 px
             elif the window is 119 x 28:        window = its row in the logo table; mode = 1   ; only the logo font has this size
             elif mode:                          x += 41, y stays                     ; bar, version and status line of the splash
             else: x += 40; h = y1 - y0
                   shift = band(y0)  [y0 >= 320 -> 0]                       ; table walk always ends at 0xFFFF
                   y0' = max(0, y0 - shift); y1' = y0' + h; clamp both to 239
             lcd_cmd(0x2A, x0',x1'); lcd_cmd(0x2B, y0',y1')                 ; same command order as stock
bands (u16 y_min, u16 shift):  (0,36) header/text/bar/status   (215,55) website line   (270,73) buttons
```
The band table is data: retuning the layout is a table edit (`bl_landscape.py --bands 0:36,215:55,270:73 --xoff 40`), not new code.

Resulting landscape rows (fourth build): header 8–25, rule 33, text 39–164 (7 lines max, error 11), website 165–200, buttons 202–231, new-firmware text from 16
(third build: header 4–21, rule 32, text 38–163, website 172–207, buttons 210–239, new-firmware text from 4);
splash logo 70–109, bar 148–159, version from 165, status line from 180 (first build: 54–100, 111–122, 128, 143: all by the bands).

## 3. Why the chosen strategy (evidence)

| Option | Cost | Verdict |
|---|---|---|
| (i) MADCTL + re-layout every screen | ~150 immediates in 14 functions, 2 window + 4 clip constants; T1 `movs #imm8` cannot take x > 255 so a real 320-wide layout needs code relocation (`LANDSCAPE_MAP.md` §4) | most work, most crash risk |
| **(ii) transform in the window choke point** | 9 B in place + 188 B hook; 5 callers, no other path to the panel, no glyph rotation needed (row-major fill survives MV) | **chosen**: smallest change, layouts untouched, every screen drawn by unchanged code |
| (iii) hybrid | (ii) + e.g. widen the error text box (`mov.w fp,#0xDC` → `#0x12C` is encodable) | possible later if the owner wants 300-px text lines; not needed for a readable result |

Free space: [0x0801DF74, 0x0801FFF4) is zero padding after the `.data` initialiser (8 320 B). A scan of all literal words finds no reference into it
except the preboot's CRC pointer and the version read (`0x0801FFF4`, `0x0801FFFA`). It is inside the CRC range and inside sector 4, which the
app's `bootloader_update` writes as part of the 128-KB image anyway.

## 4. Emulator verification of the first build (`scripts/bl_emu_land.py`, Unicorn; REF = CHOSEN logo re-versioned to 2.6.51, DUT = prototype)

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
2. **The 6-B stash at RAM 0x20010000 (M-H).** It lies 52 KB above `.bss` end (heap start 0x20003064) and 64 KB below the stack top. No write to
   [0x20003064, 0x20018000) other than the stash happened in any run (so neither `sprintf` nor the screens use the heap). x0 and x1 are live only between
   a caset and its raset (no allocation or LCD use from an ISR in between), the splash mode from the logo to the next `lcd_clear`: were it
   overwritten, lines would land in the wrong rows, nothing worse. The untested USB/FatFs path would need > 52 KB of heap to collide.
3. **Untested hardware timing/SPI (L risk).** One extra `lcd_cmd` frame per window is moved, not added (CASET now goes out just before RASET instead
   of just after the previous call); the panel sees the same command order.
4. **Layout cosmetics.** Error 11 (7 lines) leaves no empty row before the website line since the fourth build (8 before). Data-only retune of the band table if the owner prefers.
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
python3 scripts/bl_fw_logo.py FW/src/gui/res/png/prusa_mini_logo_153x40.png images/buza_glyphs_fw    # again after every change of the firmware logo
G=images/buza_glyphs_fw
python3 scripts/bl_patch.py work/bins/bootloader-mini-2.6.0/bootloader.bin REF.bin --version 2.6.51 \
        --glyph 0=$G/g0_ORIGINAL_119x28.png --glyph 1=$G/g1_BUZA_119x28.png --glyph 2=$G/g2_MK2.7_119x28.png \
        --glyph 3=images/buza_glyphs_hn_Roman/g3_SALINA_119x28.png
python3 scripts/bl_landscape.py REF.bin OUT.bin --version 2.6.51 --listing hook.lst    # needs arm-none-eabi-gcc/objcopy/nm (built with 13.3.1)
python3 scripts/bl_patch.py --check OUT.bin
python3 scripts/bl_emu_land.py REF.bin OUT.bin OUTDIR    # unicorn + pillow; --only screens|main|update|files = four parts, they can run side by side
```
REF is portrait with the same glyphs and version, so REF and DUT must draw the same pixels. The scripts build the sixth build only; for the first
one take the file in `candidates_UNTESTED/` (its sources: commit `41e330e`), its REF is `work/landscape/ref_chosen_portrait_v2.6.51.bin`.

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

## 9. Splash like the firmware (second build, 2026-12-29)

The first build drew its own logo 12 rows above the firmware's one and the bar 37 rows higher, so at every start the picture jumped like a šalina over
a bad point. Now the glyphs are cut out of the firmware's logo PNG and the hook puts them, the bar and the text line where `screen_splash.cpp` draws
them: logo at (83,70), bar at (57,148), text from row 165. All the geometry is in `scripts/bl_fw_logo.py`; the builder and the checker read it there.

**Emulator, 32/32 OK** (28 screens + 4 real `main()` boots, the checks of section 4). New in the checker: it expects the splash windows of
`bl_fw_logo.py`, starts with 0xFF in the stash (RAM is random after power-on) and demands that `main()` begins with the full clear. Negative
controls: a logo cell one row lower fails the 6 splash screens; a hook that does not leave the splash mode fails the other 22.
Splash → error → splash → warning → verifying → new firmware → flashing → erase → splash on one running emulator draws every screen as when it is alone.

**Pixels against the firmware splash** (RGB565, firmware side computed from its logo and drawing code, bar at 50 %):

| Area | Differ | Why |
|---|---|---|
| bar 206×12 | **0** of 2 472 | the same colours and corners |
| logo 153×40 | 2 113 of 6 120, by at most 24 of 255 | no pixel is out of place, only shades: |
| – MK2.7 | 785 | bootloader orange `#F8651B`, the PNG has `#FE6200` |
| – ORIGINAL | 714 | one grey ink with 16 levels, the PNG edges are slightly green |
| – box around ORIGINAL | 612 | the PNG has a barely visible (11,17,0) box; one ink cannot be green, so it comes out dark grey, brownish in the last rows |
| – BŮŽA | 2 | 16 levels |
| the rest, without the text row | **0** | the text differs by content: `Bootloader 2.6.51` / firmware version |

**Other screens against the first build:** both warnings, all 16 errors, DON'T PANIC and new firmware are identical pixel for pixel. Verifying, flashing,
erasing and the countdown are drawn on the splash, so they moved with it: the bar and the text by (+1, +37), otherwise the same pixels.

**Owner, 2026-12-29, on the printer: the splash fits the firmware's one.** Not verified: the update and error screens of this build on a real display. The firmware resets the panel and clears the screen
before its splash, so expect a short black blink between the two pictures even when they match. The bar ends at 101–103 px of 206 by the code
(firmware starts at 103), not measured. Section 4's list of what the emulator does not exercise (USB, FatFs, flash programming) still holds.

## 10. No signature warning (third build, 2026-12-29)

Our bbf files carry no Prusa signature, so the bootloader asked `Firmware signature verification failed!` IGNORE / CANCEL at every update. The owner
decided to drop the question. State S8 now calls `warning_hook` (12 bytes of code): code 6 (signature) returns 1, the same value as a press on
IGNORE, so the update goes on along the path every Bůža build has used so far; any other code jumps to the original screen.

| bbf | Before | Third build |
|---|---|---|
| undamaged, without Prusa's signature | warning #12606 | flashes without a question |
| damaged (SHA-256 differs) | warning #12607 | the same warning, the old firmware stays until IGNORE |
| unsigned, appendix intact | error #12606 | the same error, nothing erased |

What it costs: the printer no longer tells you that a bbf is not from Prusa. **Any undamaged bbf for the MINI goes in silently**, a stranger's too.
Prusa's own bbf was silent before as well. The bootloader still computes the signature and passes the honest result to the app.

**Emulator, 36/36 OK:** the 32 checks as before plus four whole updates: real `main()` from reset with a bbf in memory instead of a USB stick, through
erase, programming and the boot check to `jump_to_app`, flash compared byte for byte; the flashing screen equals the one of a signed bbf. Negative
control: a hook that lets code 7 through instead of 6 fails both the unsigned and the damaged case.

**On the printer (2026-12-29):** written over the ST-Link, 60 bytes differ from the second build, preboot and firmware unchanged, the firmware starts
without a fault. The owner then installed buzaR4b3-200 from a real USB stick: it went in without a question. Not verified on the printer: a damaged bbf (emulator only).

Pepík Cajzl used to ask every passenger in the šalina for a signed ticket. Now he only checks that the ticket is not torn.

## 11. Margins (fourth build, 2026-12-29)

The owner's remark: FLASH / SKIP sat on the very bottom edge and the text began at the very top. The 264 rows of the error screens have to fit into
240, so the free rows were only moved where they are seen: the band table takes more from the gaps above the website line and the buttons, and four
`movs rN,#41` in the screen functions put the first text row lower.

| | Third build | Fourth build |
|---|---|---|
| free rows under the buttons | 0 | 8 |
| free rows above the header (warnings, errors, DON'T PANIC) | 4 | 8 |
| free rows above the text of the new-firmware screen (FLASH / SKIP) | 4 | 16 |

11 bytes differ from the third build, 4 of them are the CRC. **Emulator, 36/36 OK**; the checker takes the new rows from `bl_landscape.py` and expects every
window exactly there. Negative control: the new-firmware text one row off fails both new-firmware screens.

**On the printer (2026-12-29):** written over the ST-Link, exactly those 11 bytes changed, preboot and firmware unchanged, the firmware starts without a fault.
Not verified: the look on a real display.

Pepík Cajzl still parks with the bumper touching the wall.

## 12. Full width and the long file name (fifth build, 2026-12-29)

The owner's remark: `File name: BUZA_M...` says nothing about the version, and the texts use only the middle 220 px of 320.

| | Fourth build | Fifth build |
|---|---|---|
| text, header line | x 50–269, 20 letters | x 10–309, 27 letters |
| pair of buttons / single button | 100 / 220 px | 140 / 240 px (240 = limit of the 7 680-B line buffer at 16 rows) |
| new firmware | `File name: BUZA_M...` | the whole long name without `.bbf`, up to 3 lines, broken at `_` or a space |
| website | 2 lines | 1 line |
| errors #12606, #12607, #12614 | **end of the message missing** (Prusa's bug, stock too) | whole message |

**Why the end was missing:** `draw_string` stops the whole text when a line fills its box; a line of exactly 20 letters does. The hook gives it a box one letter wider.

**Long name:** Prusa's FatFs is built without long names, it knows only `BUZA_M~1.BBF`. The entries with the long name are in the directory and
`bbf_find_newest` walks over them, so the hook collects them on the way. Checks: order of the parts, checksum against the 8.3 name; otherwise the 8.3 name is shown.
Letters outside ASCII come out as `?` (not in the font).

**Code:** `scripts/landscape_text.c` (new, C) + entries in `landscape_hook.S`; hook 1 057 B, free flash behind it about 7 KB. All sites are in `BRANCHES` and `PLAIN` of
`bl_landscape.py`; the builder refuses other original bytes and variables in the hook. New scratch RAM: 524 B at 0x20010010, next to the 6-B stash.
Prusa breaks messages by hand; the hook reads a single `\n` as a space, `\n\n` as a new line, `-\n` as a joined word.

**Emulator, 0 failing** (40 screens, 4 real `main()` boots, 4 whole updates, 11 sticks). The checker changed: splash screens must still be pixel-identical to REF,
text screens must carry the same words, stay inside the margins and give the same knob answer after the same time. New part `files`: a FAT16 stick in memory
read by the real FatFs code (two versions, erased and orphaned long names, 255 letters, directory over several sectors), same file and result as REF.
Negative controls: a box one letter narrower fails 3 sticks, no checksum fails 1.

**On the board (2026-12-29):** written over the ST-Link, read back identical, preboot and firmware unchanged, no fault. The owner: the text uses the whole display.

The owner installed buzaR4b6 from a real stick with it: the whole name of the .bbf was on the display.

Not verified: a damaged bbf.

## 13. Air on the new-firmware screen (sixth build, 2026-12-30)

Written to the board over the ST-Link on 2026-12-30 (read back identical, start and the restart after an error are fine), then replaced by 2.6.50 for the update test. The new-firmware screen itself: **emulator only**.

The owner's wish: what, version and file name as three separate groups, not squeezed.

| | Fifth build | Sixth build |
|---|---|---|
| gaps between the three groups | none | 9 px and 9 px |
| name on three lines | no gaps | no gaps either, 5 lines fill the 90 px |
| a name broken at `_` | `_` stays at the end of the line | `_` gives way to the new line, like a space |

- Text rows from y 52, at most to y 142, the bar starts at 148 (layout coordinates; 16 to 106 and 112 on the display). Four lines and two gaps fill the 90 px exactly.
- `Firmware available.` (the same or an older version) goes the same way and looks the same.
- A name without `_` and spaces breaks after 27 letters, as before.
- Code: `draw_new_firmware()` in `landscape_text.c`, called for the text box at y 52, which no other screen uses. The format string did not change.
  Hook 1 209 B (was 1 057). Against the fifth build only the hook, the branches into it and the CRC differ; preboot the same.

**Emulator, 0 failing:** 40 screens, 4 `main()` boots, 4 whole updates, 15 sticks (new: a short long name, two lines, spaces, no underscore). New check `gap_errors`: both gaps
equal, 9 px or 0, all rows inside 52..142. Negative control: the second gap 1 px smaller fails all 14 sticks that draw the screen.
Before any change the scripts gave the fifth build byte for byte.

Pepík Cajzl still writes his address on one line, together with the stamp.

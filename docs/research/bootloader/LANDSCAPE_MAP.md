# Landscape map: every portrait dependency of the MINI bootloader 2.6.0

Binary: stock `bootloader-mini-2.6.0` (sha256 `e0ce69d2…0a0a`). Addresses are flash addresses (file offset = addr − 0x08000000).
Sources: capstone sweep (`scripts/bl_geom_map.py`, full table in `LANDSCAPE_MAP_immediates.md`, 286 rows), zword pseudocode (`decomp/`),
and the window log of every emulated screen (`scripts/bl_emu_land.py`, which records each CASET/RASET/RAMWR).
Confidence: **H** = read in the code *and* seen in the emulator window log; **M** = read in the code only.

Encodings: **T1** = 16-bit `movs/cmp Rd,#imm8` (0..255 only), **T2** = 32-bit modified immediate (`mov.w/cmp.w/rsb.w`; 0..255, or an 8-bit
pattern shifted, e.g. 0x140, 0x12C), **T3** = `movw Rd,#imm16` (any 0..65535). A layout value that has to grow past 255 cannot be
patched in place in a T1 slot; this matters for option (i) below.

## 1. The one choke point (H)

Every pixel goes out through the same three steps: `lcd_caset(x0,x1)` 0x0800870C, **immediately** followed by `lcd_raset(y0,y1)` 0x08008734,
then `lcd_cmd(0x2C RAMWR, …)` and `lcd_send_linebuf(n)` 0x0800CB2C from the 7 680-B line buffer 0x20001240. There are exactly **5 caller pairs**:

| Caller | caset / raset call | What it draws |
|---|---|---|
| `lcd_clear` 0x0800875C | 0x0800877A / 0x08008784 | full screen 0..239 × 0..319, 20 × 7 680 B |
| `lcd_fill_rect` 0x080087AC | 0x0800888E / 0x08008898 | every solid rect (also reached by tail call from `clear_status_area`, `draw_header_rule`, `screen_status_text`) |
| `draw_rounded_rect_aa` 0x08008902 | 0x08008B26 / 0x08008B34 | progress bar, buttons |
| `draw_glyph` 0x08008E80 | 0x0800900A / 0x08009018 | every character and logo glyph (RAMWR carries the cell) |
| `draw_pixel` 0x0800BC5C | 0x0800BC7A / 0x0800BC82 | **dead code**: no caller, no pointer to it (caset(x,1) — would be a bug if used) |

No other LCD command sits between a caset and its raset (checked in the listing). The window is filled **row by row** in the logical frame,
whatever MADCTL says: with MV set (0xA0) the logical frame becomes 320×240 and a row-major glyph cell is still a row-major glyph cell.
**So landscape needs no pixel rotation anywhere, only a different window.** (The brief assumed glyph pixel order must rotate; it does not.)

## 2. Global portrait constants

| What | Address | Bytes | Instruction | Enc | Note | Conf |
|---|---|---|---|---|---|---|
| MADCTL value | 0x0800A45C | `c0 23` | `movs r3,#0xC0` | T1 | MY\|MX portrait. Only MADCTL write in the image (other `movs r0,#0x36` at 0x08004E1A is NVIC IRQ 54) | H |
| full-screen window x1 | 0x08008776 | `ef 21` | `movs r1,#0xEF` (239) | T1 | `lcd_clear` caset(0,239) | H |
| full-screen window y1 | 0x0800877E | `40 f2 3f 11` | `movw r1,#0x13F` (319) | T3 | `lcd_clear` raset(0,319) | H |
| full-screen size | 0x08008792 / 0x08008794 | `14 24` / `4f f4 f0 50` | `movs r4,#20` / `mov.w r0,#0x1E00` | T1/T2 | 20 chunks × 7 680 B = 240×320×2. Area only: identical for 320×240 | H |
| clip rect 240×320 | 0x080087E2 / 0x080087E4 | `f0 22` / `4f f4 a0 73` | `movs r2,#0xF0` / `mov.w r3,#0x140` | T1/T2 | `lcd_fill_rect` → `rect_clip` against {0,0,240,320} | H |
| clip 239 / 320 | 0x0800893E / 0x08008948 | `ef 2b` / `ba f5 a0 7f` | `cmp r3,#0xEF` / `cmp.w sl,#0x140` | T1/T2 | `draw_rounded_rect_aa` bounds | M |
| clip 239 / 320 | 0x0800BC62 / 0x0800BC6A | `ef 28` / `b4 f5 a0 7f` | `cmp r0,#0xEF` / `cmp.w r4,#0x140` | T1/T2 | dead `draw_pixel` | M |
| status rect width 240 | 0x080088E6, 0x080095CC | `f0 21`, `f0 23` | `movs r1/r3,#0xF0` | T1 | `clear_status_area`, `screen_status_text` (x0 y180 w240) | H |
| x centre 120 | 0x08009190, 0x080095F0, 0x0800965C, 0x080096B2, 0x080096EE | `c3 f1 78 03` … | `rsb.w rX,rX,#0x78` | T2 | `x = 120 − width/2`: version line, status line, status+value | H |
| line-buffer chunk 7 680 | 0x08008768 (`cmp #3840` px), 0x08008844/48, 0x080088AC | | `mov.w/cmp.w #0x1E00` | T2 | chunking by **area**; no width/height assumption (max cell = glyph 119×28 = 3 332 px < 3 840) | H |

Not geometry (look alike): `movs r0,#0x78` at 0x0800A446/0x0800A456 = **120 ms** delays of the LCD init; `0x12C` at 0x080098DC and `0x12D` at
0x08009C16 = timeouts/counters (M).

## 3. Per screen (portrait coordinates as coded; window rows from the emulator)

Format: value — address `bytes` encoding. Rows actually drawn (y0..y1) come from the emulator window log of the stock binary.

### 3.1 Splash (every boot) — `draw_splash` 0x080090DE, `progress_bar` 0x08008B6C (H)
- logo glyph 2 (MINI / MK2.7) x105 — 0x080090FE `69 23` T1; y110 — 0x080090FA `4f f0 6e 08` T2 (`mov.w r8,#0x6E`, reused for glyph 1)
- glyph 0 (ORIGINAL) x16 — 0x0800911C `4f f0 10 09` T2 (`mov.w sb,#0x10`, reused for glyph 1); y91 — 0x08009120 `5b 23` T1
- glyph 1 (PRUSA / BŮŽA) x16, y110 — same registers
- version line `Bootloader %d.%d.%d` (font 3): x = 120 − w/2 — 0x08009190 `c3 f1 78 03` T2; y165 — 0x08009198 `a5 23` T1; h20 — 0x0800919E `14 23` T1
- progress bar: x16 — 0x08008B90 `10 23`, y148 — 0x08008B96 `94 23`, w206 — 0x08008B9C `ce 23`, h12 — 0x08008BA2 `0c 23`, r6 — 0x08008BAA (all T1);
  animation copy x16 0x08008C2A `4f f0 10 02`, y148 0x08008C32 `4f f0 94 02` (T2), clamp 206 0x08008C28 `ce 2a`, 207 0x08008C48 `cf 22` (T1)
- rows drawn: 91–118, 110–137, 148–159, 165–180 (version)

### 3.2 Status line: verifying app / USB verifying bbf / flashing % / erasing (H)
- `screen_status_text` 0x080095A8: clear rect x0 y180 — 0x080095C8 `4f f0 b4 0a` T2, w240 — 0x080095CC `f0 23` T1; text x = 120 − w/2 — 0x080095F0 T2
- `draw_status_with_value` 0x08009620 (`%3ds` countdown 0x0800971C, `%3d%%` 0x08009AE4): y180 — 0x08009666 `b4 22`, 0x080096BA `b4 23`, 0x080096DA `b4 23` (T1);
  centring 120 at 0x0800965C, 0x080096B2, 0x080096EE (T2)
- `clear_status_area` 0x080088D4: y180 — 0x080088DC `b4 21`, w240 — 0x080088E6 `f0 21` (T1)
- strings: `Verifying firmware` 0x0801D3AC, `Flashing firmware...` 0x0801D3BF, `Erasing XFLASH & EEPROM` 0x0801D394 (used from main)
- rows drawn: splash rows + 180–195

### 3.3 Warning (signature / hash) with IGNORE / CANCEL — `screen_warning_ignore_cancel` 0x08009230 (H)
- header `Warning!` / `%s #%s%.2d`: y41 — 0x08009270 `29 23`, h18 — 0x08009276 `12 23` (T1); x10 — 0x08009284 `4f f0 0a 0a`, w220 — 0x08009288 `4f f0 dc 0b` (T2)
- rule: y69 — 0x080092A0 `45 23`, 230 — 0x080092A2 `e6 22` (T1); `draw_header_rule` 0x0800BD3C: x10 0x0800BD3E, y69 0x0800BD44, w220 0x0800BD4A, h1 0x0800BD50 (T1)
- text (`Firmware signature\nverification failed!` 0x0801D224 / hash 0x0801D24C): y75 — 0x080092CE `4b 23`, h150 — 0x080092D4 `96 23` (T1); again in the redraw at 0x0800940C/0x08009412
- website line `draw_website_line` 0x080091D0: x10 — 0x080091FC `0a 23`, y220 — 0x08009202 `dc 23`, h40 — 0x0800920C `28 23` (T1)
- IGNORE: x10 — 0x08009306 `0a 23`, w100 — 0x08009302 `64 25`, h30 — 0x08009304 `1e 24` (T1), y275 — 0x08009308 `40 f2 13 18` (T3 `movw r8,#0x113`)
- CANCEL: x130 — 0x08009334 `82 23` (T1)
- knob-loop redraw: x10 0x0800937E, w100 0x08009388 (T2), h30 0x0800938C (T2), y275 0x08009390 `40 f2 13 1b` (T3), x130 0x080093BE, h30 0x080093C8
- `draw_button` 0x0800BD6A (shared by all buttons): rect y275 — 0x0800BD88 `40 f2 13 13` (T3), h30 — 0x0800BD90 `1e 23`, label y279 — 0x0800BDD0 `40 f2 17 13` (T3), label h22 — 0x0800BDDC `16 23`, char w12 — 0x0800BDB8, radius 8 — 0x0800BDAE
- rows drawn: 41–58, 69, 75–110, 220–255, 275–304

### 3.4 Errors `Error! #126NN` (16 texts) — `screen_error` 0x08009468 (H)
- header: y41 — 0x080094AC `29 23`, h18 — 0x080094B2 `12 23`, x10 — 0x080094C4 `4f f0 0a 0a`, w220 — 0x080094C8 `4f f0 dc 0b`
- rule y69 — 0x080094E2 `45 23`, 230 — 0x080094E4 `e6 22`; text y75 — 0x080094FE `4b 23`, h150 — 0x08009504 `96 23`; table stride 151 — 0x0800951C
- text wrap: box x10 w220 (same registers), drawn by `draw_string` with the box → up to 7 lines (error 11) = rows 75–200
- button (RESET / CONTINUE, one, full width): x10 — 0x0800954A `0a 23`, y275 — 0x08009550 `40 f2 13 13` (T3), w220 — 0x08009558 `dc 23`, h30 — 0x0800955E `1e 23`
- website line as 3.3; rows drawn: 41–58, 69, 75–200 (max), 220–255, 275–304

### 3.5 New firmware: FLASH / SKIP + countdown — `screen_new_firmware` 0x0800974C (H)
- text block `%s\navailable.\nVersion: %s\nFile name: %s`: y41 — 0x0800980E `29 23`, x10 — 0x0800981A `4f f0 0a 0a`, 231 — 0x08009818 `e7 23`, 90 — 0x08009822 `5a 23` (T1/T2)
- bar: x16 — 0x0800983E `10 23`, y148 — 0x08009844 `94 23`, h12 — 0x0800984A `0c 23`, w206 — 0x08009854 `ce 25`; countdown animation 0x08009A48…0x08009A94 (206, 200, 12, y148 `4f f0 94 0a`, x16, 207)
- FLASH / SKIP: h30 0x0800986E / 0x0800987C, y275 — 0x08009874 `40 f2 13 1b` (T3), w100 — 0x08009886, x130 — 0x080098A2 `82 23`; knob loop: x10 0x080098F8, w100 0x0800990E, y275 0x08009912 (T3), h30 0x08009916, x130 0x0800993E
- `Waiting ...` + `%3ds` through `draw_status_with_value` (y180)
- rows drawn: 41–112, 148–159, 180–195, 275–304

### 3.6 DON'T PANIC erase confirm (ERASE / NO) — `screen_dont_panic_erase` 0x08009B1C (H)
- header y41 — 0x08009B40 `29 22`, x10 — 0x08009B46, w220 — 0x08009B4E, h18 — 0x08009B52; rule y69 — 0x08009B6C, 230 — 0x08009B6E; text y75 — 0x08009B88, h150 — 0x08009B92
- ERASE / NO: y275 — 0x08009BAC `40 f2 13 1b` (T3), w100 — 0x08009BB4, h30 — 0x08009BB8, x130 — 0x08009BD8; knob loop 0x08009C2E (x10), 0x08009C32 (h30), 0x08009C36 (y275, T3), 0x08009C3A (w100), 0x08009C70 (x130)
- rows drawn: 41–58, 69, 75–182, 275–304

## 4. Totals and what they imply

- About **150 coordinate immediates** in 14 functions (the raw sweep has 286 rows including sizes, counters and colours), plus 2 full-screen window constants,
  4 clip constants (+2 dead), 3 widths of 240 and 5 centres of 120.
- Values 275 and 279 (buttons) are `movw` (easy to change). Almost everything else is T1 `movs #imm8`: fine for y values (all ≤ 239 in landscape) but **an x value
  above 255 does not fit** — a landscape re-layout that moves buttons or text to x > 255 (e.g. a right-hand button column) needs code moved out of line.
- Vertical extent per screen (portrait rows): splash/status 91–195 (fits 240 as is); warning/error/erase 41–304 (264 rows > 240: needs compressing);
  new firmware 41–304. Width: everything lives in x 0..239 (10..230 for content).

## 5. Options measured against this map

| | (i) MADCTL + re-layout | (ii) central window transform (chosen) | (iii) hybrid |
|---|---|---|---|
| Code bytes changed | ~150 immediates in 14 functions + window/clip constants; some need relocation (x > 255 in T1 slots) | **9 B in place** (MADCTL 1 B, two 4-B `b.w`) + **188 B hook** in unused flash | (ii) + chosen immediates |
| Glyph data | unchanged | unchanged (no rotation needed, §1) | unchanged |
| Screens to re-lay out | all | none (band table, 3 entries) | some |
| Result | true 320-wide layouts | portrait layouts centred (x+40) and vertically compressed by bands | e.g. wider error text box |
| Risk | high (many sites, any typo can crash `draw_splash`) | low-to-medium (one small hook, fully emulated) | medium |

Details, bytes and test evidence of (ii): `LANDSCAPE.md`.

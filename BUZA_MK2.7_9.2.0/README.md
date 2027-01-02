# Bůža MK2.7 – firmware 9.2.0

Prusa MK3 frame + Prusa MINI Buddy board, built on Prusa-Firmware-Buddy **v9.2.0** (MINI build 17496).

## Download

| File | For whom | Tested |
|---|---|---|
| **`BUZA_MK27_9.2.0_buzaR3-200.bbf`** / `-400.bbf` | **everybody: the current release**, landscape | `-200` on a real printer |
| **R8** [`buzaR8` / `buzaR8-400`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR8) | who wants the newest: homing in 3D, Steel sheet menu, hotend fan speed, PID, Bůža Sans font, Filament drying, Bed level map, new GUI | `buzaR8` on a bare board with the display, drying on a printer, `-400` compiled only, no whole print yet |
| R7 [`buzaR7-200` / `-400`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR7) | the last one without the flash savings of R8 | like R8 |
| BETA [`buzaR4b14-200`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b14-beta2) | the older beta of the new GUI | on a bare board with the display, no whole print yet |
| BETA 16 [`buzaR4b16-200`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b16-beta16) | replaced by R5 BETA 1 | emulator only, never on a board |
| `BUZA_MK27_9.2.0_buza3-200.bbf` / `-400.bbf` | portrait display, the last one | compiled only |

X/Y motors 1.8° = no suffix (`-200` up to R7), 0.9° = `-400`. Do not use the old `_TEST` files.

## Flash it

1. Copy the .bbf to a FAT32 USB stick, plug it in, restart the printer.
2. Prusa's bootloader warns that the file is not signed by Prusa → **IGNORE**.
3. Then check:
   - `-400`: Experimental → **Reset steps**, and measure that 100 mm is really 100 mm.
   - Set the **X/Y axis length** of your printer ([how](#axis-length)).
   - Printer Functions → **Crash Detection** off. A value stored by an older firmware wins over our default.
4. The way back: flash an older 9.2.0 build, the settings stay. ⚠ Going back to 6.x may wipe them.

## buzaR4 (beta)

| <img src="../images/buzaR4b14/home.png" width="260" alt="Home"> | <img src="../images/buzaR4b14/file_menu.png" width="260" alt="File menu"> | <img src="../images/buzaR4b14/editor_menu.png" width="260" alt="G-code editor"> |
|---|---|---|

[Download](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b14-beta2). Everything new in 9.2.0:
- **GUI:** completely new, landscape · two home screens · thumbnails everywhere · one look of all dialogs · hold the knob = menu, or the Z axis · scroll bars · no QR codes
- **Super Speedy®:** start 13.5 → 5 s · G-code with its thumbnail 1.3 → 0.3 s · file list in 0.2 s
- **Files:** Properties · Rename · Move · Copy · Delete · folders · sorting
- **G-code editor:** new file · ready-made commands · find · Go to · Undo
- **Preheat:** move, hide, edit a filament · **Experimental:** MK3S filament sensor, StallGuard sensitivity (untested)
- **Printer:** X/Y length 100–600 mm in the menu · BŮŽA logo · **bootloader 2.6.51** in landscape
- **From Prusa:** Printer Functions menu · faster Connect · safer Wi-Fi and USB · a pause near the top of Z no longer resumes lower

Playing with the bootloader needs an [ST-Link backup](TESTING_buzaR4b2_alpha.md) first.

## What is different from Prusa

<details>
<summary>Size, speeds, menus</summary>

- Size 248 × 212 × 210 mm, steps, directions, currents and PINDA for the MK3 mechanics, speeds of the MK3.5. Every value: [`HODNOTY_VERZI.md`](../docs/research/HODNOTY_VERZI.md).
- `-400` has lower limits for all moves (X/Y 150 mm/s, acceleration 1000).
- Crash detection off by default, on an MK3 frame it reports false crashes.
- **Experimental menu** (Settings → Hardware): steps, directions, currents, Z length, X/Y length.
- **Ignore Calibration** (Settings → Hardware, off by default): no calibration wizard.
- G-codes for the MK3.5 print without a question. Prusa Connect still sees a MINI.
- Boards without a serial number work. No QR codes.

</details>

⚠ **Safety:** the checks are Prusa's code and the selftest is not bypassed. The limits are ours since 5.1.2: nozzle 305 °C and bed 125 °C (Prusa 295 and 110), and
thermal protection waits longer (nozzle 60 s instead of 20, bed 60 s instead of 45).

The Wi-Fi module updates itself on the first start, give it a minute.

**Since 9.2.0 the firmware code is vibecoded (written by AI)**, 4.3.1 to 6.6.0 are written by hand. Look for AI mistakes from here on.

## Axis length

The length is the **largest coordinate**, not the travel. A length that is too big = the bed hits the frame.

1. Control → Move Axis: move Y forward by 1 mm until it hits.
2. Set the length 2–3 mm less and leave with **Yes** (No throws it away).
3. In the end G-code of the slicer replace `G1 X241 Y201` with `G27 W0`. The printer then parks 10 mm before the end you set.

<details>
<summary><b>Build it</b></summary>

```
git clone --depth 1 --branch v9.2.0 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch ../patches/rot90/*.patch     # paths relative to this folder
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17496.buzaR8 --version-suffix-short=+17496 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO     # or 400 with +17496.buzaR8-400
```

[`patches/portrait/`](patches/portrait/) (13) is the base, [`patches/rot90/`](patches/rot90/) (189) the landscape GUI on top. Switches to leave functions out: [main README](../README.md). `tools/init.sh` does the first two steps for you.
Never change `9.2.0+17496` in the version, Prusa Connect reads it.

</details>

Warranty: if it breaks, you keep both pieces. Pepík Cajzl kept three.

## Hantec for cajzli

**cajzl** – a Praguer. **šalina** – a tram, he calls it "tramvaj". **štatl** – the centre of Brno, everything else is a suburb.

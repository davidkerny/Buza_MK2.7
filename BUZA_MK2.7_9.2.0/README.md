# Bůža MK2.7 – firmware 9.2.0

Prusa MK3 frame + Prusa MINI Buddy board, built on Prusa-Firmware-Buddy **v9.2.0** (MINI build 17496).

## Download

| File | For whom | Tested |
|---|---|---|
| **`BUZA_MK27_9.2.0_buzaR3-200.bbf`** / `-400.bbf` | **everybody: the current release**, landscape | `-200` on a real printer |
| **BETA** [`BUZA_MK27_9.2.0_buzaR4b10-200_BL2.6.51_BETA.bbf`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b10-beta1) | who wants the new GUI, landscape | on a bare board with the display, no whole print yet |
| `BUZA_MK27_9.2.0_buzaR4b2-200_TEST.bbf` / `-400_TEST.bbf` | nobody, an old test of the new GUI | `-200` on a bare board, `-400` only in the simulator |
| `BUZA_MK27_9.2.0_buza3-200.bbf` / `-400.bbf` | portrait display, the last one | compiled only |

`-200` = X/Y motors 1.8°, `-400` = 0.9°. The beta exists only as `-200` and only in the release.

## Flash it

1. Copy the .bbf to a FAT32 USB stick, plug it in, restart the printer.
2. Prusa's bootloader warns that the file is not signed by Prusa → **IGNORE**.
3. Then check:
   - `-400`: Experimental → **Reset steps**, and measure that 100 mm is really 100 mm.
   - Set the **X/Y axis length** of your printer ([how](#axis-length)).
   - Printer Functions → **Crash Detection** off. A value stored by an older firmware wins over our default.
4. The way back: flash an older 9.2.0 build, the settings stay. ⚠ Going back to 6.x may wipe them.

## buzaR4 (beta)

| <img src="../images/buzaR4b10/home_preview_tile.png" width="260" alt="home_preview_tile"> | <img src="../images/buzaR4b10/home_icons.png" width="260" alt="home_icons"> | <img src="../images/buzaR4b10/preprint.png" width="260" alt="preprint"> |
|---|---|---|
| Home: Preview tile | Home: Icons | Before the print |
| <img src="../images/buzaR4b10/file_list.png" width="260" alt="file_list"> | <img src="../images/buzaR4b10/file_menu.png" width="260" alt="file_menu"> | <img src="../images/buzaR4b10/file_move.png" width="260" alt="file_move"> |
| USB, thumbnails at once | Hold the knob on a file | Moving a file |
| <img src="../images/buzaR4b10/file_properties.png" width="260" alt="file_properties"> | <img src="../images/buzaR4b10/keyboard.png" width="260" alt="keyboard"> | <img src="../images/buzaR4b10/preheat_menu.png" width="260" alt="preheat_menu"> |
| Properties | Rename | Hold the knob on a filament |

- **File manager:** hold the knob on a file or a folder → Properties, Rename, Move to, Delete, Sort by, New folder.
- **Speed**, measured on the board: Home answers in 30 ms, the file list is there in 0.2 s, a G-code with its picture in 0.3 s (was 1.3), start-up in about 5 s (was 13.5).
- **Two home screens:** Preview tile (default) and Icons. Settings → User interface → Home screen.
- **Preheat:** hold the knob on a filament → Info or Edit, Move to top, Reorder, Hide.
- **Bootloader 2.6.51** in landscape. ⚠ It does not ask about unsigned files, not even a stranger's. A damaged file still gets a warning (emulator only).

⚠ Not tried yet: a whole print, bootloader 2.6.51 installed from the bbf, a damaged bbf, `-400`. Known bugs: [release](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b10-beta1).
All changes (Czech): [`docs/ZMENY.md`](../docs/ZMENY.md). Playing with the bootloader: **ST-Link backup first**, [`TESTING_buzaR4b2_alpha.md`](TESTING_buzaR4b2_alpha.md).

## What is different from Prusa

- Size 248 × 212 × 210 mm, steps, directions, currents and PINDA for the MK3 mechanics, speeds of the MK3.5. Every value: [`HODNOTY_VERZI.md`](../docs/research/HODNOTY_VERZI.md).
- `-400` has lower limits for all moves (X/Y 150 mm/s, acceleration 1000).
- Crash detection off by default, on an MK3 frame it reports false crashes.
- **Experimental menu** (Settings → Hardware): steps, directions, currents, Z length, X/Y length.
- **Ignore Calibration** (Settings → Hardware, off by default): no calibration wizard.
- G-codes for the MK3.5 print without a question. Prusa Connect still sees a MINI.
- Boards without a serial number work. No QR codes.

⚠ **Safety:** the checks are Prusa's code and the selftest is not bypassed. The limits are ours since 5.1.2: nozzle 305 °C and bed 125 °C (Prusa 295 and 110), and
thermal protection waits longer (nozzle 60 s instead of 20, bed 60 s instead of 45).

From Prusa 9.2.0: Printer Functions menu, faster Connect, safer Wi-Fi and USB, a pause near the top of Z no longer resumes lower.
The Wi-Fi module updates itself on the first start, give it a minute.

**Since 9.2.0 the firmware code is vibecoded (written by AI)**, 4.3.1 to 6.6.0 are written by hand. Look for AI mistakes from here on.

## Axis length

The length is the **largest coordinate**, not the travel. A length that is too big = the bed hits the frame.

1. Control → Move Axis: move Y forward by 1 mm until it hits.
2. Set the length 2–3 mm less and leave with **Yes** (No throws it away).
3. In the end G-code of the slicer replace `G1 X241 Y201` with `G27 W0`. The printer then parks 10 mm before the end you set.

## Build it

```
git clone --depth 1 --branch v9.2.0 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch ../patches/rot90/*.patch     # paths relative to this folder
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO     # or 400
```

[`patches/portrait/`](patches/portrait/) (13) is the base, [`patches/rot90/`](patches/rot90/) (94) the landscape GUI on top. `tools/init.sh` does the first two steps for you.
Never change `9.2.0+17496` in the version, Prusa Connect reads it.

Warranty: if it breaks, you keep both pieces. Pepík Cajzl kept three.

## Hantec for cajzli

**cajzl** – a Praguer. **šalina** – a tram, he calls it "tramvaj". **štatl** – the centre of Brno, everything else is a suburb.

# Buza MK2.7 Upgrade

Prusa MINI Buddy board in an older Prusa MK2/MK3 frame.

## 🚀 Start here

| What | Where |
|---|---|
| **Firmware** (current release) | [`BUZA_MK2.7_9.2.0/`](BUZA_MK2.7_9.2.0/): `BUZA_MK27_9.2.0_buzaR3-200.bbf` for 1.8° X/Y motors, `-400.bbf` for 0.9° |
| **Slicer** | [PrusaSlicer bundle v3.7](PrusaSlicer_config_bundle_buza_MK2.7_v3.7.ini): File → Import → Import Config Bundle |
| How to flash, what to check after | [README of 9.2.0](BUZA_MK2.7_9.2.0/README.md#flash-it) |
| Printed parts | Printables: [MK2.7 for MK2.x](https://www.printables.com/model/65788-buza-mk27-upgrade-for-mk2x), [MK3b for MK3S](https://www.printables.com/model/65785-buza-mk3b-upgrade-for-mk3s) |

⚠ Firmware older than 4.4 in the board: flash [Prusa's 4.4](https://help.prusa3d.com/downloads/mini-2?versions=all) first (it brings bootloader 2.0), only then ours.

## 🆕 New

- **BETA [`buzaR4b10`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b10-beta1):** new landscape GUI, file manager on the printer, thumbnails at once, bootloader 2.6.51.
  ⚠ Tested on a bare board with the display, **no whole print yet**. `-200` motors only. The way back: flash buzaR3, the settings stay.
- **Landscape only from buzaR4.** Portrait ended with `buza3`.
- All changes, newest first (Czech): [`docs/ZMENY.md`](docs/ZMENY.md).

| <img src="images/buzaR4b10/home_preview_tile.png" width="260" alt="home_preview_tile"> | <img src="images/buzaR4b10/home_icons.png" width="260" alt="home_icons"> | <img src="images/buzaR4b10/preprint.png" width="260" alt="preprint"> |
|---|---|---|
| Home: Preview tile | Home: Icons | Before the print |
| <img src="images/buzaR4b10/file_list.png" width="260" alt="file_list"> | <img src="images/buzaR4b10/file_menu.png" width="260" alt="file_menu"> | <img src="images/buzaR4b10/file_move.png" width="260" alt="file_move"> |
| USB, thumbnails at once | Hold the knob on a file | Moving a file |
| <img src="images/buzaR4b10/file_properties.png" width="260" alt="file_properties"> | <img src="images/buzaR4b10/keyboard.png" width="260" alt="keyboard"> | <img src="images/buzaR4b10/preheat_menu.png" width="260" alt="preheat_menu"> |
| Properties | Rename | Hold the knob on a filament |

## 🔧 Settings after flashing

- Crash Detection **off**, G-code checks **off** (9.2.0: Settings → Printer Functions; older: Settings → Hardware).
- X/Y axis length of your printer: [how](BUZA_MK2.7_9.2.0/README.md#axis-length).
- Input shaper, **not verified yet**: X `MZV 50Hz`, Y `MZV 39Hz` (works on AER machines), or X `MZV 60Hz`, Y `MZV 48Hz`, damping `0.1`.

## ⚙️ Slicer

- The standard **MK3.5** profiles work too, G-codes for the MK4 and MINI as well.
- Thumbnails: add `16x16, 220x124, 240x240` (QOI) to the printer profile.
- Bed levelling is a part of `G28` (the MK3S used G80).

## 🔌 Hardware

You need: MK3 or MK2 frame, **24 V** supply, **MK52** heated bed, MINI Buddy board, MINI LCD (mounted landscape).

| Part | What to change |
|---|---|
| Buddy board | **break off the appendix**, otherwise it refuses our firmware (cannot be undone) |
| **Heated bed** | other connector, **fuse 10–15 A** |
| Hotend fan (Noctua) | **wire it straight to 5 V**; under PWM it is too slow to cool the heatsink |
| Filament sensor | reverse the logic (best by bypassing the transistor on the sensor board), change the pinout |
| X, Y, Z motors | reverse the direction; X can be turned to the front of the X-end instead |
| Z motors | parallel splitter cable, both on one port |

Some of it is needed only to stay compatible with the MK2.7 printers already built.

## 📜 Older firmware

| Version | Folder |
|---|---|
| 8.0.3 | [`BUZA_MK2.7_8.0.3/`](BUZA_MK2.7_8.0.3/), [README](BUZA_MK2.7_8.0.3/README.md) |
| 6.6.0 | `BUZA_MK2.7_6.6.0_config/` (.bbf), `BUZA_MK2.7_6.6.0/` (source) |
| 6.4.2, 5.1.2, 4.3.1 | `BUZA_MK2.7_<version>/` |

Every firmware since 6.6.0 is for 200-step (default) and 400-step motors.

**Since 9.2.0 the firmware is vibecoded (written by AI)**, 4.3.1 to 6.6.0 are written by hand.
Values tuned in the old versions: [`HODNOTY_VERZI.md`](docs/research/HODNOTY_VERZI.md). All documents: [`docs/README.md`](docs/README.md).

---

**cajzl** – a Praguer. Pepík Cajzl read this page twice and bought a MINI.

# Buza MK2.7 3D Printer

Prusa MINI Buddy board in an older Prusa MK2/MK3 frame.

## 🚀 Start here

| What | Where |
|---|---|
| **Firmware R8** (pre-release, tested on HW) | [Releases](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR8): `…buzaR8_BL2.6.53.bbf` for 1.8° X/Y motors, `…buzaR8-400_BL2.6.53.bbf` for 0.9° |
| Last full release R3 | [`BUZA_MK2.7_9.2.0/`](BUZA_MK2.7_9.2.0/) |
| **Slicer** | [PrusaSlicer bundle v3.7](PrusaSlicer_config_bundle_buza_MK2.7_v3.7.ini): File → Import → Import Config Bundle |
| Flashing, checks after | [README of 9.2.0](BUZA_MK2.7_9.2.0/README.md#flash-it) |
| Printed parts | Printables: [MK2.7 for MK2.x](https://www.printables.com/model/65788-buza-mk27-upgrade-for-mk2x), [MK3b for MK3S](https://www.printables.com/model/65785-buza-mk3b-upgrade-for-mk3s) |

⚠ Firmware older than 4.4 in the board: flash [Prusa's 4.4](https://help.prusa3d.com/downloads/mini-2?versions=all) first (bootloader 2.0), then ours.

## 🆕 R8, new since R3

* Landscape GUI, two home screens, thumbnails everywhere
* Bůža Sans® font, 7–8 menu rows
* Boot 5 s instead of 13.5 s, file list in 0.2 s
* File manager: properties, rename, move, copy, delete, folders
* G-code editor on the printer
* Filament drying on the bed, 1–24 h
* 3D bed level map, live at the start of each print
* Homing in 3D on the printing screen
* Steel sheet: hold the knob for Back / Manage
* Align Z against the top stops
* Hotend fan speed, nozzle and bed PID in the menu
* MK2.7 defaults built in: G-code checks off, input shaper X 50 Hz, Y 39 Hz
* Bootloader 2.6.53 in landscape
* Based on Prusa FW 9.2.0
* … and so on

All changes (Czech): [`docs/ZMENY.md`](docs/ZMENY.md)

<img src="images/buzaR8/homing.gif" width="160"> <img src="images/buzaR8/steel_hold_3_manage.png" width="160"> <img src="images/buzaR7/home_tiles.png" width="160"> <img src="images/buzaR7/bed_map_rotate.gif" width="160"> <img src="images/buzaR7/printing.png" width="160"> <img src="images/buzaR7/file_menu.png" width="160"> <img src="images/buzaR7/drying.png" width="160">

## 🔧 After flashing

* Crash Detection **off**: Settings → Printer Functions
* X/Y axis length of your printer: [how](BUZA_MK2.7_9.2.0/README.md#axis-length)
* Slicer: MK3.5 profiles work too. Thumbnails `16x16, 220x124, 240x240` (QOI). Bed levelling is part of `G28`.

## ⚙️ Switches (build options)

Every function can be left out: `cmake -DBUZA_QR_CODES=OFF …`. Flash is the approximate saving when OFF, of 916 kB.

| Switch | Default | What | Flash |
|---|---|---|---|
| `BUZA_GCODE_EDITOR` | ON | G-code editor on the printer | ~13 kB |
| `BUZA_BED_MAP` | ON | 3D bed level map, Control → Bed level map | ~5.1 kB |
| `BUZA_BED_MAP_PRINTING` | ON | the map on the printing screen while it measures | ~0.6 kB |
| `BUZA_HOMING_VIEW` | ON | axes in 3D on the printing screen while it homes | ~2.7 kB |
| `BUZA_QR_CODES` | ON | all QR codes (only texts without them) | ~5.0 kB |
| `BUZA_DRYING` | ON | filament drying | ~2.0 kB |
| `BUZA_PID` | ON | nozzle and bed PID in the menu | ~1.8 kB |
| `BUZA_STALLGUARD_MENU` | ON | StallGuard and crash thresholds in Experimental | ~1.1 kB |
| `BUZA_HOME_ICONS` | ON | second home screen, Icons | ~0.5 kB |
| `BUZA_HOTEND_FAN` | ON | hotend fan speed | ~0.2 kB |
| `BUZA_LOG_INFO` | ON | Prusa's info logs (OFF = warnings and errors only) | ~7.8 kB |
| `BUZA_SYSVIEW` | ON | SEGGER SystemView and RTT log, for a debugger on the board | ~4.8 kB, 2.7 kB RAM |
| `BUZA_SCREENSHOT` | OFF | hold the knob, turn left = display saved to USB | ON costs ~0.5 kB |
| `BUZA_XY_MOTOR_STEPS` | 200 | 200 = 1.8° X/Y motors, 400 = 0.9° | 0 |

Test builds only: `BUZA_QUIET`, `BUZA_DRAW_TIMING`, `BUZA_ROT90_SWEMU`, `BUZA_SIM_SKIP_INIT`.

| Flash of 916 kB | Used | Free |
|---|---|---|
| R8 | 892 kB | 25 kB |
| R8, every switch OFF | ~847 kB | ~70 kB |
| R7 | 902 kB | 14 kB |

<details>
<summary>🔌 <b>Hardware</b>: what you need, what to rewire (⚠ fuse of the bed)</summary>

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

</details>

<details>
<summary>📜 <b>Older firmware</b>: 8.0.3 to 4.3.1</summary>

| Version | Folder |
|---|---|
| 8.0.3 | [`BUZA_MK2.7_8.0.3/`](BUZA_MK2.7_8.0.3/), [README](BUZA_MK2.7_8.0.3/README.md) |
| 6.6.0 | `BUZA_MK2.7_6.6.0_config/` (.bbf), `BUZA_MK2.7_6.6.0/` (source) |
| 6.4.2, 5.1.2, 4.3.1 | `BUZA_MK2.7_<version>/` |

Every firmware since 6.6.0 is for 200-step (default) and 400-step motors.

</details>

**Since 9.2.0 the firmware is vibecoded (written by AI)**, 4.3.1 to 6.6.0 by hand.
Values tuned in the old versions: [`HODNOTY_VERZI.md`](docs/research/HODNOTY_VERZI.md). All documents: [`docs/README.md`](docs/README.md).

---

**cajzl** – a Praguer. Pepík Cajzl read this page twice and bought a MINI.

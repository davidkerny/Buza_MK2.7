# Buza MK2.7 Upgrade

An upgrade project enabling you to run Prusa MINI's Buddy board control electronics on older MK2/MK3 frames.

---

## 🚀 Quick Start: How to Start Printing

1. **Download** the latest [PrusaSlicer Config Bundle (.ini)](PrusaSlicer_config_bundle_buza_MK2.7_v3.7.ini).
2. In PrusaSlicer, navigate to:
   > **File** > **Import** > **Import Config Bundle**
3. Select the downloaded `.ini` file and confirm.
4. Slice and print some fancy stuff.

---

## 💾 Firmware 9.2.0 (newest)

<p align="center"><a href="images/mk27_fw_9.2.0_wip.jpg"><img src="images/mk27_fw_9.2.0_wip.jpg" width="60%" alt="Buza MK2.7 boot screen of the firmware 9.2.0, landscape display"></a></p>

Folder [`BUZA_MK2.7_9.2.0/`](BUZA_MK2.7_9.2.0/) – based on official Prusa-Firmware-Buddy v9.2.0 for MINI.

**Landscape only from buzaR4 on.** Every MK2.7 has the display mounted landscape, so from buzaR4 only landscape
builds (`buzaR<N>`) are made: two files per release, `-200` and `-400` for 1.8° / 0.9° X/Y motors.
Portrait builds (`buza<N>`) ended with buza3; they stay in the folders, nobody makes new ones. One file less to mix up,
even for a cajzl.

| File | What | Status |
|---|---|---|
| `BUZA_MK27_9.2.0_buzaR3-200/400.bbf` | landscape, current release | buzaR3-200 tested on a real printer |
| `BUZA_MK27_9.2.0_buzaR4b2-200/400_TEST.bbf` | **buzaR4 = major GUI overhaul** (test build): brand-new landscape GUI v2, new home, printing, pre-print, file list with thumbnails, one-line footer, faster menus | buzaR4b2-200 runs on a real printer (2026-12-29), checklist still open; -400 simulator only |
| [pre-release `fw-9.2.0-buzaR4b2-alpha1`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b2-alpha1) | **ALPHA test pack**: the same GUI build + bbfs that install the BŮŽA splash bootloader 2.6.50 or the way back (2.6.52), raw bootloaders for the ST-Link. Test scenario: [`TESTING_buzaR4b2_alpha.md`](BUZA_MK2.7_9.2.0/TESTING_buzaR4b2_alpha.md) – ST-Link backup first! | on a real printer (2026-12-29): 2.6.50 installs from the bbf and works, landscape 2.6.51 works (ST-Link only); 2.6.52 emulator only |
| `BUZA_MK27_9.2.0_buza3-200/400.bbf` | portrait, the last one | released with buzaR3, not printer-tested |

* Everything from 8.0.3 buza3 plus X/Y printer size 100–600 mm (Settings → Hardware → Experimental) driving travel limits,
  homing, bed mesh, probe range, parking, selftest and first layer calibration; Bůža boot logo, no QR codes
* Details, after-flash checks and build steps: [`BUZA_MK2.7_9.2.0/README.md`](BUZA_MK2.7_9.2.0/README.md)
* Changes against clean Prusa v9.2.0: [`patches/portrait/`](BUZA_MK2.7_9.2.0/patches/portrait/) (base layer) +
  [`patches/rot90/`](BUZA_MK2.7_9.2.0/patches/rot90/) (landscape, on top)
* Change log version by version (Czech): [`docs/ZMENY.md`](docs/ZMENY.md); all other docs: [`docs/README.md`](docs/README.md)

### buzaR4 – major GUI overhaul

The whole landscape UI redrawn from scratch: six big home tiles, a printing screen with the thumbnail and a big rolling
file name, a proper pre-print screen, thumbnails in the file list, a one-line footer, orange focus everywhere, Back always
on the left, and menus that open about 2.5× faster. The old GUI looked like it was designed in Prague in 2015; this one
looks like it was designed in Brno after a good night on Jakubák.

<p align="center"><a href="images/mk27_fw_9.2.0_gui_v2.png"><img src="images/mk27_fw_9.2.0_gui_v2.png" width="80%" alt="GUI v2 in the simulator"></a></p>

Pepík Cajzl saw the screenshots and asked where the "Scan me" QR code went. Nobody missed it, Pepík. Not even you.

---

## 💾 Firmware 8.0.3 (previous)

Folder [`BUZA_MK2.7_8.0.3/`](BUZA_MK2.7_8.0.3/) – based on official Prusa-Firmware-Buddy v8.0.3 for MINI:

* `BUZA_MK27_8.0.3_buzaR3-200/400.bbf` – landscape display, 200/400-step X/Y motors
* `BUZA_MK27_8.0.3_buza3-200/400.bbf` – portrait display (last portrait build of 8.0.3)
* `Configuration_MINI.h`, `Configuration_MINI_adv.h` – MK2.7 config
* [`patches/portrait/`](BUZA_MK2.7_8.0.3/patches/portrait/) + [`patches/rot90/`](BUZA_MK2.7_8.0.3/patches/rot90/) – changes against clean Prusa v8.0.3
* Build steps in [`BUZA_MK2.7_8.0.3/README.md`](BUZA_MK2.7_8.0.3/README.md)

---

## ⚙️ Slicer Presets Details

* **PrusaSlicer profiles and settings:** import the Config Bundle via `File > Import > Import Config Bundle`.
* **Profiles:** Standard **MK3.5 profiles** also work out of the box. The printer eats the MK4 and MINI G-codes too.
* **Thumbnails:** add the MINI sizes `16x16, 220x124, 240x240` (QOI) to the printer profile, otherwise no previews on the printer.
* **Homing & Levelling:** Utilizes `G28` for **Mesh Bed Leveling** (MK3S uses G80)

---

## 🔧 Printer Setup & Configuration

Once flashed, ensure the following settings are configured in the printer menu:

* **Recommended: Disable Protections** (9.2.0: Settings → Printer Functions; older: Settings → Hardware):
    * Turn **OFF** Crash Detection.
    * Turn **OFF** the G-code checks.
* **Motors:** every firmware since 6.6.0 comes for **200-step (default) and 400-step motors**.
* **Input Shaper Tuning** *(under active testing, values not verified yet)*:
    * *Option A:* **X-Axis:** `MZV 50Hz` | **Y-Axis:** `MZV 39Hz` (works on AER machines)
    * *Option B:* **X-Axis:** `MZV 60Hz` | **Y-Axis:** `MZV 48Hz` (damping ratio `0.1`)

---

## 🔌 Hardware Requirements & Modifications

### Core Requirements:
* **Frame/Bed:** Prusa MK3 or MK2 printer frame with a **24V PSU** and **MK52 heated bed**.
* **Electronics:** Prusa **MINI Buddy control board** + **MINI LCD** (mounted landscape).

### Required Hardware Mods to Build a New MK2.7:

```text
[ Buddy Board ] ──> Remove Appendix (Allow Unsigned FW)
│
├──> [ Filament Sensor ] ──> Reverse Logic (Bypass IR PCB Transistor) & Change Pinout
├──> [ X, Y, Z Motors ]  ──> Reverse Direction (X can be flipped physically to the front)
├──> [ Z Motors ]        ──> Parallel Splitter Cable (Connect both Z-motors to 1 port)
├──> [ Noctua Fan ]      ──> Hardwire to 5V (Bypassing PWM for adequate cooling)
└──> [ Heatbed ]         ──> Swap connector & upgrade fuse to 10-15A
```

* **Buddy Board:** Physical removal of the appendix/breakaway tab on the Buddy board is required to flash unsigned/custom firmware.
* **Filament Sensor:** Reverse the IR sensor logic (preferably by bypassing the transistor on the sensor PCB) and modify the connector pinout.
* **Motors Direction:** Reverse X, Y, and Z stepper directions.
    * *Tip:* For the X-axis, this can be alternatively solved by physically mounting the motor to the front of the X-end part.
* **Z-Axis:** A custom parallel splitter cable is required to connect both Z-axis stepper motors to the single Z-port on the Buddy board.
* **Hotend Fan (Noctua):** The standard Noctua fan spins too slowly under PWM control on this board. **Hardwire the fan directly to 5V** (bypassing PWM) to ensure sufficient extruder heatsink cooling.
* **Heatbed:** Modify the heatbed connector for Buddy board compatibility. **Replace the heatbed fuse with a 10-15A rated fuse.**
* *Note: Some modifications are required solely for firmware reverse-compatibility with the existing MK2.7 printers.*

---

## 📐 Printable Parts

Get the printed parts designed specifically for these builds:

* [Buza MK2.7 Upgrade for MK2.x](https://www.printables.com/model/65788-buza-mk27-upgrade-for-mk2x) (on Printables)
* [Buza MK3b Upgrade for MK3S](https://www.printables.com/model/65785-buza-mk3b-upgrade-for-mk3s) (on Printables)

---

### Upgrading from older Firmware (Pre-4.4):
If your board is running firmware older than `4.4`, you must perform a step-by-step upgrade in order to upgrade the ancient bootloader:
1. First, flash **version 4.4** (with bootloader 2.0): [Prusa MINI Firmware Downloads](https://help.prusa3d.com/downloads/mini-2?versions=all).
2. Only after a successful update to `4.4` can you flash the newer firmware versions (6.x+).

---

**cajzl** – a Praguer; Brno's slow step-brother, the reason every manual gets written twice.

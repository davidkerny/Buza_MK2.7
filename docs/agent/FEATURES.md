# FEATURES – what can be switched off, and what Prusa left switched off

Flash of the MINI: 916 480 B, buzaR4b15 takes 912792 B, **3688 B are free**; buzaR4b16 (not released) 900840 B, **15640 B are free**, the new font saved 15.8 kB. Pepík Cajzl would store the rest at his mum's.

## Ours, can be left out: `cmake -D<name>=OFF`

Measured by builds without each one (`C:\buza\robot\uspory.ps1`), 2026-12-31, before patches 0133 to 0136 (0133 and 0134 together 832 B, the turn belongs to `BUZA_BED_MAP_PRINTING`).

| Option | What goes away | Frees |
|---|---|---|
| `BUZA_BED_MAP` | Control → Bed level map, and the next row | 5864 B |
| `BUZA_BED_MAP_PRINTING` | only the bed in the place of the picture at the start of a print, and the variance in the status line | 632 B |
| `BUZA_GCODE_EDITOR` | Edit and New G-code in the menu of a file | 13272 B |
| `BUZA_HOME_ICONS` | the second home screen and its switch | 560 B |
| `BUZA_STALLGUARD_MENU` | sensitivity of homing and Crash Detection in Experimental | 1128 B |
| `BUZA_QR_CODES` | all QR codes with their library, Connect shows only the code | 5032 B |
| `BUZA_DRYING` | Preheat → Filament drying and its settings (b16) | b17: about 2080 B (−600 B: the standard frame, four plain stored items, no autoload lock). b16: 2680 B, RAM 8 B (measured 2027-01-01): its screen ~850, the settings as a mode of the filament screen ~800, the stored settings ~350, the loop in M1700 ~350, the row in Preheat ~320 (`sym_diff.py`); T89 would make it a print |
| `BUZA_HOTEND_FAN` | Settings → Hardware → Hotend fan: 100 % by default (owner: Noctua), or 30 % (Prusa's PWM 80) / 50–90 % while the fan runs, MINI only (R6) | 368 B |
| `BUZA_PID` | Settings → Hardware → PID: P/I/D of the nozzle and bed, stored (M500, start, M501), reset to the MK2.7 defaults, MINI only (R6) | 1760 B, RAM 4 B |
| `BUZA_SCREENSHOT` | hold the knob and turn it left = the display is saved to the stick. **OFF by default from b16** (owner) | 456 B |

The others are ON. A new extra function gets a switch, too: an option in `CMakeLists.txt`, its sources in `src/gui/CMakeLists.txt`, `#if` around its menu item.

### The other switches of ours

| Option | Default | What |
|---|---|---|
| `BUZA_ROT90` | ON | landscape display and everything built on it. OFF = the portrait GUI of Prusa, not tried for a long time |
| `BUZA_XY_MOTOR_STEPS` | 200 | 200 or 400 steps per turn of the X and Y motors, a release has both builds |
| `BUZA_BOOTLOADER_BIN`, `BUZA_BOOTLOADER_VERSION` | – | the bootloader inside of the firmware, they must match |
| `BUZA_QUIET` | OFF | the buzzer is disconnected, only for tests at night, **never in a release** |
| `BUZA_DRAW_TIMING` | OFF | time of drawing in the corner of the header |
| `BUZA_ROT90_SWEMU`, `BUZA_SIM_SKIP_INIT` | OFF | only for the simulator MINI404 |
| `TRANSLATIONS_LIST` | English | other languages, `-DTRANSLATIONS_LIST=cs` |

## Every switch of Prusa for the MINI

`-- Option X: Enabled` in the output of cmake, 2027-01-01. Most are not meant to be changed by hand, `ProjectOptions.cmake` sets them by the printer.
Nobody has tried to build without the ones that are on, it may not even compile.

- **On, a function for the user:** `BUDDY_ENABLE_WUI` (PrusaLink) · `BUDDY_ENABLE_CONNECT` and `WEBSOCKET` (Prusa Connect) · `MDNS` · `HAS_ESP` (Wi-Fi) · `HAS_SELFTEST`,
  `HAS_HEATERS_SELFTEST_GCODE`, `HAS_HEATERS_SELFTEST_BED_SHEET_RETRY` · `HAS_CRASH_DETECTION` · `HAS_CANCEL_OBJECT` · `HAS_SERIAL_PRINT` (OctoPrint) · `HAS_SHEET_PROFILES`,
  `HAS_SHEET_SUPPORT` · `HAS_BED_LEVEL_CORRECTION` · `HAS_PAUSE` · `HAS_HUMAN_INTERACTIONS` · `HAS_EXTRA_EXPERIMENTAL_SETTINGS` · `HAS_TRANSLATIONS`
- **On, the printer needs it:** `BOOTLOADER`, `BOOTLOADER_UPDATE`, `RESOURCES`, `HAS_GUI`, `HAS_PLANNER`, `HAS_TRINAMIC`, `HAS_TMC_UART`, `HAS_BOWDEN`, `HAS_LOCAL_BED`, `HAS_USB_DEVICE`,
  `HAS_EXTRUDER_FSENSOR`, `FILAMENT_SENSOR=BINARY`, `ALLOW_MISSING_OTP`
- **Off, could make sense here** (sizes below): `HAS_MMU2` (repo MINI_MMU) · `HAS_UNEVEN_BED_DETECTION` · `HAS_COLDPULL` · `HAS_GCODE_COMPATIBILITY` · `HAS_FILAMENT_SENSORS_MENU`
- **Off, for developers:** `DEVELOPMENT_ITEMS` (+31 kB) · `DEVELOPER_MODE` · `SYSDEBUG` · `DISABLE_WATCHDOG` · `DEBUG_WITH_BEEPS` · `HEAP_INSTRUMENTATION_ENABLED` · `RTT_METRICS_ENABLED` ·
  `NETWORKING_BENCHMARK_ENABLED` · `SIGNATURE_OAK`
- **Off, hardware that is not here:** load cell, Nextruder, toolchanger, INDX, puppies, CAN, modular and remote bed, chamber, enclosure, door, lights, touch, NFC, accelerometer, power panic, phase
  stepping, precise homing, tool offset, nozzle cleaner, wastebin, emergency stop, side filament sensor, high temperature hotend, G-code encryption

## Prusa's, ready but off or hidden

Nothing of it is turned on, the owner picks (T77). Read from the sources and the symbols of the build, 2026-12-31. Sizes are estimates. **checked** = looked at twice.
Line numbers move, search for the names. Ask before turning on anything that moves an axis or heats.

### How to look for them

- `is_hidden_t::dev` in `src/gui` = the item is linked and only hidden in release builds. `dev` -> `no` costs about 16 B.
- `ProjectOptions.cmake`, `set_feature_for_printers(HAS_XXX ...)` = what other printers have. The MK3.5 has the frame of the MK3, so its list is
  the interesting one for a MINI board in an MK2/MK3 frame.
- `Configuration_MINI_adv.h` against `Configuration_MK3.5_adv.h`.
- `nm -C firmware | grep` tells whether the code is already in the image, then only the way to it is missing.
- G-codes without a menu row: a row is `WithConstructorArgs<MenuItemGcodeAction, N_("Name"), "G-code"_tstr>`.

### Nearly free

| Feature | Where | Cost | Risk |
|---|---|---|---|
| Percent of a network transfer in the header, **on in b16** | `window_header.cpp`, `transfer_val_on(false)` for mini displays -> `true` | ~0 B | none, long titles get less room |
| Z motors stay on (**checked**): two motors on one driver lose their sync when they are switched off after 120 s | `Configuration_MINI_adv.h` `DISABLE_INACTIVE_Z true` -> `false`; MK3.5 also has `Z_ALWAYS_ON` and "Disable Motors" = `M18 X Y E` | ~0 B | warm motors and driver, measure them |
| Crash sensitivity and periods live, in Tune (**checked**: hidden by `dev`) | `MItem_crash.cpp` | ~16 B each | a wrong value stops prints; the XY item shows X and writes both |
| Board temperature in Sensor info, **on in b16** with the fans, 320 B | `screen_menu_sensor_info.hpp`, add `MI_INFO_BOARD_TEMP` | ~100 B | none |
| Align the Z axis (`G162 Z`, "Calibrate Z" of an MK3), **on in b16**: Control → Align Z axis, `G28 O` and then `G162 Z` with the check of the height | one menu row | 400 B | **motion**: `G162 Z` alone does not check that it reached the top, a false stall ends with the nozzle in the bed. Take `auto_calib_Z()`, it homes first and checks |

### Worth it, costs flash

| Feature | Where | Size | Risk |
|---|---|---|---|
| Czech or another language (**checked**: MINI is English only by default) | `-DTRANSLATIONS_LIST=cs`, texts are in the external flash | hundreds of B | none; new texts of a fork stay English |
| Clock in the header | the guards `!HAS_MINI_DISPLAY()` in `window_header.*` (**checked**) | 200-300 B + RAM in every screen | none |
| Dry run (`M111 S8` works already) | class in `MItem_development.cpp` | 150-250 B | motion |
| Uneven bed check in G29 + safe Z alignment | `HAS_UNEVEN_BED_DETECTION` | 0.7-1.2 kB | motion, it aligns without asking |
| MK3 G-codes (G80, E in relative mode, flow) | `ProjectOptions.cmake`, `printer_model.cpp` | ~1 kB | changes the flow by 0.95 |
| Repeatability of the probe, M48 | `Configuration_MINI.h`, add the file to `lib/AddMarlin.cmake` | 1-1.5 kB | results only on the serial line |
| Diagonal homing | `QUICK_HOME` (**checked**: only MK3.5 has it) | 400-600 B | unproven with the StallGuard of TMC2209 |
| Cold pull | `HAS_COLDPULL` | > 3 kB | heating; needs `#if` around the PTFE phases and a landscape layout |

### Not worth it, and why

Filament Sensors Tuning (ADC limits, the sensor here is on/off) · `AXIS_MEASURE` G163 (built for crash recovery) · precise homing (other drivers) ·
`MONITOR_DRIVER_STATUS` (serial only) · `HYBRID_THRESHOLD` (StallGuard needs StealthChop) · auto retract, filament tracker (Nextruder) ·
belt tuning, input shaper calibration, phase stepping, power panic, lights, NFC, chamber, puppies (other hardware) · G-code encryption (too big).

### State of the Marlin features people ask about

| Feature | State |
|---|---|
| G2/G3, M486 cancel object, M600-M603, M290 babystep, M200, M301/M304, M20-M32, G26 | on |
| M420 Z fade height | on, 0 after the start, not stored |
| M303 PID autotune | the algorithm is gone, it only says "not supported" |
| Saving a mesh (G29 S/L, M420 L), M500/M501 | storage removed |
| M852 skew, G10/G11, power loss of Marlin | absent |
| Backlash, G5, G38, emergency parser | off, the code is there |
| Hold the knob and turn left | screenshot to the USB stick (`guimain.cpp`), off by default from b16; turning right is free (`RegisterHeldRightAction`) |

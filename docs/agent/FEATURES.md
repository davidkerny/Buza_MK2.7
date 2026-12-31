# FEATURES – what can be switched off, and what Prusa left switched off

Flash of the MINI: 916 480 B, buzaR4b15 takes 912792 B, **3688 B are free**. Pepík Cajzl would store the rest at his mum's.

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

All of them are ON. A new extra function gets a switch, too: an option in `CMakeLists.txt`, its sources in `src/gui/CMakeLists.txt`, `#if` around its menu item.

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
| Percent of a network transfer in the header (**checked**) | `window_header.cpp`, `transfer_val_on(false)` for mini displays -> `true` | ~0 B | none, long titles get less room |
| Z motors stay on (**checked**): two motors on one driver lose their sync when they are switched off after 120 s | `Configuration_MINI_adv.h` `DISABLE_INACTIVE_Z true` -> `false`; MK3.5 also has `Z_ALWAYS_ON` and "Disable Motors" = `M18 X Y E` | ~0 B | warm motors and driver, measure them |
| Crash sensitivity and periods live, in Tune (**checked**: hidden by `dev`) | `MItem_crash.cpp` | ~16 B each | a wrong value stops prints; the XY item shows X and writes both |
| Board temperature in Sensor info (**checked**: MINI has only three rows "low on FLASH") | `screen_menu_sensor_info.hpp`, add `MI_INFO_BOARD_TEMP` | ~100 B | none |
| Align the Z axis (`G162 Z`, "Calibrate Z" of an MK3) (**checked**: linked, `auto_calib_Z()` is not) | one menu row | 100-250 B | **motion**: `G162 Z` alone does not check that it reached the top, a false stall ends with the nozzle in the bed. Take `auto_calib_Z()`, it homes first and checks |

### Worth it, costs flash

| Feature | Where | Size | Risk |
|---|---|---|---|
| Czech or another language (**checked**: MINI is English only by default) | `-DTRANSLATIONS_LIST=cs`, texts are in the external flash | hundreds of B | none; new texts of a fork stay English |
| Clock in the header | the guards `!HAS_MINI_DISPLAY()` in `window_header.*` (**checked**) | 200-300 B + RAM in every screen | none |
| Fan RPM in Sensor info | rows of `screen_menu_fan_info.cpp` | 300-400 B | none |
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
| Hold the knob and turn left | screenshot to the USB stick (`guimain.cpp`); turning right is free (`RegisterHeldRightAction`) |

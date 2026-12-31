# Tuned values, version by version (4.3.1 → 9.2.0)

What was tuned on real printers in the hand-written versions, and whether 9.2.0 still has it.
Compared 2026-12-30 file by file with clean Prusa of the same tag. Nothing here was tried on a printer for this table.

**Read this first: 8.0.2 and 9.2.0 were ported from the 6.4.2 configuration, not from 6.6.0.** What Kerny changed only in 6.6.0
did not come along unless a patch says so. Pepík Cajzl copied his homework from last year's notebook too.

## Different in 9.2.0 – to decide (task T39)

| Value | Tuned to | 9.2.0 | Note in the old source |
|---|---|---|---|
| Z motor current | **600 mA** (6.6.0) | 450 mA | "450 is for one motor only, raised to 530 like the MK3.5" (the value itself says 600); two Z motors hang on one driver |
| E motor current | **450 mA** (6.6.0) | 400 mA (Prusa) | "400 is for the MINI, but the MK3 extruder has no gearing; MK3.5 uses 490" |
| X, Y motor current | **400 mA** (6.6.0) | 350 mA (Prusa) | "was 350, added a bit" |
| Purge after a filament load | **40 mm** (6.6.0) | 21 mm | "was 21" |
| PINDA Z offset | **0** (6.6.0) | −0.4 mm (as 5.1.2, 6.4.2) | reason unknown |
| Max feedrate X/Y · Z · E | **250 · 35 · 45** mm/s (6.6.0) | 200 · 40 · 40 (400-step: X/Y 150) | "back to the speeds of FW 5"; 9.2.0 follows the MK3.5 on purpose (DECISIONS) |
| Probe travel speed X/Y | **12 000** mm/min (6.6.0) | 10 000 (400-step: 6 000) | 6.4.2: "15 000 was a problem in 6" |
| Z jerk | **0.4** mm/s (4.3.1–6.4.2) | 2.0 (Prusa, 6.6.0 too) | reason of the return unknown |
| X end position | **bed + 1 mm** (5.1.2, 6.6.0) | bed, 248 mm | 9.2.0 sets the length per printer in the menu |
| Hardware limit of X/Y acceleration | **8 000** mm/s² (6.6.0) | 7 000 (Prusa) | reason unknown |
| Selftest: tolerance of the axis length | X −10/+20, Z ±20 mm (6.6.0) | X 0/+5, Z Prusa's −4/+6 | "frames of MK2 and MK3 differ". **Left out on purpose**, safety stays Prusa's |

The owner on 2026-12-30: the motor currents stay as they are for now.

The currents and the lengths can be set per printer without a new build: Settings → Hardware → Experimental. A stored value wins over the default.

## All values

`=P` = same as clean Prusa of that version. **Today**: ✅ still valid · ✏️ changed · ❌ gone.

### Size, directions, homing

| Value | Prusa MINI | 4.3.1 | 5.1.2 | 6.4.2 | 6.6.0 | 9.2.0 | Today |
|---|---|---|---|---|---|---|---|
| Bed X × Y (mm) | 180 × 180 | 250 × 210 | 250 × 210 | 248 × 212 | 248 × 212 | 248 × 212 | ✅ default; 100–600 in the menu |
| Z height (mm) | 185 | 210 | 210 + 1 | 210 + 1 | 210 + 1 | 210 + 1 | ✅ |
| X / Y min position | −2 / −3 | 0 / 0 | −1 / −4 | −1 / −4 | −1 / −4 | −1 / −4 | ✅ |
| X / Y max position | = bed | =P | bed + 1 | =P | X bed + 1, Y =P | = length from the menu | ✏️ |
| X direction inverted | no | yes | yes | yes | yes | yes | ✅ |
| Z direction inverted | yes | no | no | no | no | no | ✅ |
| Y, E directions | – | =P | =P | =P | =P | =P | ✅ |
| X homes to | max | min | min | min | min | min | ✅ |
| `MANUAL_X_HOME_POS` | 180.4 | off | off | off | off | off | ✅ |
| Z homing point X, Y | 147.4, 21.1 | 50, 50 | 36.5, 14 | 36.5, 14 | 36.5, 14 | 36.5, 14 | ✅ |
| Homing speed X/Y (mm/min) | 3 000 | =P | 4 200 | 3 600 | =P (`_config`: 3 600) | 3 600 (400-step: 2 400) | ✅ 6.4.2 |
| Homing speed Z (mm/min) | 360 | =P | 480 | 600 | 600 | 600 | ✅ |
| Z speed to the upper end, Cancel, park | 30 mm/s | – | =P | 30, but read as mm/**min** | =P | 20 mm/s | ✏️ fixed |
| Re-bump divisor X, Y, Z | 1, 1, 4 (4.3.1: 2, 2, 4) | =P | 2, 2, 4 | 2, 2, 4 | 2, 2, 4 | 2, 2, 4 | ✅ |
| Back off before homing (mm) | 1.92 | =P | 3 | 3 | 3 | 3 | ✅ |
| Home gap / end gap (mm) | 0 / 10 | – | 0.5 / 5 | 0.5 / 5 | 0.5 / 5 | 0.5 / 5 | ✅ |
| StealthChop while homing X/Y | on | – | =P | off | =P (`_config`: off) | off | ✅ 6.4.2 |

### Probe and mesh

| Value | Prusa MINI | 4.3.1 | 5.1.2 | 6.4.2 | 6.6.0 | 9.2.0 | Today |
|---|---|---|---|---|---|---|---|
| PINDA offset X, Y, Z (mm) | −29, −3, 0 | 23, 6, 0 | 23, 5, −0.4 | 23, 5, −0.4 | 23, 5, 0 | 23, 5, −0.4 | ✅ X, Y · ✏️ Z |
| Probe to edge, min (mm) | 5 | 10 | 10 | 10 | 10 | 10 | ✅ |
| Mesh | 6 × 6, 4 × 4 probed (4.3.1: 4 × 4) | =P | 21 × 21, 7 × 7 probed | same | same | same | ✅ |
| Mesh area | −41…195 × −48…226 (from 5.1.2) | =P | 0…bed | 0…bed | 0…bed | 0…length from the menu | ✅ |
| Probe travel speed (mm/min) | 5 000 | =P | 18 000 | 10 000 | 12 000 | 10 000 (400-step: 6 000) | ✏️ |
| Range of the live Z offset (mm) | ±20 | ±40 | =P | =P | =P | =P | ❌ |

### Motors and motion

| Value | Prusa MINI | 4.3.1 | 5.1.2 | 6.4.2 | 6.6.0 | 9.2.0 | Today |
|---|---|---|---|---|---|---|---|
| Steps/mm X, Y | 100 | 400 ⚠ | 100 | 100 | 100 | 100 (400-step: 200) | ✅ |
| Steps/mm Z · E | 400 · 325 | 400 · 133 | 400 · 133 | 400 · 133 | 400 · 133 | 400 · 133 | ✅ |
| Z microsteps | 8 | 16 | 16 | 16 | 16 | 16 | ✅ |
| Current X, Y (mA) | 350 | =P | =P | =P | **400** | =P | ✏️ |
| Current Z (mA) | 350 | 450 | 450 | 450 | **600** | 450 | ✏️ |
| Current E (mA) | 400 | =P | =P | =P | **450** | =P | ✏️ |
| Max feedrate X/Y, Z, E (mm/s) | 180, 12, 80 | 200, 20, 120 | 200, 40, 45 | 160, 40, 40 | 250, 35, 45 | 200, 40, 40 (400-step: X/Y 150) | ✏️ |
| Max acceleration X/Y, Z, E (mm/s²) | 1 250, 400, 4 000 | =P | =P | 900, 400, 2 500 | =P | =P (400-step: X/Y 1 000) | ✅ |
| Default acceleration | 1 250 | =P | =P | 1 000 | =P | =P (400-step: 1 000) | ✅ |
| Jerk X/Y · Z · E | 8 · 2 · 10 | 8 · 0.4 · 4.5 | 8 · 0.4 · 4.5 | 6 · 0.4 · 4.5 | 8 · 2 · 4.5 | 8 · 2 · 4.5 | ✅ X/Y, E · ✏️ Z |
| Manual moves Z, E (mm/min) | 360, 180 (4.3.1: E 120) | =P | 720, 240 | 720, 240 | 720, 240 | 720, 240 | ✅ |
| Park speed Z (mm/s) | 5 | =P | =P | 20 | 20 | 20 | ✅ |
| Linear advance K | 0 | 0.1 | =P | – | – | – | ❌ set by the slicer / filament |

⚠ 4.3.1: the stored file has 400 steps/mm with 16 microsteps and the note "64 for a 1.8 stepper, 32 for a 0.9". 400 steps/mm fits 64 or 32 microsteps,
not 16. Which numbers went into the two .bbf files is unknown.

### Temperatures

| Value | Prusa MINI | 4.3.1 | 5.1.2 | 6.4.2 | 6.6.0 | 9.2.0 | Today |
|---|---|---|---|---|---|---|---|
| Nozzle sensor limit (°C) | 305, later 290, 295 | =P | 305 | 305 | 305 | 305 (`tools_buddy.cpp`) | ✅ |
| Bed limit (°C) | 110 | 115 | 125 | 125 | 125 | 125 | ✅ |
| Bed safety margin (°C) | 10 | =P | 5 | 5 | 5 | 5 | ✅ |
| Nozzle PID P, I, D | 7, 0.5, 45 | =P | 14, 1, 100 | same | same | same | ✅ |
| `PID_K1` | 0.97 | =P | 0.95 | 0.95 | 0.95 | 0.95 | ✅ |
| Cooling model: linear, quadratic, fan | 0.422, 0.00027, 4 (4.3.1: 0.322, 0.0002, 3.9) | =P | 0.322, 0.0002, 9.24 | same | same | same | ✅ |
| Bed PID P, I, D (MK3 bed) | 120, 1.5, 600 | =P | 126.13, 4.3, 924.76 | same | same | same | ✅ |
| Thermal protection, nozzle | 20 s, 6 °C | =P | 60 s, 12 °C | same | same | same | ✅ looser than Prusa |
| Thermal protection, model | 40 s | – | 60 s | same | same | same | ✅ looser than Prusa |
| Thermal protection, bed | 45 s, 25 °C | =P | 60 s, 10 °C | same | same | same | ✅ |
| Hotend fan starts at (°C) | 45 (4.3.1: 50) | =P | 50 | 50 | 50 | 50 | ✅ |

The nozzle, the model and the bed timers wait longer than Prusa's, since 5.1.2 and in 9.2.0 too. So "thermal protection stays exactly Prusa's" holds for the code,
**not for these limits**. The reason is not written in the source.

### Filament (direct drive instead of the MINI's Bowden)

| Value | Prusa MINI | 4.3.1 | 5.1.2 | 6.4.2 | 6.6.0 | 9.2.0 | Today |
|---|---|---|---|---|---|---|---|
| Unload length (mm) | 420, later 400 | 100 | 105 | 105 | 105 | 105 | ✅ |
| Unload speed · acceleration | 80 · 1 250 | 20 · 25 | 27 · 600 | same | same | same | ✅ |
| Slow load (mm · mm/s) | 40 · 10 | 10 · 15 | 30 · 5.4 | same | same | same | ✅ |
| Fast load (mm · mm/s · mm/s²) | 320 · 80 · 625 | 30 · 10 · 25 | 50 · 18 · 100 | same | same | same | ✅ |
| Purge (mm · mm/s) | 50 · 3 | =P | 21 · 2.7 | 21 · 2.7 | **40** · 2.7 | 21 · 2.7 | ✏️ |
| Retract before a park (mm · mm/s) | 2, later 5, 8 · 66 | 1 · 66 | 1 · 10.8 | 1 · 10.8 | 1 · 10.8 | 1 · 40 (MK3.5) | ✏️ speed |
| Ramming before an unload | Bowden, from 5.1.2 | =P | own, 9 steps | own | own in the config, **not used**: the code read Prusa's `standard_ramming_sequence_mini.cpp` | own, put back in that file | ✅ |
| X position for load / unload | X max / 4 | – | stay where you are | same | same | same | ✅ |
| Longest single extrusion (mm) | 1 000 | =P | 200 | 200 | 200 | 200 | ✅ |
| Runout sensor inverted (`FIL_RUNOUT_INVERTING`) | no | yes | yes | yes | yes, **not used** | not in the config | ❌ solved by hardware (README, Filament Sensor) |

Park positions (X max − 10, Y max − 10; filament change X min + 10, Y min + 10) were always Prusa's rule applied to our size.

## Why the numbers are what they are

Notes from the old sources, translated. Kerny's own words, that's why they are worth more than any theory.

- **X 248, not 250:** "it hit by 2 mm", 6.6.0 adds "on the AER MK27".
- **Y 212, not 210:** "the bed did not reach the end". At the edges the clips already lift the bed, in the middle not: "works, but not ideal".
- **Z 210:** the MINI's 185 stopped 15 mm short; "212 already hits". The menu value adds 1 mm by itself.
- **X min −1:** "quite on the edge, but it was like that, I leave it".
- **`MANUAL_X_HOME_POS` off:** switched on, it caused the "trrrrr" noise after homing X and Y.
- **Park speed Z 20:** 5 was "extremely slow".
- **6.4.2 is slow on purpose:** speeds were lowered while chasing false crash detection, then crash detection was switched off anyway (`README.txt`).

## 6.6.0: code changed by hand

Found by comparing the hashes of all files with the tag `v6.6.0` (line ends included, third-party libraries left out).

| What | Where | In 9.2.0 |
|---|---|---|
| Experimental menu visible, shorter labels | `MItem_experimental_tools.cpp`, `MItem_menus.hpp`, `screen_menu_experimental_settings.hpp` | ✅ patch 0006 |
| No BSOD without a serial number in the OTP | `src/connect/printer_common.cpp` | ✅ `ALLOW_MISSING_OTP` |
| Home icons, logo, Pepa | `src/gui/res/png` (16 pictures) | ✅ until buzaR3; GUI v2 has its own |
| Names "Buza MK2.7", "MK27 OEM QUALITY" | `screen_splash.cpp`, `screen_home.cpp` | ✏️ "BUZA MK2.7" |
| Own text of the crash-dump question | `screen_home.cpp` | ❌ |
| **Selftest always reports "passed"** | `selftest_axis_interface.cpp` | ❌ on purpose (DECISIONS); instead "Ignore Calibration", off by default |
| Wider selftest limits | `selftest_MINI.cpp`, `selftest_axis.h` | ❌ on purpose |
| Repairs of the build on Windows, other printers switched off | `Findnnvg.cmake`, `png2cc.py`, `printers.h`, `Configuration*.h`, `parking.cpp` | not needed |

Values above are from the source tree `BUZA_MK2.7_6.6.0/`. The folder `BUZA_MK2.7_6.6.0_config/` differs in three of them: homing X/Y 3 600 mm/min, no StealthChop while
homing, no `JD_SMALL_SEGMENT_HANDLING`. Which of the two was used for the .bbf files is unknown.

## Sources

| Version | Ours | Clean Prusa |
|---|---|---|
| 4.3.1 | `BUZA_MK2.7_4.3.1/Configuration_A3ides_2209_MINI*.h` | tag `v4.3.1` |
| 5.1.2 | `BUZA_MK2.7_5.1.2/Configuration_MINI*.h` | tag `v5.1.2` |
| 6.4.2 | `BUZA_MK2.7_6.4.2/Configuration_MINI*.h` | tag `v6.4.2` |
| 6.6.0 | `BUZA_MK2.7_6.6.0/` | tag `v6.6.0` |
| 9.2.0 | patches in `BUZA_MK2.7_9.2.0/patches/portrait`, mostly 0001 and 0004 | tag `v9.2.0` |

From 4.3.1, 5.1.2 and 6.4.2 only the configuration is stored, so changes in their code cannot be told. A value in a configuration is not proof that the code read it;
checked only where it says "not used".

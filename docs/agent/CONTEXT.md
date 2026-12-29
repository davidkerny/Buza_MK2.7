# CONTEXT – current state, where things are, how to build and simulate

## State (2026-12-29)
- Base **Prusa 9.2.0+17496**. Released: 9.2.0 buza3/buzaR3 (`fw-9.2.0-buza3`, buzaR3-200 printer-tested).
- Test builds **buzaR4b1**, **buzaR4b2** (landscape GUI v2, flash 95.50 %). buzaR4b2-200 runs on a real printer since 2026-12-29,
  -400 simulator only. Next: finish the printer checklist (T08) → release **buzaR4**.
- Bootloader 2.6.50 (BŮŽA splash) installed from the bbf and works on the printer; landscape 2.6.51 (ST-Link, sectors 1-4)
  works too, error screens included (both 2026-12-29). The test board now runs 2.6.51. 2.6.52 emulator only; its bbf would replace 2.6.51.
- SWD backup of the test board (made before 2.6.50): [`backup_buddy_swd_2026-12-29`](../../BUZA_MK2.7_9.2.0/backup_buddy_swd_2026-12-29/README.md). Its preboot (sector 0) differs from the stock file.
- **Landscape only from buzaR4**: every MK2.7 has the display mounted landscape, so a release = 2 bbf (`buzaR<N>-200`, `-400`).
  Portrait builds ended with buza3. `patches/portrait` stays only as the base layer under `patches/rot90`.
- GUI spec: [`../design/GUI_v2.md`](../design/GUI_v2.md). Change log (Czech): [`../ZMENY.md`](../ZMENY.md).

## Hardware
Prusa MK3 frame + **Prusa MINI Buddy board** (STM32F407VG, 1 MB flash, 8 MB SPI xflash for images), ST7789V 240×320 SPI
display mounted landscape (MADCTL 0xA0, knob on the right), knob + click, no touch. X/Y motors 200 (1.8°) or 400 (0.9°)
steps; X homes to min; X/Y printer size 100–600 mm at run time (Settings → Hardware → Experimental).

## Where things are
| What | Where |
|---|---|
| Released bbf, configs, user README, patches | `BUZA_MK2.7_<ver>/` (9.2.0: `patches/portrait` 13 + `patches/rot90` 68) |
| Source trees (not in git here) | `~/Projects/Buza_MK2.7_work/fw_9.2.0` (portrait base), `fw_9.2.0_rot90` branch `rot90` (= what we ship) |
| Rebuild the trees from this repo | `tools/init.sh <workdir>` (upstream tag + `git am -3` portrait, then rot90) |
| Release outputs, measurements | `~/Projects/Buza_MK2.7_work/out/` (e.g. `out/buzaR4b2/CHANGES.md`, `out/docs/SPEED_RESULTS_rot90.md`) |
| Simulator kit + test G-codes | `tools/sim/` (copy of the work dir `sim/`) |
| Bootloader research | `docs/research/bootloader/` |

A portrait-base change goes into `fw_9.2.0` first, then `rot90` is rebased onto it. GUI work only in `rot90`.

## Build (printer)
```
cd fw_9.2.0_rot90
python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap \
  --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 --build-dir ../build_X \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO      # 400 for 0.9° motors
```
- bbf: `../build_X/products/mini_release_boot_<full version>.bbf`. Check `SUCCESS` and the `FLASH:` line (quote the printer build).
- Release helper in the work dir: `build_release.sh 9.2.0 17496 <N>`. MINI build number: `strings MINI_*.bbf | grep '^9.2.0+'`.
- Our CMake options: `BUZA_ROT90` (ON), `BUZA_XY_MOTOR_STEPS`; sim-only `BUZA_ROT90_SWEMU`, `BUZA_SIM_SKIP_INIT`;
  TEST-only `BUZA_DRAW_TIMING`, `BUZA_BOOTLOADER_BIN` + `BUZA_BOOTLOADER_VERSION` (unset = no change).
- A killed build leaves 0-byte `.obj` → `undefined reference to vtable…`; delete the named obj or the build dir.

## Flash (rot90, printer release build)
buzaR3 99.96 % → 9×16 font dropped 98.62 % → `DEVELOPMENT_ITEMS_ENABLED=NO` 95.10 % → buzaR4b2 **95.50 %**.
Measure before promising: `arm-none-eabi-nm -S --size-sort -C -t d <elf>`. Images live in xflash (0 B MCU flash).

## Simulator (MINI404, headless)
- Build with `-DBUZA_ROT90_SWEMU:BOOL=ON -DBUZA_SIM_SKIP_INIT:BOOL=ON` (MINI404 ignores MADCTL; the scripts turn the
  transposed screenshots back). Run sim builds from a plain terminal with `env -u PYTHONPATH -u PYTHONHOME`.
- Interactive: `tools/sim/interactive.py <build> <out>` (background, under `setsid`) + `tools/sim/simcmd.sh <out> "C,W3,R1,Sname"`;
  tokens C click, R/L knob, Wn wait, S<name> screenshot. First boot installs resources (`W150`), then `C` dismisses the
  calibration warning. Look at each shot before chaining the next steps.
- One sim build dir is shared by all scripts: never start two builds into it.
- Limits: no G-code thumbnails (the sim always shows a placeholder; composite a real QOI and say so); long prints overheat
  the sim hotend. Never commit SIMHOOK edits; `git checkout` the file before a printer build.
- Test G-codes: `BUZATEST.gcode` (progress, pause/resume/finished, `M86 S40` heating-disabled warning), `BUZASTAT.gcode` (heating states).

## Pitfalls that already cost hours
- `position_is_reachable()` used the compiled X/Y max → moves beyond 248/212 silently dropped. Grep every `X_MAX_POS` user.
- The config store loads before static init on Buddy.
- MADCTL 0xA0 reads back E0/F0/F8; the display reset check must accept them or it reinits every 2 s.
- Version suffix: never a `-prerelease` style tag, Prusa Connect breaks.

## Publishing (only on an owner's explicit order)
`BUZA_MK2.7_<ver>/`: bbf, `Configuration_MINI*.h`, README (hantec), `patches/portrait` + `patches/rot90` (`git format-patch`).
Commit to `main` (no new branches); the owners push and make the GitHub release `fw-<ver>-buza<N>`.

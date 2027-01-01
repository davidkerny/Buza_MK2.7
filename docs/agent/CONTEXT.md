# CONTEXT – current state, where things are, how to build and simulate

## State (2027-01-01)
- **R7 (`buzaR7`, tag `fw-9.2.0-buzaR7`, pre-release, 2027-01-02)** = R6 + 031b5e3 Filament sensor logic, 97e89ce sheet name in the title, e2c3fe6 Control order; flash 902400 B; quiet R7-200 in the TEST board. Release pictures `robot/obrazky_r7.py`, GIFs `robot/animace_r7.py`.
- **R6 (`buzaR6`, tag `fw-9.2.0-buzaR6`, pre-release)** = R5b1 + c45742a hotend fan, f618c09 DejaVu dot, 3f94198 fan 100 % default, 1bb74c8 PID stored; flash 902416 B (14064 B free); releases are numbered only R6, R7… (DECISIONS). RAM of the running board: `robot/pamet_desky.py`.
- **buzaR5b1 = R5 beta 1** (= b17 under a new name, `-200` and `-400`, tag `fw-9.2.0-buzaR5b1-beta1`; the `-400` build dir is `C:\buza\b200\b400`) (commits 246acd5, d272015, a1f59f2, 152e6b3, 91c7279, 06afd3a, a0a0437, f8735c6, c749dc6, flash 900280 B), **in the TEST board** with the bootloader 2.6.53 font preview (beta keeps the number) since 2027-01-01 afternoon; backup of the whole flash before it: `C:\buza\b200\zaloha_deska_2027-01-01`. Install to the board without a stick: `robot/instaluj.py` (app + pictures over semihosting).
- **Beta out: `fw-9.2.0-buzaR4b14-beta2`** = buzaR4b14-200 + bootloader 2.6.51 (sixth build), on the owner's order (patches 0095 to 0120: G-code editor, copying, the same menus everywhere, new USB tile; flash 98.82 %, bbf `0054aa2e…5de4`). No `-400`. The one before: `fw-9.2.0-buzaR4b10-beta1`. The test board has a quiet build of it without the icon of Enter. Out for testing since 2026-12-31, on the owner's order: **buzaR4b15** = `fw-9.2.0-buzaR4b15-beta3`, a pre-release (patches 0121 to 0136: Bed level map in 3D, also at the start of a print, QR code of PrusaLink, options to leave functions out; flash 99.60 %, bbf `407d0fb9…aeac`), ran only in the emulator (T74). The whole GUI runs there now, use it before every flash: `C:\buza\robot\firmware.py`. Out for testing since 2027-01-01, on the owner's order: **buzaR4b16 = BETA 16** = `fw-9.2.0-buzaR4b16-beta16`, a pre-release (patches 0137 to 0156: font Buza Sans, Filament drying, MK2.7 defaults, 27 px rows, five footer items, Align Z; flash 98.29 %, bbf `fba13062…7195`), emulator only. The tags count by the build since then (b16 = beta16), the old `-beta1` to `-beta3` were a counter. **Never publish b11** (bbf `fc0fafd4…3dfd`): copying a file can end with "Out of heap memory".
- Base **Prusa 9.2.0+17496**. Released: 9.2.0 buza3/buzaR3 (`fw-9.2.0-buza3`, buzaR3-200 printer-tested).
- Test builds **buzaR4b1**, **buzaR4b2** (landscape GUI v2, flash 95.50 %). buzaR4b2-200 runs on a real printer since 2026-12-29,
  -400 simulator only. **buzaR4b3** (patches 0069-0072: background file-list thumbnails, Filament menu focus, scroll bar, four characters on the keyboard keys; flash 95.63 %):
  -200 runs on the printer since 2026-12-29, the owner confirmed thumbnails, scroll bar and keyboard. **buzaR4b4** (patches 0073-0075: rounded thumbnails, pre-print column,
  thumbnails read on the home screen; flash 95.68 %): -200 runs on the printer, the owner confirmed the rounded corners, the scroll bar and the pictures read ahead. **buzaR4b5** (patches 0076-0080: G-code opens at once,
  no knob screensaver, waiting screen, "USB", names without the ending; flash 95.76 %) runs on the board since 2026-12-29, confirmed by the owner. **buzaR4b6** (patches 0081-0084: thumbnail read with fewer requests, "Loading...",
  knob scrolls the file name, screensaver after 180 s and never after the print, "USB" and filament tiles; flash 95.85 %) runs on the board since 2026-12-29, confirmed by the owner.
  **buzaR4b7** (patches 0085-0089: fast start, fast pre-print, no overdraw, two-colour names, new texts, bootloader 2.6.51 packed in; flash 95.99 %): tested on the board in a build with the buzzer off, the bbf itself waits for the owner (T40, T17).
  **buzaR4b8** (patches 0090-0092: modern home screen, big picture in the external flash, file menu, one look of dialogs; flash 96.77 %) and **buzaR4b9** (patch 0093: the same bubble in Preheat; flash 96.89 %) crash at the first Rename, **do not use them**.
  **buzaR4b10** (patch 0094: the crash fixed, menu while the knob is held, lower keyboard; flash 97.01 %, bbf `5ad1a5de…a9a3`) runs on the board since 2026-12-30, loud, bootloader 2.6.51 (T23, T48).
  Next: T63, T64, a real print, then release **buzaR4** with bootloader 2.6.51.
- **The test "printer" is a bare Buddy board with the display** (owner, 2026-12-29): no heaters, motors, sensors or filament. So "runs on the
  printer" in these docs means GUI, USB stick, network and bootloader; no buzaR4 build has printed anything yet, as far as we know. A loaded filament can be faked
  over the ST-Link: one byte in RAM, 0x200006E0 = 2 (PETG) in buzaR4b4, b5 and b6 (b6: done 2026-12-29; `firmware.bin` sits at 0x08020200 in the flash, not 0x08020000), gone after a restart; check the address again in other builds (`config_store_journal()::instance` + 0x168).
- Bootloader 2.6.50 (BŮŽA splash) installed from the bbf and works on the printer; landscape 2.6.51 (ST-Link, sectors 1-4)
  works too, error screens included (both 2026-12-29). The test board now runs 2.6.51, fifth build. 2.6.52 was only a fallback, never tested on the board; do not install its bbf, it would replace 2.6.51.
  The second build of 2.6.51 (splash aligned with the firmware) went in over the ST-Link, and the owner confirmed on the display that logo and bar stay in place when the firmware takes over (2026-12-29).
  A third build without the signature warning (`9f3877a6…69b0`) went in over the ST-Link the same day; an update from USB with it needs no IGNORE any more (owner).
  A fourth build with margins (`c5085352…c9a4`, LANDSCAPE.md §11) is in the printer since the same evening (ST-Link, read back identical, firmware starts). A fifth build with the full width and the long .bbf name
  (`e3235581…15cc`, §12) replaced it the same evening; the owner confirmed the full width on the display (T17).
  A sixth build with gaps on the new-firmware screen (`221e022a…2a5e`, §13) ran there on 2026-12-30 and is packed in buzaR4b7. **Now the board has 2.6.50 again**, so that the owner can try the update from the bbf.
- SWD backup of the test board (made before 2.6.50): [`backup_buddy_swd_2026-12-29`](../../BUZA_MK2.7_9.2.0/backup_buddy_swd_2026-12-29/README.md). Its preboot (sector 0) differs from the stock file.
- **Landscape only from buzaR4**: every MK2.7 has the display mounted landscape, so a release = 2 bbf (`buzaR<N>-200`, `-400`).
  Portrait builds ended with buza3. `patches/portrait` stays only as the base layer under `patches/rot90`.
- **Vibecoded since 9.2.0** (code written by AI); 4.3.1 to 6.6.0 are written by hand. Look for AI mistakes from 9.2.0 on (DECISIONS).
- Values tuned in the hand-written versions, and which of them 9.2.0 lacks (it was ported from 6.4.2, not 6.6.0): [`../research/HODNOTY_VERZI.md`](../research/HODNOTY_VERZI.md), T39.
- GUI spec: [`../design/GUI_v2.md`](../design/GUI_v2.md). Change log (Czech, short, newest first): [`../ZMENY.md`](../ZMENY.md); long version: [`HISTORY.md`](HISTORY.md).

## Hardware
Prusa MK3 frame + **Prusa MINI Buddy board** (STM32F407VG, 1 MB flash, 8 MB SPI xflash for images), ST7789V 240×320 SPI
display mounted landscape (MADCTL 0xA0, knob on the right), knob + click, no touch. X/Y motors 200 (1.8°) or 400 (0.9°)
steps; X homes to min; X/Y printer size 100–600 mm at run time (Settings → Hardware → Experimental).

## Where things are
| What | Where |
|---|---|
| Released bbf, configs, user README, patches | `BUZA_MK2.7_<ver>/` (9.2.0: `patches/portrait` 13 + `patches/rot90` 120) |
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

### The test board as a robot (over the ST-Link, scripts in `C:\buza\robot`, not in this repo)
- `deska.py do "r2 c w500 s:name"` turns, clicks and takes real pictures of the display; `odezvy.py` times the reactions, `start_cely.py` the start-up,
  `kresleni.py` / `usb_cteni.py` list every drawn rectangle / read sector with its caller. The core stands still only while a picture is taken.
- **Quiet build** for the night: `stav.ps1` switches the buzzer pin off (CMake `BUZA_QUIET`, default off), `-Hlasite` = the only build to deliver. `flash_fw.py` refuses a loud one.
- Never take a picture while the board may restart: the injected code leaves the interrupts off and the bootloader then waits for its clock forever.
- Without the board: `emu.py` runs compiled code of the firmware on an emulated Cortex-M4 (Unicorn). `test_podlozka.py`, `test_editor_emu.py`, `test_drzeni.py`; `profil.py` = lines of the source with the most instructions.
- `opice.py` = random turns, clicks and holds in the G-code editor (same seed, same steps), `test_editor.py` = the text engine alone, run from RAM on the board; `senzor.py` = truth table of the filament sensor.
- Take a picture before counting keys: menus and the file list remember their place. A wrong count opens somebody else's file.
- Heating on the bare board ends in PREHEAT ERROR after 20 s, enough for a look at the printing screen.

### Build on Windows (done 2026-12-29, everything in `C:\buza`, nothing installed system-wide)
- Unpack Prusa's pinned gcc 13.3.1, cmake, ninja and `bootloader-mini` (URLs in `utils/bootstrap.py`) into `<tree>\.dependencies\<name>-<version>\`.
  `bootstrap.py` itself stops at the ESP SDK (`./install.sh`). Python 3.9 venv: `numpy pillow qoi ecdsa polib pyyaml requests nunavut "pydsdl<1.23"`.
- Keep the path short, set `core.eol=lf`. Six upstream symlinks arrive as text files (`src/can/data_types/{uavcan,reg}`, three
  `errors.yaml`, one in tinyusb): replace them with junctions / hard links, or cmake dies in `Findnnvg.cmake`.
- ESP images: no SDK, take `/esp/*.bin` out of a released bbf (it is a tar inside) and point `ESP_NIC_IMAGES` at them. Our patches
  do not touch `lib/esp-nic`. This tweak of `lib/AddEspNic.cmake` stays local, it is not in the patch series.
- `BUDDY_NO_VIRTUALENV=1`, git and the venv `Scripts` on PATH, extra `-DPython3_EXECUTABLE:FILEPATH=… -DNNVG:FILEPATH=…`.
- `qoi.data` packs the images in directory order, so on Windows the offsets differ from a Mac/Linux build (pixels checked: 178 of
  178 the same). App and images belong together: install the bbf, do not flash the app alone over the ST-Link.
  Pepík Cajzl skipped the symlinks, because in Prague a text file that says "tram" counts as a tram.

## Flash (rot90, printer release build)
buzaR3 99.96 % → 9×16 font dropped 98.62 % → `DEVELOPMENT_ITEMS_ENABLED=NO` 95.10 % → buzaR4b2 **95.50 %** → buzaR4b3 **95.63 %** → buzaR4b5 **95.76 %** → buzaR4b6 **95.85 %** (CCM RAM 99.41 %: ~380 B left there).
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

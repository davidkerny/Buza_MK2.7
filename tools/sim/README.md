# tools/sim – headless MINI404 simulator kit

A copy of the work dir's `sim/`. The scripts expect the owner's layout `~/Projects/Buza_MK2.7_work/`:
`fw_9.2.0_rot90` (the tree under test), `fw_8.0.2/utils/simulator` + `fw_8.0.2/.venv` (qemu-system-buddy and its Python),
`.venv312` (the build venv) and `sim/lib/libGLEW.so.2.2` (Arch ships 2.3). Copy this folder to `<work>/sim/`; on another
layout fix `W=` in the shell scripts and `FW =` in the two Python files. Like the šalina timetable: correct in Brno only.

Sim builds go into **one** dir, `build_920rotsim`, with `-DBUZA_ROT90_SWEMU:BOOL=ON -DBUZA_SIM_SKIP_INIT:BOOL=ON`
(MINI404 ignores MADCTL, so the firmware transposes in software and the scripts turn the shots back). Never start two
builds into it. Run from a plain terminal or with `env -u PYTHONPATH -u PYTHONHOME`.

| File | What it does |
|---|---|
| `rot_cycle920.sh <out> "<steps>" [wait]` | sim build of `fw_9.2.0_rot90` + one scripted run + contact sheet |
| `interactive.py <build> <out>` | keeps a sim running (start it in the background under `setsid`); reads command lines from `<out>/cmd` |
| `simcmd.sh <out> "<tokens>" [timeout]` | sends one command line to `interactive.py`, waits, turns new shots into landscape `L_*.png` |
| `sim.sh` + `run_sim.py` | one-shot run: `sim.sh <build> <out> [--wait S] [--steps "S,C,W5,R,S"]` |
| `err_shots.sh ERR_A ERR_B …` | red error screens via a temporary `fatal_error()` hook in `screen_home.cpp` (reverted on exit) |
| `xy_gdb.sh <build> <gdb port>` | dumps the X/Y-size state (soft endstops, selftest lengths, print area) of a running sim |
| `footer_variants.sh 2x3 2x4 1x4` | historical footer experiment, needs branch `footer-mockup` (the 1×4 footer won and is in `rot90`) |
| `gcode/BUZATEST.gcode` | progress, dwell, pause/resume/finished, `M86 S40` heating-disabled warning |
| `gcode/BUZASTAT.gcode`, `gcode/PSCUBE.gcode` | heating states; a short real print |
| `gcode/add_thumbs.py <in> <out>` | injects QOI thumbnails (16×16, 220×124, 240×240) into a G-code |

Tokens (comma-separated): `C` click, `R`/`L` knob right/left (`R3` = three steps), `Wn` wait n s, `S<name>` screenshot,
`P` print the X/Y/Z/E positions, `RESET`, `QUIT`. The first boot installs resources (`W150`), then `C` dismisses the
calibration warning. Look at each shot before chaining the next steps.

Limits: the sim never shows a G-code thumbnail (it draws the placeholder; composite a real QOI and say so), long prints
overheat its hotend, and it cannot show orientation or MADCTL readback. Never commit a SIMHOOK edit; `git checkout` the
file before a printer build. Pepík Cajzl once flashed a sim build and is still waiting for his screen to turn round.

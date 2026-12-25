# tools/sim — headless MINI404 simulator kit

Paths inside are hard-wired to the owner's work dir `~/Projects/Buza_MK2.7_work` (it uses `fw_8.0.2/utils/simulator`
+ its venv for qemu-system-buddy, and `sim/lib` for libGLEW 2.2). Copy this folder to `<work>/sim/` and fix `FW =` in
`interactive.py` / `run_sim.py` if your layout differs. Like the šalina timetable: correct only in Brno.

- `rot_cycle920.sh <out> "<steps>" [wait]` — sim build of fw_9.2.0_rot90 + one scripted run + contact sheet.
- `interactive.py <build> <out>` + `simcmd.sh <out> "C,W3,R1,Sname" <timeout>` — drive the knob live, screenshot on demand.
- `err_shots.sh ERR_…` — red error screens via a temporary `fatal_error()` hook (auto-reverted).
- `footer_variants.sh 2x3 2x4 1x4` — footer layout experiment builds (branch footer-mockup).
- `gcode/BUZATEST.gcode` progress + dwell + heating-disabled warning; `BUZASTAT.gcode` heating states; `add_thumbs.py` injects QOI thumbnails.

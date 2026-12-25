# CONTEXT — how this whole circus works (load on demand)

No, this is the long one. AGENTS.md is the short one. Read the section you need, not the whole thing, kéma.

## 1. Hardware
- **Bůža MK2.7** = Prusa MK3 frame + **Prusa MINI Buddy board** (STM32F407VG, 1 MB flash, 8 MB SPI xflash for images/resources),
  ST7789V 240x320 SPI display, rotary encoder + click, no touch, Ethernet, MINI filament sensor.
- Motors: two X/Y variants — `200` (1.8°, 100 steps/mm) and `400` (0.9°, 200 steps/mm, lower speed/accel limits for all FW moves).
- Axis directions and X homing differ from MINI (X homes to min). X/Y/Z length is configurable at run time (Settings → Hardware → Experimental).

## 2. Variants and version scheme
- 4 bbf per release: portrait (`buza<N>`) and landscape/rot90 (`buzaR<N>`) × `200` / `400`.
- Version: `<Prusa ver>+<official MINI build no>.buza<N>-<steps>`, e.g. `9.2.0+17496.buzaR3-200`. Build no comes from the official
  Prusa MINI bbf (`strings MINI_*.bbf | grep '^9.2.0+'`). Never `-suffix` (Prusa Connect falls into compatibility mode).
- N = our release counter, restarts at 1 on a new Prusa base. Current base **9.2.0 (+17496)**, released **buza3**, next **buza4**.

## 3. Trees (local work dir, not in git here)
Owner's machine: `~/Projects/Buza_MK2.7_work/`.
- `fw_9.2.0/` — portrait tree: commit 1 = upstream Prusa v9.2.0 (`cf37f497`), then one commit per Buza change (`patches/portrait`).
- `fw_9.2.0_rot90/` — clone of fw_9.2.0, branch `rot90` = portrait + `patches/rot90`. Experimental branches: `ui-concept`, `footer-mockup`.
- `.dependencies` (ARM gcc 13.3.1 etc.) and `.venv` (py3.12) come from Prusa's `utils/bootstrap.py`; trees share them via symlinks.
- Rebuild from this repo: `tools/init.sh <dir>` = clone upstream tag → commit → `git am -3` portrait series → clone → `git am -3` rot90 series → `docs/agent/wip-patches/`.
- Rule: portrait change first, then rebase rot90 onto it (`git fetch ../fw_9.2.0 HEAD:portrait -f && git rebase portrait`).

## 4. Build
```
cd fw_9.2.0_rot90
python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap \
  --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 --build-dir ../build_X \
  -DBUZA_XY_MOTOR_STEPS:STRING=200            # 400 for the 0.9° variant
```
- bbf: `../build_X/products/mini_release_boot_<full version>.bbf` (pick by exact name; products/ keeps old ones).
- Release builder (owner's work dir): `build_release.sh 9.2.0 17496 <N>` → `out/9.2.0/new/`.
- Check `FLASH:` in the log. Pitfall: a build killed mid-way leaves 0-byte `.obj` → link errors (`vtable for …`); delete them / the build dir.
- CMake options of ours: `BUZA_ROT90` (ON in the rot90 tree), `BUZA_XY_MOTOR_STEPS`, sim-only `BUZA_ROT90_SWEMU`, `BUZA_SIM_SKIP_INIT`,
  experimental `BUZA_FOOTER=2x3|2x4|1x4` (branch footer-mockup). Prusa's `DEVELOPMENT_ITEMS_ENABLED` defaults to YES in the source but
  official Prusa builds have it off (no "Development" menu) — see DECISIONS.md.

## 5. Flash budget (rot90)
| build | FLASH |
|---|---|
| buzaR3 release (dev items ON, 3 fonts) | 99.94–99.96 % |
| + Font::special → 7x13 (9x16 font gone) | 98.62 % (−12 kB) |
| + DEVELOPMENT_ITEMS off (sim build) | 94.77 % (≈ −45 kB vs before) |
Biggest GUI items: fonts 11x18 16.8 kB, 9x16 12.2 kB, 7x13 7.8 kB, splash QOI 3.6 kB. Measure: `arm-none-eabi-nm -S --size-sort -C -t d <elf>`.

## 6. Simulator (MINI404 / qemu-system-buddy, headless)
- Scripts in `tools/sim/` (copied from the work dir `sim/`). qemu needs `libGLEW.so.2.2` (Arch ships 2.3 → extract 2.2 into `sim/lib`, `LD_LIBRARY_PATH`).
- MINI404 ignores ST7789 MADCTL → landscape needs the sim build with `BUZA_ROT90_SWEMU` (software transpose). Screens come out transposed; scripts rotate them back (`L_*.png`).
- Interactive: `interactive.py <build> <out>` (background) + `simcmd.sh <out> "<tokens>" <timeout>`; tokens C click, R1/L1 knob, Wn wait, S<name> screenshot.
- Test G-codes: `BUZATEST.gcode` (M73 progress, dwell, `M86 S40` → "Heating disabled" warning), `BUZASTAT.gcode` (heating states), `PSCUBE.gcode`.
- Limits: no thumbnails drawn (composite them from the QOI block), "Print finished" unreachable (sim hotend overheats), "G-code command was too long" warning on test files.
- Red error screens: `err_shots.sh ERR_…` injects an uncommitted `fatal_error()` hook in screen_home, ~8 min per code.
- Never commit SIMHOOK edits; `git checkout` the file before a printer build.

## 7. GUI geometry (rot90, 320x240)
Header 24 px (padding {4,1,4,7}) · footer 36 px (2 lines, Font::small, padding {4,2,4,0}) · body 24..204 = 6 menu rows × 30 px.
Home 2×3 tiles (top 32, pitch 86). Printing screen + progress/thumbnail screen details: `docs/design/` and the commit messages (`git log --grep rot90`).

## 8. Publishing
Folder `BUZA_MK2.7_<ver>/`: 4 bbf, `Configuration_MINI*.h`, README (hantec), `patches/portrait` + `patches/rot90` (`git format-patch`).
One release per folder (git rm the previous bbfs). Branch `added_5_and_6_version_fw_and_config` → fast-forward `main`.
GitHub release `fw-<ver>-buza<N>` on MichalBuzek/Buza_MK2.7, PR to davidkerny/Buza_MK2.7 via REST (gh pr create fails on fork perms).
All of that ONLY on an owner's explicit order.

## 9. Pitfalls that already cost hours
- `position_is_reachable()` used compiled X/Y max → moves beyond 248/212 silently dropped. Grep every X_MAX_POS user.
- Config store is loaded BEFORE static init on Buddy, so static initializers may read store values.
- MADCTL readback for landscape is F0/F8/E8 — the display reset check must accept those or it reinits every 2 s (white flash).
- Bootloader is Prusa's prebuilt binary (portrait splash). Don't touch it.
- Slicer: MK3.5 profiles emit no 240x240 QOI → no progress thumbnail screen. MINI sizes: 16x16, 220x124, 240x240 QOI (16x16 is unused by the FW GUI).

# IMPLEMENTATION PLAN — landscape GUI v2 (rot90 only, everything behind `#if BUZA_ROT90`)

Flash budget: release rot90 was 99.96 %. Freed so far: 9x16 font (−12 kB) + DEVELOPMENT_ITEMS off (−33 kB)
→ **95.10 % (≈ 44 kB free)**. Images (icons, logos) live in the external 8 MB xflash resource partition → cost
MCU flash only for their `img::` descriptors (~12 B each). Estimates below are ESTIMATES until built.

| # | Piece | Where | MCU flash (est.) | Risk |
|---|---|---|---|---|
| 1 | Palette: tile/button grey #3A3A3A, focus = COLOR_ORANGE, secondary #AAAAAA, Stop text #FF8A70 | GuiDefaults, color.hpp | ~0 | low |
| 2 | Regenerate 64x64 home/printing icons on #3A3A3A (normal/focused/disabled), script, not by hand | res/png + utils script | 0 (xflash) | low |
| 3 | New 16x16 button icons: tune, pause, resume, stop, home, again, ready, disconnect, back | res/png | ~0.1 kB | low |
| 4 | `BuzaTextButton` widget: rounded rect + 16x16 icon + label, normal/focused/disabled; replaces WindowMultiIconButton+label on the printing screen | new file | 1.0–1.5 kB | medium |
| 5 | Printing screen layout (thumbnail slot 136x124, %, bar, Elapsed/Remaining, status line, 3 buttons) | screen_printing.cpp | 0.5–1 kB | medium |
| 6 | Thumbnail fit: pick best QOI, draw 1:1 centred, clip to slot (st7789v_draw_qoi_ex already clips to a rect; it gets the slot as clip instead of the screen) | window_thumbnail, st7789v.cpp | 0.2–0.4 kB | low |
| 7 | Pre-print screen: 220x124 slot, info column, Print/Back text buttons, filename in header | screen_print_preview, gcode_description, radio_button_preview | 0.5–1 kB | medium |
| 8 | Home: 2x3 tiles 96x80 @ 8 px grid, labels inside tile | screen_home.cpp | ~0.2 kB | low |
| 9 | Footer 1x4 (nozzle, bed, filament, speed) | footer_def / branch footer-mockup | ~0 (measured −0.03 %) | low |
| 10 | File browser 16x16 G-code previews (optional) | window_file_list.cpp | 0.8–1.5 kB | **high: speed** |
| 11 | Speed fixes #1–#4 from SPEED_ANALYSIS | screen_menu, window_menu_adv, i_window_menu_item, gui.cpp | ~0.2 kB | low–medium |

Total ≈ 4–7 kB → ends around 95.6–96 %. Plenty left.

## Thumbnail selection rule (pre-print and printing)
1. Slot sizes: printing 136x124, pre-print 220x124.
2. Prefer the smallest QOI that covers the slot in both dimensions (220x124 → both slots); else the largest available.
3. Draw 1:1 centred; bigger parts are clipped (no scaling, the MCU can't afford it); smaller ones get black around.
4. Works for every MK2.7 profile today: 220x124 (all), 240x240 (new), 200x240 (old). No profile change needed.
   Optional later: add `136x124/QOI` to the profile for a pixel-perfect printing slot.

## File browser 16x16 previews — why "high risk"
- Each row needs: open file → find `thumbnail_QOI begin 16x16` (plain G-code: near the top; bgcode: thumbnail blocks
  right after the file header) → decode 16x16 (tiny). On USB that's one open + 1–8 kB read per file.
- 6 visible rows on every scroll = 6 file opens → estimate 30–150 ms per screen on a slow stick. Needs a small RAM
  cache (6 × 512 B RGB565 = 3 kB RAM — RAM on the MINI is tight too) or drawing previews lazily after the list.
- Print time in the list (as in the mockup) needs parsing `estimated printing time` from the G-code tail → slower still;
  drop it unless measured fast.
- The 16x16 is in every MINI/MK2.7 profile already (`16x16/QOI`).

## Order
1 → 2 → 3 → 4 → 5 → 6 (printing screen done, sim screenshots) → 7 → 8 → 9 → 11 → (10 if the owners still want it after seeing the speed)

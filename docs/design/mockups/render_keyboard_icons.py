"""Icons of the on-screen keyboard, 24x18 px: white with alpha, 2 px lines on whole pixels. python render_keyboard_icons.py OUT_DIR"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

W, H, SS = 24, 18, 16
# name: [(line width, points...)], pixels from the top left corner
ICONS = {
    "ok": [(2, (4, 9), (9.5, 14.5), (20, 4))],
    "cancel": [(2, (6, 3), (18, 15)), (2, (18, 3), (6, 15))],
    "backspace": [(2, (8, 3), (21, 3), (21, 15), (8, 15), (2.5, 9), (8, 3)), (1.8, (11.5, 6.5), (16.5, 11.5)), (1.8, (16.5, 6.5), (11.5, 11.5))],
    "clear": [(1.8, (14, 2), (19.5, 7.5), (11, 16), (5.5, 10.5), (14, 2)), (1.6, (8, 8), (13.5, 13.5)), (2, (11, 16), (19, 16))],
    "enter": [(2, (20, 3), (20, 10), (4, 10)), (2, (9, 5), (4, 10), (9, 15))],
    "space": [(2, (4, 9), (4, 14), (20, 14), (20, 9))],
}

for name, lines in ICONS.items():
    mask = Image.new("L", (W * SS, H * SS))
    draw = ImageDraw.Draw(mask)
    for width, *points in lines:
        scaled = [(x * SS, y * SS) for x, y in points]
        draw.line(scaled, fill=255, width=round(width * SS))
        r = width * SS / 2
        for x, y in scaled:  # round ends and joints
            draw.ellipse((x - r, y - r, x + r, y + r), fill=255)
    icon = Image.new("RGBA", (W, H), "white")
    icon.putalpha(mask.resize((W, H), Image.BOX))
    icon.save(Path(sys.argv[1]) / f"{name}_{W}x{H}.png", optimize=True)
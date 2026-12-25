#!/usr/bin/env python3
"""Printing screen: file name options (white, small vs. big, with/without extension), each as 3 frames of the
roll (start -> scrolling -> end). Background = real sim screenshot, text = the real FW bitmap fonts.
Pepík Cajzl names his files 'final_final2_opravdu_final.gcode', so he needs the scroll the most."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import render_mockups as m
from render_mockups import SMALL, NORMAL, Canvas

SIM = os.path.expanduser('~/Projects/Buza_MK2.7_work/sim/r6s/L_p1.png')
NAME = 'Prevadec_spojitosti_mini_n04_petg_0.2mm.bgcode'
X, R = 152, 312
ORANGE, WHITE = 0xF8651B, 0xFFFFFF
base = np.asarray(Image.open(SIM).convert('RGB').resize((320, 240), Image.NEAREST))


def frame(name, font, y_name, y_status, offset_px):
    c = Canvas()
    c.a[:] = base
    c.a[30:73, X:R + 1] = 0  # clear old name + status
    # name clipped to the column, shifted by offset_px (the roll)
    tmp = Canvas()
    tmp.a[:] = 0
    tw = len(name) * font.w
    tmp_w = max(tw + 8, 400)
    strip = np.zeros((font.h, tmp_w, 3), np.uint8)
    t2 = Canvas.__new__(Canvas)
    t2.a = np.zeros((font.h, tmp_w, 3), np.uint8)
    t2.text(0, 0, name, font, WHITE, 0)
    vis = t2.a[:, offset_px:offset_px + (R - X)]
    c.a[y_name:y_name + font.h, X:X + vis.shape[1]] = vis
    c.text(X, y_status, 'Waiting for bed', SMALL, ORANGE, 0)
    c.text(X, y_status + 13, '23/30 °C', SMALL, ORANGE, 0)
    return c.a


variants = [
    ('A  small 7x13, white, full name', NAME, SMALL, 32, 46),
    ('B  big 11x18, white, full name', NAME, NORMAL, 30, 50),
    ('C  big 11x18, white, no .bgcode', NAME.rsplit('.', 1)[0], NORMAL, 30, 50),
]
rows = []
for label, name, font, yn, ys in variants:
    maxoff = max(len(name) * font.w - (R - X), 0)
    frames = [frame(name, font, yn, ys, o) for o in (0, maxoff // 2, maxoff)]
    rows.append((label, frames))

S = 3
cw, ch = 320 * S, 240 * S
sheet = Image.new('RGB', (3 * cw + 4 * 16, len(rows) * (ch + 50) + 60), (40, 40, 40))
d = ImageDraw.Draw(sheet)
f = ImageFont.load_default(size=30)
for k, t in enumerate(('1) start - stands ~2 s', '2) scrolling', '3) end - stands ~1 s, then back to start')):
    d.text((16 + k * (cw + 16), 14), t, fill='white', font=f)
for r, (label, frames) in enumerate(rows):
    y = 60 + r * (ch + 50)
    d.text((16, y), label, fill=(248, 101, 27), font=f)
    for k, a in enumerate(frames):
        sheet.paste(Image.fromarray(a).resize((cw, ch), Image.NEAREST), (16 + k * (cw + 16), y + 44))
sheet.save('v10_filename_options.png')
print('ok', sheet.size)

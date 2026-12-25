#!/usr/bin/env python3
"""v8: thumbnail fit rules (old + new slicer sizes, bigger -> centred crop) on pre-print + printing,
and a file browser with 16x16 G-code previews. Slicer scene background is an APPROXIMATION (render_v7)."""
from PIL import Image, ImageDraw, ImageFont

import render_mockups as m
import render_v7 as r7
import render_mockups_v2 as v
from render_mockups_v2 import T, Canvas, NORMAL, SMALL, OUT, button, footer1x4

SLOT_PRINT = (8, 32, 136, 124)
SLOT_PRE = (8, 32, 220, 124)


def fit(c, src, slot):
    """FW rule: draw 1:1, centred in the slot; anything outside the slot is clipped."""
    x, y, w, h = slot
    c.fill(slot, T['bg'])
    l, t = (src.width - w) // 2, (src.height - h) // 2  # negative = smaller than slot -> centred with bg around
    box = (max(l, 0), max(t, 0), max(l, 0) + min(w, src.width), max(t, 0) + min(h, src.height))
    c.img(x + max(-l, 0), y + max(-t, 0), src.crop(box), T['bg'])


SRC = {s: r7.approx_thumb(*map(int, s.split('x'))) for s in ('220x124', '240x240', '200x240')}


def preprint(size):
    c = r7.preprint(0)
    fit(c, SRC[size], SLOT_PRE)
    return c


def printing(size):
    c = v.printing()
    fit(c, SRC[size], SLOT_PRINT)
    return c


def filelist(focus=2):
    c = Canvas()
    m.header(c, 'USB / prints', 'print')
    rows = [('dir', 'Return', None), ('dir', 'calibration', None), ('g', 'BUZATEST_0.2mm_PETG', '1h23m'),
            ('g', 'krabicka_vicko_PLA', '42m'), ('g', 'drak_crocodile_PETG', '5h10m'), ('g', 'orloj_koule_PLA', '18m')]
    t16 = SRC['220x124'].crop((48, 0, 172, 124)).resize((16, 16), Image.LANCZOS)  # stand-in for the slicer's 16x16
    for k, (kind, name, tm) in enumerate(rows):
        y = 24 + k * 30
        f = k == focus
        bgc = T['accent'] if f else T['bg']
        if f:
            c.rrect((4, y + 1, 312, 28), bgc)
        ic = None
        if kind == 'dir':
            ic = m.icon16('folder_full') or m.icon16('back')
            if k == 0:
                ic = v.ICONS16['Back']
        if ic is not None:
            c.img(12, y + 7, ic, bgc)
        else:
            c.img(12, y + 7, t16, bgc)
        c.text(36, y + 6, name[:20], NORMAL, T['text'], bgc)
        if tm:
            c.text(308, y + 9, tm, SMALL, T['text'] if f else T['text2'], bgc, align='right')
    footer1x4(c, (('nozzle', '24°C'), ('heatbed', '23°C'), ('spool', 'PETG'), ('speed', '100%')))
    return c


if __name__ == '__main__':
    fnt = ImageFont.load_default(size=26)
    shots = []
    for s in ('220x124', '240x240', '200x240'):
        shots += [(f'Pre-print, G-code has {s}', preprint(s)), (f'Printing, G-code has {s}', printing(s))]
    shots.append(('File browser with 16x16 previews', filelist()))
    cols = 2
    rows = (len(shots) + 1) // 2
    sheet = Image.new('RGB', (cols * 990, rows * 780), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for k, (lab, cv) in enumerate(shots):
        n = f'v8_{k}'
        cv.save(n)
        x, y = (k % cols) * 990, (k // cols) * 780
        d.text((x + 4, y + 8), lab, fill='white', font=fnt)
        sheet.paste(Image.open(OUT / f'{n}_1x.png').resize((960, 720), Image.NEAREST), (x, y + 46))
    sheet.save(OUT / 'v8_sheet.png')
    filelist().save('v8_files')
    print(OUT / 'v8_sheet.png')

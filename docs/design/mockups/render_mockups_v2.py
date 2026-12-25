#!/usr/bin/env python3
"""v2 mockups: Prusa MINI palette (black, white, light grey, Prusa orange #F8651B), no dark halftones
(the MINI TN panel crushes them), layout A from v1. Thumbnail = the EXISTING 220x124 QOI preview
drawn 1:1 and cropped to the slot (FW can't scale; bigger -> crop). 1x4 footer.
Run: fw_8.0.3/.venv/bin/python render_mockups_v2.py
"""
import base64

import numpy as np
import qoi
from PIL import Image

import render_mockups as m
from render_mockups import rgb, NORMAL, SMALL, Canvas, W, H, icon16, glyph_icon, ROOT, OUT

# real FW colours (src/common/utils/color.hpp)
m.T.update(bg=0x000000, text=0xFFFFFF, text2=0xAAAAAA,  # COLOR_LIGHT_GRAY
           line=0x808080,  # COLOR_GRAY: outlines / bar track, still readable on the TN panel
           accent=0xF8651B,  # COLOR_ORANGE
           stop=0xFF8A70,  # COLOR_RED_ALERT
           surface=0x3A3A3A, surface2=0x808080, divider=0x808080)
T = m.T


def qoi_thumb(size):
    lines = (ROOT / 'sim/gcode/BUZATEST.gcode').read_text().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(f'; thumbnail_QOI begin {size}'))
    j = next(k for k in range(i, len(lines)) if lines[k].startswith('; thumbnail_QOI end'))
    a = qoi.decode(base64.b64decode(''.join(l[2:] for l in lines[i + 1:j]))).copy()
    a[0, :, 3] = a[-1, :, 3] = a[:, 0, 3] = a[:, -1, 3] = 0  # synthetic test frame off
    return Image.fromarray(a)


def thumb_crop(c, x, y, w, h, size='220x124'):
    """1:1 draw, centred, cropped to the slot - what the FW can do without scaling."""
    im = qoi_thumb(size)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    c.img(x, y, im.crop((max(l, 0), max(t, 0), max(l, 0) + min(w, im.width), max(t, 0) + min(h, im.height))), T['bg'])


def outline(c, r, col, rad=5):
    x, y, w, h = r
    c.rrect(r, col, rad)
    c.rrect((x + 1, y + 1, w - 2, h - 2), T['bg'], max(rad - 1, 0), bg=col)


def button(c, r, label, focused=False, fg=None, disabled=False):
    x, y, w, h = r
    bgc = T['accent'] if focused else T['surface']
    col = DISABLED if disabled else (T['text'] if focused else (fg or T['text']))
    c.rrect(r, bgc)
    icname = label
    if '|' in label:
        icname, label = label.split('|')
    ic = ICONS16.get(icname)
    font = NORMAL
    iw = 22 if ic else 0
    tw = iw + len(label) * font.w
    if tw > w - 8:  # long label -> small font
        font = SMALL
        tw = iw + len(label) * font.w
    x0 = x + (w - tw) // 2
    if ic:
        tint = Image.new('RGBA', ic.size, rgb(col) + (0,)); tint.putalpha(ic.getchannel('A'))
        c.img(x0, y + (h - 16) // 2, tint, bgc)
    c.text(x0 + iw, y + (h - font.h) // 2, label, font, col, bgc)


def bar(c, x, y, w, h, frac):
    c.fill((x, y + h // 2 - 1, w, 2), T['line'])  # thin grey track
    c.rrect((x, y, max(h, int(w * frac)), h), T['accent'], rad=h // 2)


def footer1x4(c, items=(('nozzle', '244/244°C'), ('heatbed', '100/100°C'), ('spool', 'PETG'), ('speed', '100%'))):
    widths = [16 + 3 + len(t) * 7 for _, t in items]
    gap = (W - 8 - sum(widths)) // (len(items) - 1)
    x, y = 4, 222
    for (ic, txt), wd in zip(items, widths):
        i = icon16(ic) or next((Image.open(p).convert('RGBA') for p in m.ICON_DIR.glob(f'{ic}_*x16.png')), None)
        if i:
            c.img(x, y, i, T['bg'])
        c.text(x + 19, y + 2, txt, SMALL, T['text'], T['bg'])
        x += wd + gap


def printing(status=None, focus=1, buttons=None, pct=37, rem='25 min', ela='14 min', name='BUZATEST.gcode', title='Printing'):
    c = Canvas()
    m.header(c, title, 'print')
    thumb_crop(c, 8, 32, 136, 124)  # 220x124 preview drawn 1:1, 42 px cut off each side
    X, R = 152, 312  # 8 px grid: margins 8, gutter 8
    c.text(X, 32, name, SMALL, T['text2'], T['bg'])  # label = secondary
    if status:
        c.text(X, 48, status, SMALL, T['accent'], T['bg'])  # only when it says something
    c.text(R, 72, f'{pct}%', NORMAL, T['text'], T['bg'], align='right')  # white
    bar(c, X, 96, R - X, 6, pct / 100)
    c.text(X, 120, 'Elapsed', SMALL, T['text2'], T['bg'])  # label + value grey
    c.text(R, 120, ela, SMALL, T['text2'], T['bg'], align='right')
    c.text(X, 140, 'Remaining', SMALL, T['text2'], T['bg'])  # label grey, value white
    c.text(R, 140, rem, SMALL, T['text'], T['bg'], align='right')
    for k, b in enumerate(buttons or (('Tune',), ('Pause',), ('Stop', T['stop']))):
        lab, fg, dis = (b + (None, False))[:3]
        button(c, (8 + k * 104, 168, 96, 40), lab, focused=(k == focus), fg=fg, disabled=dis)
    footer1x4(c)
    return c


def mk16(kind):
    S = 64
    im = Image.new('L', (S, S), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    if kind == 'pause':
        d.rounded_rectangle((14, 8, 26, 56), 4, 255); d.rounded_rectangle((38, 8, 50, 56), 4, 255)
    elif kind == 'stop':
        d.rounded_rectangle((10, 10, 54, 54), 7, 255)
    elif kind == 'resume':
        d.polygon([(16, 6), (56, 32), (16, 58)], 255)
    elif kind == 'tune':  # three sliders
        for k, x in enumerate((12, 32, 52)):
            d.rounded_rectangle((x - 3, 6, x + 3, 58), 3, 255)
            y = (40, 18, 34)[k]
            d.ellipse((x - 9, y - 9, x + 9, y + 9), 255)
    elif kind == 'home':
        d.polygon([(32, 6), (60, 32), (52, 32), (52, 58), (12, 58), (12, 32), (4, 32)], 255)
        d.rectangle((26, 40, 38, 58), 0)
    elif kind == 'reprint':  # circular arrow
        d.arc((8, 8, 56, 56), 40, 330, 255, 9)
        d.polygon([(46, 2), (60, 22), (38, 24)], 255)
    elif kind == 'ready':  # check mark
        d.line([(8, 34), (26, 52), (58, 14)], 255, 10, joint='curve')
    elif kind == 'disconnect':  # broken plug: two halves apart
        d.rounded_rectangle((4, 24, 24, 40), 3, 255); d.rectangle((24, 29, 30, 35), 255)
        d.rounded_rectangle((40, 24, 60, 40), 3, 255); d.rectangle((34, 29, 40, 35), 255)
        d.line([(28, 12), (36, 52)], 255, 4)
    a = im.resize((16, 16), Image.LANCZOS)
    out = Image.new('RGBA', (16, 16), (255, 255, 255, 0)); out.putalpha(a)
    return out


ICONS16 = {'Tune': mk16('tune'), 'Pause': mk16('pause'), 'Pausing': mk16('pause'), 'Stop': mk16('stop'),
           'Resume': mk16('resume'), 'Home': mk16('home'), 'Reprint': mk16('reprint'), 'Ready': mk16('ready'),
           'Disconnect': mk16('disconnect')}
DISABLED = 0x8A8A8A


def white_glyph(im):
    a = np.asarray(im).copy()
    a[..., :3] = 255
    return Image.fromarray(a)


def home(focus=0, nousb=False):
    c = Canvas()
    m.header(c, 'BUZA MK2.7', 'home_shape')
    items = [('print', 'Print'), ('preheat', 'Preheat'), ('spool', 'Filament'),
             ('calibrate', 'Calibrate'), ('settings', 'Settings'), ('info', 'Info')]
    for k, (ic, lab) in enumerate(items):
        x, y = 8 + (k % 3) * 104, 32 + (k // 3) * 88
        f = k == focus
        dis = k == 0 and nousb
        if dis:
            lab = 'No USB'
        r = (x, y, 96, 80)
        bgc = T['accent'] if f else T['surface']
        c.rrect(r, bgc)
        g = glyph_icon(ic, 48)
        if dis:
            a = np.asarray(g).copy(); a[..., 3] = (a[..., 3] * 0.45).astype(np.uint8); g = Image.fromarray(a)
        c.img(x + 24, y + 8, white_glyph(g) if f else g, bgc)
        c.text(x, y + 60, lab, SMALL, DISABLED if dis else T['text'], bgc, align='center', width=96)
    footer1x4(c, (('nozzle', '24°C'), ('heatbed', '23°C'), ('spool', 'PETG'), ('speed', '100%')))
    return c


STOP = T['stop']
STATES = [
    ('Printing', printing()),
    ('Paused', printing('Paused', 1, (('Tune',), ('Resume',), ('Stop', STOP)), rem='25 min')),
    ('Pausing / Resuming (disabled)', printing('Parking nozzle...', 0, (('Tune',), ('-|Pausing', None, True), ('Stop', STOP)))),
    ('Finished', printing('Print finished', 2, (('Ready',), ('Reprint|Again',), ('Home',)), pct=100, rem='0 min', ela='39 min', title='Finished')),
    ('Stopped', printing('Print stopped', 2, (('Tune', None, True), ('Reprint|Again',), ('Home',)), pct=37, rem='-', title='Stopped')),
    ('Serial print (OctoPrint)', printing('Printing via USB serial', 2, (('Tune',), ('Pause',), ('Disconnect|Stop', STOP)), name='Serial print')),
    ('Home', home(0)),
    ('Home, no USB stick', home(1, nousb=True)),
]

if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    f = ImageFont.load_default(size=28)
    sheet = Image.new('RGB', (2 * 980 + 20, 4 * 790), (40, 40, 40))
    d = ImageDraw.Draw(sheet)
    for k, (lab, cv) in enumerate(STATES):
        n = 'v5_' + lab.split(' ')[0].lower()
        cv.save(n)
        x, y = (k % 2) * 990, (k // 2) * 790
        d.text((x + 4, y + 8), lab, fill='white', font=f)
        sheet.paste(Image.open(OUT / f'{n}_1x.png').resize((960, 720), Image.NEAREST), (x, y + 50))
    sheet.save(OUT / 'v5_states.png')
    print(OUT / 'v5_states.png')
    raise SystemExit
    shots = [('v2_printing', printing()), ('v2_printing_waiting', printing('Waiting for hotend')),
             ('v2_printing_stop', printing(focus=2)), ('v2_home', home(0)), ('v2_home_settings', home(4))]
    ims = []
    for n, cv in shots:
        cv.save(n)
        ims.append(Image.open(OUT / f'{n}_1x.png'))
    sheet = Image.new('RGB', (2 * 980 + 20, 3 * 740), (40, 40, 40))
    for k, im in enumerate(ims):
        sheet.paste(im.resize((960, 720), Image.NEAREST), ((k % 2) * 990, (k // 2) * 740))
    sheet.save(OUT / 'v2_contact_sheet.png')
    print(OUT / 'v2_contact_sheet.png')

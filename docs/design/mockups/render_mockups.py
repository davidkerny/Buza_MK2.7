#!/usr/bin/env python3
"""Pixel-exact mockups for DESIGN_BRIEF_rot90.md (320x240, RGB565, real FW bitmap fonts).

Run with fw_8.0.3/.venv/bin/python (needs PIL, numpy, qoi).
Fonts: the firmware source PNGs (16 glyphs per row from U+0020, 4-bit coverage), drawn
the way display::GlyphPalette does it (16 blend levels bg->fg). Everything is quantised
to RGB565 at the end, then saved 1:1 and 3x NEAREST.
"""
import base64
from pathlib import Path

import numpy as np
import qoi
from PIL import Image, ImageDraw

W, H = 320, 240
ROOT = Path('/home/bezdred/Projects/Buza_MK2.7_work')
FONT_DIR = ROOT / 'fw_9.2.0_rot90/src/module/gui/font_data/png'
ICON_DIR = ROOT / 'fw_9.2.0_rot90/src/gui/res/png'
OUT = ROOT / 'out/docs/mockups'

# ---------------------------------------------------------------- design tokens
# 24-bit values; the renderer quantises to RGB565 like the panel does.
T = dict(
    bg=0x101010,        # screen background (PS3 popup bg 0.08 = #141414 -> nearest exact 565)
    surface=0x202020,   # cards, idle buttons, thumbnail card (between PS3 #1B1B1B and #292929)
    surface2=0x303030,  # progress track, pressed / raised
    divider=0x2C2C2C,   # hairlines
    focus=0x364975,     # PS3 Button "active" (54,73,117)
    text=0xE6E6E6,      # PS3 Text 0.90
    text2=0x9C9C9C,     # secondary
    text3=0x808080,     # disabled (PS3 Text disabled 0.50)
    accent=0xDF5D2D,    # PS3 AccentPrimary (223,93,45)
    blue=0x527AD6,      # PS3 AccentSecondary 0.32/0.48/0.84
    warn=0xFFC107,      # PS3 Warning (dark)
    error=0xC92E24,     # PS3 Error 0.79/0.18/0.14
    ok=0x24A645,        # PS3 Success 0.14/0.65/0.27
)


def rgb(c):
    return ((c >> 16) & 255, (c >> 8) & 255, c & 255)


def q565(c):
    r, g, b = rgb(c) if isinstance(c, int) else c
    r5, g6, b5 = r >> 3, g >> 2, b >> 3
    return ((r5 << 3) | (r5 >> 2), (g6 << 2) | (g6 >> 4), (b5 << 3) | (b5 >> 2))


# ---------------------------------------------------------------- fonts
class BitmapFont:
    def __init__(self, png, w, h):
        im = np.asarray(Image.open(png).convert('RGB')).astype(int)
        red = (im[..., 0] == 255) & (im[..., 1] == 0) & (im[..., 2] == 0)
        im[red] = 255
        self.cov = (255 - im.sum(axis=2) // 3) >> 4  # 0..15 like font.py
        self.w, self.h = w, h

    def glyph(self, ch):
        code = ord(ch) - 0x20
        r, c = divmod(code, 16)
        g = self.cov[r * self.h:(r + 1) * self.h, c * self.w:(c + 1) * self.w]
        if g.shape != (self.h, self.w):
            return self.glyph('?')
        return g


SMALL = BitmapFont(FONT_DIR / 'font_7x13_v2_complete_regular_7x13.png', 7, 13)
NORMAL = BitmapFont(FONT_DIR / 'font_11x18_v2_1px_shift_up_complete_regular_11x18.png', 11, 18)


class Canvas:
    def __init__(self):
        self.a = np.zeros((H, W, 3), dtype=np.uint8)
        self.fill((0, 0, W, H), T['bg'])

    def fill(self, r, c):
        x, y, w, h = r
        self.a[y:y + h, x:x + w] = rgb(c)

    def rrect(self, r, c, rad=5, bg=None):
        """Rounded rect like display::draw_rounded_rect: corners are plain bg pixels."""
        self.fill(r, c)
        self.corners(r, rad, bg)

    def corners(self, r, rad=5, bg=None):
        x, y, w, h = r
        if rad <= 0:
            return
        bgc = rgb(T['bg'] if bg is None else bg)
        for yy in range(rad):
            for xx in range(rad):
                # pixel centre outside the quarter circle -> background
                dx, dy = rad - xx - 0.5, rad - yy - 0.5
                if dx * dx + dy * dy > rad * rad:
                    for px, py in ((x + xx, y + yy), (x + w - 1 - xx, y + yy),
                                   (x + xx, y + h - 1 - yy), (x + w - 1 - xx, y + h - 1 - yy)):
                        self.a[py, px] = bgc

    def hline(self, x0, x1, y, c):
        self.a[y, x0:x1] = rgb(c)

    def text(self, x, y, s, font, fg, bg, align='left', width=None):
        tw = len(s) * font.w
        if align == 'right':
            x = x - tw
        elif align == 'center':
            x = x + (width - tw) // 2
        fg_, bg_ = np.array(rgb(fg)), np.array(rgb(bg))
        for i, ch in enumerate(s):
            g = font.glyph(ch)
            blend = (bg_ + (fg_ - bg_) * (g[..., None] / 15.0)).round().astype(np.uint8)
            self.a[y:y + font.h, x + i * font.w:x + (i + 1) * font.w] = blend
        return x + tw

    def img(self, x, y, im, back):
        """QOI draw: alpha mixed against back colour (st7789v_draw_qoi_ex)."""
        im = im.convert('RGBA')
        bgim = Image.new('RGBA', im.size, rgb(back) + (255,))
        bgim.alpha_composite(im)
        arr = np.asarray(bgim.convert('RGB'))
        self.a[y:y + im.height, x:x + im.width] = arr

    def save(self, name):
        q = self.a.copy()
        q = ((q >> 3) << 3) | (q >> 5)  # R,B 5-bit expansion (approx for G too, fixed below)
        g = self.a[..., 1]
        q[..., 1] = ((g >> 2) << 2) | (g >> 6)
        im = Image.fromarray(q)
        im.save(OUT / f'{name}_1x.png')
        im.resize((W * 3, H * 3), Image.NEAREST).save(OUT / f'{name}_3x.png')
        return OUT / f'{name}_3x.png'


# ---------------------------------------------------------------- assets
def thumbnail(size):
    lines = (ROOT / 'sim/gcode/BUZATEST.gcode').read_text().splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith('; thumbnail_QOI begin 240x240'))
    j = next(k for k in range(i, len(lines)) if l_end(lines[k]))
    data = base64.b64decode(''.join(l[2:] for l in lines[i + 1:j]))
    a = qoi.decode(data).copy()
    # the synthetic test thumbnail has a 1 px grey frame; a real slicer render has none
    a[0, :, 3] = a[-1, :, 3] = a[:, 0, 3] = a[:, -1, 3] = 0
    return Image.fromarray(a).resize((size, size), Image.LANCZOS)


def l_end(l):
    return l.startswith('; thumbnail_QOI end')


def glyph_icon(name, size):
    """Existing 64x64 home icon with its baked grey tile keyed out (glyph only), scaled
    uniformly 64->size (keeps the set's common framing). Stand-in for a redrawn 48x48 set."""
    im = Image.open(ICON_DIR / f'{name}_64x64.png').convert('RGBA')
    a = np.asarray(im).astype(int).copy()
    rgbv = a[..., :3]
    sat = rgbv.max(axis=2) - rgbv.min(axis=2)
    val = rgbv.max(axis=2)
    # tile grey and its edge pixels: neutral and not white -> transparent
    a[..., 3] = np.where((sat < 30) & (val < 170), 0, a[..., 3])
    im = Image.fromarray(a.astype(np.uint8))
    return im.resize((size, size), Image.LANCZOS)


def icon16(name):
    p = ICON_DIR / f'{name}_16x16.png'
    if not p.exists():
        g = sorted(ICON_DIR.glob(f'{name}_*x16.png'))
        p = g[0] if g else None
    return Image.open(p).convert('RGBA') if p else None


def thumb_card(c, x, y, w, h):
    """Card in surface colour, square thumbnail of size min(w,h) centred, rounded corners."""
    n = min(w, h)
    c.fill((x, y, w, h), T['surface'])
    c.img(x + (w - n) // 2, y + (h - n) // 2, thumbnail(n), T['surface'])
    c.corners((x, y, w, h), 5)


# ---------------------------------------------------------------- shared chrome
def header(c, title, icon='home_shape'):
    ic = icon16(icon)
    if ic:
        c.img(8, 4, ic, T['bg'])
    c.text(30, 6, title, SMALL, T['text'], T['bg'])
    for x, n in ((292, 'usb'), (268, 'lan')):  # status icons right (USB 20x16, LAN)
        i = icon16(n)
        if i:
            c.img(x, 4, i, T['bg'])


FOOT = [  # row 1, row 2 : (icon, text, colour token)
    [('nozzle', '215/215', 'text'), ('heatbed', '60/60', 'text'), ('z_axis', '2.20', 'text'), ('speed', '100%', 'text')],
    [('spool', 'PETG', 'text'), ('fan', '85%', 'text'), ('turbine', '100%', 'text'), ('filament_sensor', 'OK', 'text')],
]


def footer(c, foot=FOOT):
    c.hline(0, W, 204, T['divider'])
    for r, row in enumerate(foot):
        y = 206 + r * 18
        for k, (ic, txt, col) in enumerate(row):
            x = 8 + k * 78
            i = icon16(ic)
            if i is None:
                p = list(ICON_DIR.glob(f'{ic}_*x16.png'))
                i = Image.open(p[0]).convert('RGBA') if p else None
            if i:
                c.img(x, y, i, T['bg'])
            c.text(x + 20, y + 2, txt, SMALL, T[col], T['bg'])


def button(c, r, label, focused=False, font=None, fg=None):
    font = font or NORMAL
    c.rrect(r, T['focus'] if focused else T['surface'])
    x, y, w, h = r
    col = T['text'] if focused or fg is None else fg
    c.text(x, y + (h - font.h) // 2, label, font, col, T['focus'] if focused else T['surface'],
           align='center', width=w)


def bar(c, x, y, w, h, frac, col=None):
    c.rrect((x, y, w, h), T['surface2'], rad=h // 2)
    fw = max(h, int(w * frac))
    c.rrect((x, y, fw, h), col or T['accent'], rad=h // 2, bg=T['surface2'])
    # restore outer corners of the fill's left end against the screen bg
    c.rrect((x, y, h, h), col or T['accent'], rad=h // 2)
    c.fill((x + h // 2, y, h - h // 2, h), col or T['accent'])


# ---------------------------------------------------------------- screens
def printing_A(status=None):
    """A: card 120x120 thumbnail + info column + 3 text buttons."""
    c = Canvas()
    header(c, 'Printing', 'print')
    thumb_card(c, 8, 32, 120, 120)
    X, R = 140, 312
    c.text(X, 32, 'BUZATEST', NORMAL, T['text'], T['bg'])
    if status:
        c.text(X, 52, status, SMALL, T['warn'], T['bg'])
    else:
        c.text(X, 52, 'Printing', SMALL, T['text2'], T['bg'])
    # hero row: remaining time (the One Thing) left, percent right
    c.text(X, 87, '25 min left', NORMAL, T['text'], T['bg'])
    c.text(R, 87, '37%', NORMAL, T['accent'], T['bg'], align='right')
    bar(c, X, 111, R - X, 6, 0.37)
    c.text(X, 139, 'Elapsed', SMALL, T['text2'], T['bg'])
    c.text(R, 139, '14 min', SMALL, T['text'], T['bg'], align='right')
    button(c, (8, 164, 96, 32), 'Tune')
    button(c, (112, 164, 96, 32), 'Pause', focused=True)
    button(c, (216, 164, 96, 32), 'Stop', fg=T['error'] + 0x202020)
    footer(c)
    return c


def printing_B():
    """B: big 160x160 thumbnail, right column like the PS3 right panel."""
    c = Canvas()
    header(c, 'Printing', 'print')
    thumb_card(c, 8, 32, 164, 164)
    X, R = 184, 312
    c.text(X, 32, 'BUZATEST', NORMAL, T['text'], T['bg'])
    c.text(X, 52, 'Printing', SMALL, T['text2'], T['bg'])
    c.text(X, 74, '37%', NORMAL, T['text'], T['bg'])
    c.text(R, 74, '25m', NORMAL, T['text'], T['bg'], align='right')
    bar(c, X, 96, R - X, 6, 0.37)
    c.text(X, 108, 'Elapsed', SMALL, T['text2'], T['bg'])
    c.text(R, 108, '14m', SMALL, T['text'], T['bg'], align='right')
    rows = [('Tune', False, None), ('Pause', True, None), ('Stop', False, T['error'] + 0x202020)]
    for k, (lab, f, fg) in enumerate(rows):
        button(c, (X, 128 + k * 24, R - X, 20), lab, focused=f, font=SMALL, fg=fg)
    footer(c)
    return c


def printing_C():
    """C: watchOS-style glance, 96x96 thumbnail + big custom digits + full-width bar."""
    c = Canvas()
    header(c, 'Printing', 'print')
    thumb_card(c, 8, 32, 96, 96)
    X, R = 116, 312
    c.text(X, 32, 'BUZATEST', NORMAL, T['text'], T['bg'])
    big_digits(c, X, 60, '37%', T['text'])
    c.text(R, 74, '25 min', NORMAL, T['text'], T['bg'], align='right')
    c.text(X, 110, 'Waiting for hotend', SMALL, T['warn'], T['bg'])
    c.text(R, 96, 'remaining', SMALL, T['text2'], T['bg'], align='right')
    bar(c, 8, 140, 304, 6, 0.37)
    c.text(8, 152, 'Elapsed 14 min', SMALL, T['text2'], T['bg'])
    button(c, (8, 172, 96, 24), 'Tune', font=SMALL)
    button(c, (112, 172, 96, 24), 'Pause', focused=True, font=SMALL)
    button(c, (216, 172, 96, 24), 'Stop', font=SMALL, fg=T['error'] + 0x202020)
    footer(c)
    return c


BIG_SRC = Image.open(FONT_DIR / 'LiberationMono-bold_30x53.png').convert('L')


def big_digits(c, x, y, s, col, w=18, h=32):
    """Proposed custom digit set 18x32 (16 glyphs '0-9 % . - :'), here downsampled from the
    FW's own LiberationMono-bold 30x53 source PNG - roughly what a generated set would be."""
    bgc, fgc = np.array(rgb(T['bg'])), np.array(rgb(col))
    for ch in s:
        code = ord(ch) - 0x20
        r, cc = divmod(code, 16)
        g = BIG_SRC.crop((cc * 30, r * 53, cc * 30 + 30, r * 53 + 53))
        g = Image.eval(g, lambda v: 255 - v)
        bb = (0, 6, 30, 53 - 3)  # trim empty top/bottom rows of the 53 px cell
        g = g.crop(bb).resize((w, h), Image.LANCZOS)
        a = np.asarray(g).astype(float) / 255
        a = np.round(a * 15) / 15  # 4-bit coverage like the FW fonts
        c.a[y:y + h, x:x + w] = (bgc + (fgc - bgc) * a[..., None]).astype(np.uint8)
        x += w


def home(focus=0):
    c = Canvas()
    header(c, 'BUZA MK2.7', 'home_shape')
    items = [('print', 'Print'), ('preheat', 'Preheat'), ('spool', 'Filament'),
             ('calibrate', 'Calibrate'), ('settings', 'Settings'), ('info', 'Info')]
    for k, (ic, lab) in enumerate(items):
        col, row = k % 3, k // 3
        x, y = 8 + col * 104, 32 + row * 86
        f = k == focus
        bgc = T['focus'] if f else T['surface']
        c.rrect((x, y, 96, 78), bgc)
        c.img(x + 24, y + 8, glyph_icon(ic, 48), bgc)
        c.text(x, y + 59, lab, SMALL, T['text'], bgc, align='center', width=96)
    footer(c, [FOOT[0], [('spool', 'PETG', 'text'), ('fan', '0%', 'text2'), ('turbine', '0%', 'text2'), ('filament_sensor', 'OK', 'text')]])
    return c


def menu():
    c = Canvas()
    header(c, 'Settings', 'settings')
    rows = [('temperature', 'Temperature', ''), ('move', 'Move Axis', ''), ('spool', 'Filament', ''),
            ('fan', 'Fan speed', '85%'), ('lan', 'Network', 'Ethernet'), ('language', 'Language', 'English')]
    for k, (ic, lab, val) in enumerate(rows):
        y = 24 + k * 30
        f = k == 1
        bgc = T['focus'] if f else T['bg']
        if f:
            c.rrect((4, y + 1, 312, 28), bgc)
        elif k > 0 and k != 2:
            c.hline(36, 316, y, T['divider'])
        i = icon16(ic)
        if i:
            c.img(12, y + 7, i, bgc)
        c.text(36, y + 6, lab, NORMAL, T['text'], bgc)
        if val:
            c.text(308, y + 8, val, SMALL, T['text2'] if not f else T['text'], bgc, align='right')
    footer(c)
    return c


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    made = []
    made.append(printing_A().save('printing_A_card'))
    made.append(printing_A('Waiting for hotend').save('printing_A_card_waiting'))
    made.append(printing_B().save('printing_B_hero'))
    made.append(printing_C().save('printing_C_glance'))
    made.append(home(0).save('home'))
    made.append(menu().save('menu'))
    for m in made:
        print(m)

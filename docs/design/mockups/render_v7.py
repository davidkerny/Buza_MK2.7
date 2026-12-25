#!/usr/bin/env python3
"""v7: slicer-like thumbnail background (APPROXIMATION of PrusaSlicer 2.9 GUI thumbnail: dark scene bg,
grey custom-bed plate, light grid lines in perspective) + pre-print screen mockup.
Replace approx_thumb() with a real QOI from a G-code sliced in the PrusaSlicer GUI as soon as we have one.
"""
import base64
import numpy as np
import qoi
from PIL import Image, ImageDraw

import render_mockups_v2 as v
from render_mockups_v2 import T, Canvas, NORMAL, SMALL, ROOT, OUT, button, footer1x4, bar, rgb
import render_mockups as m


def cube_rgba(size='220x124'):
    L = (ROOT / 'sim/gcode/CUBE.gcode').read_text().splitlines()
    i = next(k for k, l in enumerate(L) if l.startswith(f'; thumbnail_QOI begin {size}'))
    j = next(k for k in range(i, len(L)) if L[k].startswith('; thumbnail_QOI end'))
    a = qoi.decode(base64.b64decode(''.join(l[2:] for l in L[i + 1:j]))).astype(int)
    rgbv = a[..., :3]
    white = (rgbv.min(axis=2) > 235)
    a[..., 3] = np.where(white | (a[..., 3] < 128), 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def approx_thumb(w=220, h=124, ss=4):
    W, H = w * ss, h * ss
    im = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):  # scene background gradient
        t = y / H
        c = tuple(int(a + (b - a) * t) for a, b in zip((0x2B, 0x30, 0x38), (0x48, 0x4E, 0x58)))
        d.line([(0, y), (W, y)], fill=c)
    # bed plane in a simple perspective from front-right-above (like the default slicer view)
    import math
    yaw, pitch, f = math.radians(-35), math.radians(35), 3.4

    def P(x, y):  # bed coords -1..1
        X = x * math.cos(yaw) - y * math.sin(yaw)
        Y = x * math.sin(yaw) + y * math.cos(yaw)
        Zc = Y * math.sin(pitch) + 2.6
        Yc = Y * math.cos(pitch)
        return (W / 2 + X / Zc * f * W / 2, H * 0.62 - Yc / Zc * f * W / 2)
    corners = [P(-1, -1), P(1, -1), P(1, 1), P(-1, 1)]
    d.polygon(corners, fill=(0x5A, 0x5E, 0x66))
    n = 18
    for k in range(n + 1):
        t = -1 + 2 * k / n
        d.line([P(t, -1), P(t, 1)], fill=(0xA8, 0xB0, 0xBA), width=ss)
        d.line([P(-1, t), P(1, t)], fill=(0xA8, 0xB0, 0xBA), width=ss)
    im = im.resize((w, h), Image.LANCZOS).convert('RGBA')
    cube = cube_rgba()
    im.alpha_composite(cube, ((w - cube.width) // 2, (h - cube.height) // 2))
    return im


def thumb_crop_img(c, im, x, y, w, h):
    l, t = (im.width - w) // 2, (im.height - h) // 2
    c.img(x, y, im.crop((l, t, l + w, t + h)), T['bg'])


def printing_real():
    c = v.printing()
    thumb_crop_img(c, approx_thumb(), 8, 32, 136, 124)
    return c


def preprint(focus=0):
    c = Canvas()
    m.header(c, 'BUZATEST_0.2mm_PETG.gcode', 'print')
    thumb_crop_img(c, approx_thumb(), 8, 32, 220, 124)  # full 220x124 preview, no crop
    X, R = 236, 312
    rows = (('Print time', '1h 23m'), ('Material', 'PETG'), ('Used', '12.4 g'))
    for k, (lab, val) in enumerate(rows):
        y = 32 + k * 42
        c.text(X, y, lab, SMALL, T['text2'], T['bg'])
        c.text(X, y + 16, val, NORMAL if k == 0 else SMALL, T['text'], T['bg'])
    for k, lab in enumerate(('Back|Back', 'Resume|Print')):  # back always left, go-forward right
        button(c, (8 + k * 156, 168, 148, 40), lab, focused=(k == 1 - focus))
    footer1x4(c, (('nozzle', '24°C'), ('heatbed', '23°C'), ('spool', 'PETG'), ('speed', '100%')))
    return c


v.ICONS16['Back'] = None
_back = Image.new('L', (64, 64), 0)
ImageDraw.Draw(_back).line([(40, 10), (18, 32), (40, 54)], 255, 10, joint='curve')
_a = _back.resize((16, 16), Image.LANCZOS)
v.ICONS16['Back'] = Image.new('RGBA', (16, 16), (255, 255, 255, 0))
v.ICONS16['Back'].putalpha(_a)

if __name__ == '__main__':
    from PIL import ImageFont
    shots = [('Pre-print (USB stick inserted / file picked / uploaded)', preprint(0)), ('Printing', printing_real())]
    fnt = ImageFont.load_default(size=28)
    s = Image.new('RGB', (1960, 790), (40, 40, 40))
    dd = ImageDraw.Draw(s)
    for k, (lab, cv) in enumerate(shots):
        n = f'v7_{k}'
        cv.save(n)
        dd.text((k * 990 + 4, 8), lab, fill='white', font=fnt)
        s.paste(Image.open(OUT / f'{n}_1x.png').resize((960, 720), Image.NEAREST), (k * 990, 50))
    s.save(OUT / 'v7_preprint_printing.png')
    approx_thumb().save(OUT / 'v7_thumb_220x124.png')
    print(OUT / 'v7_preprint_printing.png')

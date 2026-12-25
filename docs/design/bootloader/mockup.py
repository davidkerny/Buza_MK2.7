#!/usr/bin/env python3
"""Simulate the MINI bootloader 2.6.0 splash (logo part only) and build Buza glyphs.

Layout taken from the disassembly of the splash routine at 0x080090DE:
  font = get_font(4) (logo, 119x28 4bpp), panel 240x320 portrait, black bg assumed
  glyph 2 'MINI'     at (105,110) colour 0xF8651B (orange)   drawn 1st
  glyph 0 'ORIGINAL' at ( 16, 91) colour 0x808080 (grey)     drawn 2nd
  glyph 1 'PRUSA'    at ( 16,110) colour 0xFFFFFF (white)    drawn 3rd (overwrites x105..134 of glyph 2)
  then progress bar / 'Bootloader x.y.z' text (not simulated)
Outputs into this directory. Run: env -u PYTHONPATH -u PYTHONHOME <venv>/python mockup.py BOOTLOADER.bin
"""
import sys, struct
from PIL import Image, ImageDraw, ImageFont

HERE = sys.path[0]
W, H, BPR = 119, 28, 60
POS = {2: ((105, 110), (0xF8, 0x65, 0x1B)), 0: ((16, 91), (0x80, 0x80, 0x80)), 1: ((16, 110), (0xFF, 0xFF, 0xFF))}
ORDER = (2, 0, 1)
FONT = '/usr/share/fonts/liberation/LiberationSans-Bold.ttf'


def glyphs_from_bin(d):
    off = struct.unpack_from('<I', d, 0x1D17C + 7)[0] - 0x08000000
    out = []
    for i in range(5):
        im = Image.new('L', (W, H))
        px = im.load()
        for y in range(H):
            for x in range(W):
                b = d[off + i * H * BPR + y * BPR + x // 2]
                px[x, y] = ((b >> 4) if x % 2 == 0 else (b & 15)) * 17
        out.append(im)
    return out


def splash(glyphs):
    scr = Image.new('RGB', (240, 320), 0)
    for g in ORDER:
        (x, y), col = POS[g]
        cell = Image.new('RGB', (W, H), 0)  # glyph cell is drawn opaque (fg/bg blend)
        cell.paste(Image.new('RGB', (W, H), col), (0, 0), glyphs[g])
        scr.paste(cell, (x, y))
    return scr


def save(scr, name):
    scr.resize((480, 640), Image.NEAREST).save(f'{HERE}/{name}_portrait_x2.png')
    # how it looks on the Buza landscape mount (panel turned 90 deg; direction to be confirmed on the printer)
    scr.rotate(90, expand=True).resize((640, 480), Image.NEAREST).save(f'{HERE}/{name}_as_mounted_x2.png')


def text_fit(draw_text, box_w, box_h=28, start=40):
    for size in range(start, 6, -1):
        f = ImageFont.truetype(FONT, size)
        l, t, r, b = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), draw_text, font=f)
        if r - l <= box_w and b - t <= box_h:
            return f, (l, t, r, b)


def buza_glyphs(orig):
    """Variant A: same layout. 'BŮŽA' white in glyph 1, 'MK2.7' orange in glyph 2, 'ORIGINAL' kept."""
    g = list(orig)
    # glyph 1 visible x16..134 -> BUZA right-aligned so the pair reads as one line
    f, (l, t, r, b) = text_fit('BŮŽA', 112)
    g1 = Image.new('L', (W, H)); ImageDraw.Draw(g1).text((W - 4 - (r - l) - l, (H - (b - t)) // 2 - t), 'BŮŽA', 255, font=f)
    # glyph 2: columns 0..29 are hidden under glyph 1, usable cols 30..118 (89 px)
    f2, (l, t, r, b) = text_fit('MK2.7', 86)
    g2 = Image.new('L', (W, H)); ImageDraw.Draw(g2).text((33 - l, H - 1 - b), 'MK2.7', 255, font=f2)  # baseline-ish bottom
    g[1], g[2] = g1, g2
    return g


if __name__ == '__main__':
    d = open(sys.argv[1], 'rb').read()
    orig = glyphs_from_bin(d)
    save(splash(orig), 'splash_original_sim')
    new = buza_glyphs(orig)
    save(splash(new), 'splash_buza_A_sim')
    for i in (1, 2):
        new[i].save(f'{HERE}/buza_A_glyph{i}.png')
    print('ok')

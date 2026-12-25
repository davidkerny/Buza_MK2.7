#!/usr/bin/env python3
"""Make Bůža logo glyphs for the MINI bootloader 2.6.0 logo font (119x28, 4 bpp, 16 grey levels).

TYPOGRAPHY RULES (owner, non-negotiable):
  * Typeface = Helvetica Neue (Bold). Never substitute Arial / Liberation Sans / Nimbus / any clone.
    The script refuses to run without a real Helvetica Neue font file.
  * Proportions are never touched: one uniform font size, no horizontal/vertical squeeze or stretch.
    Text is rendered directly at its final pixel size (hinting off), not drawn big and resized.
  * BŮŽA and MK2.7 share the same font size, cap height and baseline.

Splash geometry (from the disassembly @0x080090DE, cells drawn OPAQUE, portrait coords):
  g2 'MINI'     cell x105..223 y110..137, orange, drawn FIRST
  g0 'ORIGINAL' cell x16..134  y91..118,  grey,   drawn second (rows 0..18 visible)
  g1 'PRUSA'    cell x16..134  y110..137, white,  drawn LAST -> covers g2 columns 0..29
  => BŮŽA is right-aligned in g1 so that 'BŮŽA MK2.7' reads as one line with a normal word space;
     MK2.7 starts in g2 right after column 29. The word space is taken from the font itself.
  g3 'i3 MK4' is never drawn by the MINI: free for a hantec word (ŠALINA).
Pepík Cajzl sets his posters in Arial and stretches them to fit the tram window.

Usage: bl_make_glyphs.py --font /path/HelveticaNeue-Bold.otf OUTDIR
"""
import argparse, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 119, 28
BASELINE = 26          # baseline row inside the 28 px cell (row 27 left for antialias of the baseline)
TOP_ROOM = 0           # first usable row (accents of Ů/Ž must not go above it)


def check_font(path):
    f = ImageFont.truetype(path, 40)
    fam, style = f.getname()
    if 'helvetica neue' not in fam.lower():
        sys.exit(f'refusing: font family is "{fam}", not Helvetica Neue (no substitutes, ever)')
    return fam, style


def cap_height(path, size):
    f = ImageFont.truetype(path, size)
    bb = f.getbbox('H', anchor='ls')  # relative to the baseline
    return -bb[1]


def size_for(path, words):
    """Largest single size at which every word (incl. accents) fits between TOP_ROOM and the baseline."""
    for size in range(60, 8, -1):
        f = ImageFont.truetype(path, size)
        if all(-f.getbbox(w, anchor='ls')[1] <= BASELINE - TOP_ROOM for w in words):
            return size
    sys.exit('no size fits')


def render(path, size, text, x, align='left', baseline=BASELINE):
    """Text at final size, uniform scale only, baseline at `baseline`. x = left or right ink edge."""
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.BASIC)
    cell = Image.new('L', (W + 200, H), 0)
    d = ImageDraw.Draw(cell)
    l, t, r, b = d.textbbox((0, baseline), text, font=f, anchor='ls')
    ox = x - l if align == 'left' else x - r
    d.text((ox + 100, baseline), text, 255, font=f, anchor='ls')
    cell = cell.crop((100, 0, 100 + W, H))
    return cell.point(lambda v: ((v + 8) // 17) * 17)  # 16 grey levels of the 4-bpp font


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--font', required=True, help='Helvetica Neue Bold .otf/.ttf')
    ap.add_argument('--font-original', help='Helvetica Neue cut for ORIGINAL (default = --font)')
    ap.add_argument('--original-to-buza', action='store_true', help='ORIGINAL not wider than BŮŽA (both edges flush)')
    ap.add_argument('out')
    a = ap.parse_args()
    fam, style = check_font(a.font)
    fo = a.font_original or a.font
    check_font(fo)
    os.makedirs(a.out, exist_ok=True)

    size = size_for(a.font, ['BŮŽA', 'MK2.7', 'ŠALINA'])
    f = ImageFont.truetype(a.font, size)
    space = round(f.getlength(' '))
    mk_left = 30 + 0                        # first visible column of g2 (cell x105 + 30 = x135)
    # g1 right edge (cell x16) so that the gap to MK2.7 = one word space: g1 col c -> x16+c, g2 col k -> x105+k
    buza_right = (105 + mk_left) - space - 16 - 1
    # ORIGINAL (g0, cell x16 y91, only rows 0..18 visible: g1 covers y110+): left edge flush with the B of BŮŽA,
    # right edge inside the cell, baseline a few px above the Ů ring. One uniform size, the largest that fits.
    b_left = render(a.font, size, 'BŮŽA', buza_right, 'right').getbbox()[0]
    o_base = 16
    for osize in range(size, 6, -1):
        fo_ = ImageFont.truetype(fo, osize)
        l, t, r, b = fo_.getbbox('ORIGINAL', anchor='ls')
        right_lim = (render(a.font, size, 'BŮŽA', buza_right, 'right').getbbox()[2] - 1) if a.original_to_buza else 118
        if r - l <= right_lim - b_left and o_base + t >= 1:
            break
    jobs = {
        'g0_ORIGINAL': render(fo, osize, 'ORIGINAL', b_left, 'left', baseline=o_base),
        'g1_BUZA_diacritics': render(a.font, size, 'BŮŽA', buza_right, 'right'),
        'g2_MK2.7': render(a.font, size, 'MK2.7', mk_left, 'left'),
        'g3_SALINA': render(a.font, size, 'ŠALINA', 118, 'right'),
    }
    for name, im in jobs.items():
        im.save(f'{a.out}/{name}_119x28.png')
        im.resize((W * 4, H * 4), Image.NEAREST).save(f'{a.out}/{name}_119x28_x4.png')
        print(name, 'ink', im.getbbox())
    print(f'ORIGINAL: {ImageFont.truetype(fo, 10).getname()[1]} {osize}px, cap {cap_height(fo, osize)}px, left col {b_left}')
    print(f'{fam} {style}: size {size}px, cap height {cap_height(a.font, size)}px, word space {space}px')


if __name__ == '__main__':
    main()

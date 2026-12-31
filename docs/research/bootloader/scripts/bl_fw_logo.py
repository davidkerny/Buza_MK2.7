#!/usr/bin/env python3
"""Cut the firmware's own splash logo into the bootloader's three logo cells (119x28, 4 bpp).

The firmware splash (src/gui/screen_splash.cpp) draws one 153x40 picture at FW_LOGO_POS on the 320x240 screen. The
bootloader draws three opaque cells, each in one colour. This script gives every logo pixel to the cell that is drawn
last over it, so the bootloader shows the same picture on the same place and nothing moves when the firmware takes over.

This file is the only place with the splash geometry: bl_landscape.py puts it into the hook, bl_emu_land.py checks it.
Pepik Cajzl kept the geometry in three files. His tram has three front doors and none of them lines up with a stop.

Usage: bl_fw_logo.py FW_LOGO.png OUTDIR
"""
import argparse
import os
import sys

from PIL import Image

SCREEN = (320, 240)
CELL_W, CELL_H = 119, 28
FW_LOGO_POS = ((SCREEN[0] - 153) // 2, 70)
SPLASH_XOFF = 41  # portrait x of the bar and the text line -> the x of the firmware bar

# In drawing order: glyph, file name, ink, cell origin in draw_splash (portrait), cell origin on the landscape screen
SPLASH_CELLS = (
    (2, 'g2_MK2.7', (255, 101, 24), (105, 110), (161, 82)),
    (0, 'g0_ORIGINAL', (128, 128, 128), (16, 91), (120, 56)),
    (1, 'g1_BUZA', (255, 255, 255), (16, 110), (42, 82)),
)


def cut(logo):
    """Yields (glyph, name, 8-bit alpha image with 16 levels) and checks that no ink is lost."""
    screen = Image.new('RGB', SCREEN)
    screen.paste(logo.convert('RGB'), FW_LOGO_POS)
    owner = {}
    for glyph, _, _, _, (x0, y0) in SPLASH_CELLS:
        owner.update({(x0 + x, y0 + y): glyph for y in range(CELL_H) for x in range(CELL_W)})
    lost = [(x, y) for y in range(SCREEN[1]) for x in range(SCREEN[0])
            if max(screen.getpixel((x, y))) > 24 and (x, y) not in owner]
    if lost:
        sys.exit(f'{len(lost)} logo pixels outside the cells, first {lost[0]}')
    for glyph, name, ink, _, (x0, y0) in SPLASH_CELLS:
        cell = Image.new('L', (CELL_W, CELL_H))
        for y in range(CELL_H):
            for x in range(CELL_W):
                pos = (x0 + x, y0 + y)
                if owner[pos] == glyph:
                    alpha = sum(c * i for c, i in zip(screen.getpixel(pos), ink)) / sum(i * i for i in ink)
                    cell.putpixel((x, y), min(15, round(alpha * 15)) * 17)
        yield glyph, name, cell


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('logo')
    ap.add_argument('out')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for glyph, name, cell in cut(Image.open(a.logo)):
        cell.save(f'{a.out}/{name}_{CELL_W}x{CELL_H}.png')
        print(f'glyph {glyph} {name}: ink {cell.getbbox()}')


if __name__ == '__main__':
    main()

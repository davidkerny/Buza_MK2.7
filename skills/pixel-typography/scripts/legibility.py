"""How easily two letters are mixed up:  python legibility.py  -> the closest pairs, and a picture specimen.png

Two letters are laid over each other at the best shift and slightly blurred, as an eye sees them from half a metre.
0 = the same, 1 = nothing in common. Under 0.06 people do mix them up."""
from itertools import combinations

import numpy as np
from PIL import Image

LETTERS = [chr(c) for c in range(0x21, 0x7F)]


def cell(g, levels=3):
    h, w = g.pixels.shape
    a = np.zeros((g.top + h + 4, 40))
    a[g.top + 1:g.top + 1 + h, 4:4 + w] = g.pixels / levels
    for axis in (0, 1):
        a = 0.25 * np.roll(a, 1, axis) + 0.5 * a + 0.25 * np.roll(a, -1, axis)
    out = np.zeros((40, 40))
    out[:a.shape[0]] = a[:40]
    return out


def distance(a, b):
    return min(np.abs(a - np.roll(b, s, 1)).sum() for s in range(-3, 4)) / (a.sum() + b.sum())


def closest(glyphs, count=20):
    cells = {c: cell(glyphs[c]) for c in LETTERS if c in glyphs}
    return sorted((round(float(distance(cells[a], cells[b])), 3), a + b) for a, b in combinations(cells, 2))[:count]


def draw(im, glyphs, x, y, text):
    for c in text:
        g = glyphs.get(c) or glyphs["?"]
        if g.pixels.size:
            m = Image.fromarray((g.pixels * 85).astype(np.uint8))
            im.paste(Image.new("RGB", m.size, (255, 255, 255)), (x + g.left, y + g.top), m)
        x += g.advance
    return x


if __name__ == "__main__":
    import pen
    glyphs = pen.small()
    print(" ".join(f"{pair} {d:.2f}" for d, pair in closest(glyphs)))
    lines = ["ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz", "0123456789 .,:;!?\"%&@#$*+-=_()[]{}<>/", "Il1| O0Q 8B6 5S 2Z rn m cl d vv w", "0\u00b0C 0m 0s 215/215\u00b0C 100% 0.59mm 12:34", "G1 X125.400 Y80.125 E0.0345 ; bed"]
    im = Image.new("RGB", (240, 15 * len(lines) + 4))
    for i, s in enumerate(lines):
        draw(im, glyphs, 3, 2 + 15 * i, s)
    im.resize((im.width * 4, im.height * 4), Image.NEAREST).save("specimen.png")

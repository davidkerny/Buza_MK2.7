"""Small letters, drawn with a pen: straight strokes run exactly through the middle of pixels, so they are sharp, curves and
diagonals are computed 16 times finer, so they are smooth. Proportions of Helvetica, I with serifs and l with a foot to be told apart.

x and y in pixels from the left edge and from the top of the line. Rows: capitals 1-9, small letters 3-9, tails to 12."""
from functools import lru_cache

import numpy as np

import fit
import signs
from charset import CHARS

FINE = 16
PEN, CURVE, SLANT = 1.0, 1.18, 1.12  # a grey edge looks thinner, so what is not straight gets a bit more
ROUND = 2.25  # 2 = ellipse, more = squarer
DIGIT, SPACE = 7, 4  # widths


def line(*points):
    p = list(zip(points[::2], points[1::2]))
    straight = all(a[0] == b[0] or a[1] == b[1] for a, b in zip(p, p[1:]))
    return p, PEN if straight else SLANT


def arc(cx, cy, rx, ry, start, end, power=ROUND):
    """Angles: 0 right, 90 down, 180 left, 270 up. The direction is from start to end"""
    t = np.radians(np.linspace(start, end, max(int(abs(end - start) / 6), 2)))
    c, s = np.cos(t), np.sin(t)
    x = cx + rx * np.sign(c) * np.abs(c) ** (2 / power)
    y = cy + ry * np.sign(s) * np.abs(s) ** (2 / power)
    return list(zip(x, y)), CURVE


def ring(cx, cy, rx, ry):
    return arc(cx, cy, rx, ry, 0, 360)


STEM = line(.5, 1, .5, 10)
DRAWN = {
    "a": (5, [line(4.5, 5.5, 4.5, 10), arc(2.5, 5.5, 2, 2, 205, 360), line(4.5, 6.5, 2.4, 6.5), arc(2.4, 8, 1.9, 1.5, 270, 90), arc(2.4, 7.6, 2.1, 1.9, 90, 0)]),
    "b": (6, [STEM, ring(3, 6.5, 2.5, 3)]),
    "c": (5, [arc(2.9, 6.5, 2.4, 3, 48, 312)]),
    "d": (6, [line(5.5, 1, 5.5, 10), ring(3, 6.5, 2.5, 3)]),
    "e": (6, [arc(3, 6.5, 2.5, 3, 38, 360), line(.5, 6.5, 5.5, 6.5)]),
    "f": (4, [line(1.5, 3, 1.5, 10), arc(3.4, 3.2, 1.9, 1.7, 180, 270), line(3.4, 1.5, 4, 1.5), line(0, 3.5, 4, 3.5)]),
    "g": (6, [line(5.5, 3, 5.5, 10.8), ring(3, 6.5, 2.5, 3), arc(3, 10.8, 2.5, 1.7, 0, 150)]),
    "h": (5, [STEM, arc(2.5, 5.5, 2, 2, 180, 360), line(4.5, 5.5, 4.5, 10)]),
    "i": (1, [line(.5, 3, .5, 10), line(.5, 1, .5, 2)]),
    "j": (2, [line(1.5, 3, 1.5, 11), arc(.1, 11, 1.4, 1.5, 0, 90), line(1.5, 1, 1.5, 2)]),
    "k": (5, [STEM, line(4.5, 3, .9, 7.3), line(2.2, 5.8, 4.7, 10)]),
    "l": (2, [line(.5, 1, .5, 8.6), arc(1.6, 8.5, 1.1, 1, 180, 90), line(1.6, 9.5, 2, 9.5)]),
    "m": (9, [line(.5, 3, .5, 10), arc(2.5, 5.5, 2, 2, 180, 360), line(4.5, 5.5, 4.5, 10), arc(6.5, 5.5, 2, 2, 180, 360), line(8.5, 5.5, 8.5, 10)]),
    "n": (5, [line(.5, 3, .5, 10), arc(2.5, 5.5, 2, 2, 180, 360), line(4.5, 5.5, 4.5, 10)]),
    "o": (6, [ring(3, 6.5, 2.5, 3)]),
    "p": (6, [line(.5, 3, .5, 13), ring(3, 6.5, 2.5, 3)]),
    "q": (6, [line(5.5, 3, 5.5, 13), ring(3, 6.5, 2.5, 3)]),
    "r": (4, [line(.5, 3, .5, 10), arc(2.9, 5.8, 2.4, 2.3, 180, 285)]),
    "s": (5, [arc(2.5, 5, 1.9, 1.5, -25, -270), arc(2.5, 8, 2, 1.5, -90, 155)]),
    "t": (4, [line(1.5, 1, 1.5, 8), arc(3.1, 7.9, 1.6, 1.6, 180, 90), line(3.1, 9.5, 4, 9.5), line(0, 3.5, 4, 3.5)]),
    "u": (5, [line(.5, 3, .5, 7.5), arc(2.5, 7.5, 2, 2, 180, 0), line(4.5, 3, 4.5, 10)]),
    "v": (5, [line(.4, 2.8, 2.5, 9.9, 4.6, 2.8)]),
    "w": (9, [line(.5, 2.8, 2.5, 9.9, 4.5, 3.1, 6.5, 9.9, 8.5, 2.8)]),
    "x": (5, [line(.3, 2.8, 4.7, 10.2), line(4.7, 2.8, .3, 10.2)]),
    "y": (5, [line(.4, 2.8, 2.6, 9.8), line(4.6, 2.8, 2.2, 11.1), arc(.9, 10.9, 1.35, 1.6, 10, 90), line(.9, 12.5, .2, 12.5)]),
    "z": (5, [line(0, 3.5, 5, 3.5), line(4.5, 3.7, .5, 9.3), line(0, 9.5, 5, 9.5)]),
    "A": (7, [line(.2, 10.2, 3.5, .8, 6.8, 10.2), line(1.5, 6.5, 5.5, 6.5)]),
    "B": (6, [STEM, line(.5, 1.5, 3.1, 1.5), arc(3.1, 3.5, 2, 2, 270, 450), line(.5, 5.5, 3.3, 5.5), arc(3.3, 7.5, 2.2, 2, 270, 450), line(3.3, 9.5, .5, 9.5)]),
    "C": (7, [arc(3.7, 5.5, 3.2, 4, 42, 318)]),
    "D": (7, [STEM, line(.5, 1.5, 2.6, 1.5), arc(2.6, 5.5, 3.9, 4, 270, 450), line(2.6, 9.5, .5, 9.5)]),
    "E": (6, [STEM, line(0, 1.5, 6, 1.5), line(0, 5.5, 5, 5.5), line(0, 9.5, 6, 9.5)]),
    "F": (6, [STEM, line(0, 1.5, 6, 1.5), line(0, 5.5, 5, 5.5)]),
    "G": (7, [arc(3.6, 5.5, 3.1, 4, 25, 318), line(4, 5.5, 7, 5.5), line(6.5, 5.5, 6.5, 10)]),
    "H": (7, [STEM, line(6.5, 1, 6.5, 10), line(.5, 5.5, 6.5, 5.5)]),
    "I": (3, [line(1.5, 1, 1.5, 10), line(0, 1.5, 3, 1.5), line(0, 9.5, 3, 9.5)]),
    "J": (5, [line(4.5, 1, 4.5, 7.3), arc(2.5, 7.3, 2, 2.2, 0, 180)]),
    "K": (6, [STEM, line(5.6, .9, .9, 6.6), line(2.3, 4.9, 5.8, 10.2)]),
    "L": (5, [STEM, line(0, 9.5, 5, 9.5)]),
    "M": (9, [STEM, line(8.5, 1, 8.5, 10), line(.6, .9, 4.5, 9.8, 8.4, .9)]),
    "N": (7, [STEM, line(6.5, 1, 6.5, 10), line(.6, .9, 6.4, 10.1)]),
    "O": (8, [ring(4, 5.5, 3.5, 4)]),
    "P": (6, [STEM, line(.5, 1.5, 3.1, 1.5), arc(3.1, 4, 2.4, 2.5, 270, 450), line(3.1, 6.5, .5, 6.5)]),
    "Q": (8, [ring(4, 5.5, 3.5, 4), line(4.7, 7.2, 7.6, 10.6)]),
    "R": (6, [STEM, line(.5, 1.5, 3.1, 1.5), arc(3.1, 3.5, 2.2, 2, 270, 450), line(.5, 5.5, 3.1, 5.5), line(3.2, 5.6, 5.6, 10.2)]),
    "S": (6, [arc(3, 3.5, 2.4, 2, -25, -270), arc(3, 7.5, 2.5, 2, -90, 155)]),
    "T": (7, [line(0, 1.5, 7, 1.5), line(3.5, 1, 3.5, 10)]),
    "U": (7, [line(.5, 1, .5, 6.5), arc(3.5, 6.5, 3, 3, 180, 0), line(6.5, 1, 6.5, 6.5)]),
    "V": (7, [line(.3, .8, 3.5, 9.9, 6.7, .8)]),
    "W": (11, [line(.4, .8, 2.9, 9.9, 5.5, 1.1, 8.1, 9.9, 10.6, .8)]),
    "X": (7, [line(.4, .8, 6.6, 10.2), line(6.6, .8, .4, 10.2)]),
    "Y": (7, [line(.3, .8, 3.5, 6, 6.7, .8), line(3.5, 5.7, 3.5, 10)]),
    "Z": (6, [line(0, 1.5, 6, 1.5), line(5.5, 1.7, .5, 9.3), line(0, 9.5, 6, 9.5)]),
    "0": (5, [ring(2.5, 5.5, 2, 4)]),
    "1": (5, [line(2.5, 1, 2.5, 10), line(.3, 3.4, 2.4, 1.7), line(0, 9.5, 5, 9.5)]),  # the foot fills the hole a thin digit would leave
    "2": (5, [arc(2.5, 3.6, 2, 2.1, 190, 375), line(4.4, 4.2, 3.5, 5.9, 1.2, 7.9, .5, 9.5), line(0, 9.5, 5, 9.5)]),
    "3": (5, [arc(2.4, 3.5, 1.9, 2, 200, 450), line(1.7, 5.5, 2.4, 5.5), arc(2.4, 7.5, 2.1, 2, 270, 520)]),
    "4": (5, [line(3.5, 1, 3.5, 10), line(3.4, 1.1, .5, 7.3), line(0, 7.5, 5, 7.5)]),
    "5": (5, [line(.8, 1.5, 4.7, 1.5), line(1, 1.2, .7, 5.6), arc(2.4, 7, 2.1, 2.5, 215, 515)]),
    "6": (5, [ring(2.5, 7.25, 2, 2.25), arc(2.8, 5.5, 2.3, 4, 180, 305)]),
    "7": (5, [line(0, 1.5, 5, 1.5), line(4.5, 1.7, 2.7, 5.4, 1.8, 10.1)]),
    "8": (5, [ring(2.5, 3.5, 1.85, 2), ring(2.5, 7.5, 2, 2)]),
    "9": (5, [ring(2.5, 3.75, 2, 2.25), arc(2.2, 5.5, 2.3, 4, 0, 125)]),
    "(": (3, [arc(3.3, 6.5, 2.8, 6.2, 118, 242, 2)]), ")": (3, [arc(-.3, 6.5, 2.8, 6.2, 62, -62, 2)]),
    "/": (4, [line(.3, 10.3, 3.7, .7)]), "\\": (4, [line(.3, .7, 3.7, 10.3)]),
    "?": (5, [arc(2.5, 3.5, 2, 2, 190, 385), line(4.2, 4.5, 2.8, 6, 2.5, 7.2), line(2.5, 8.6, 2.5, 10)]),
    "%": (7, [ring(1.6, 2.9, 1.3, 1.5), ring(5.4, 8.1, 1.3, 1.5), line(.2, 6.6, 6.8, 4.4)]),
    "°": (4, [ring(2, 2.6, 1.45, 1.45)]),
    "&": (7, [arc(2.9, 3, 1.5, 1.6, 90, 400), line(4, 4, 1.6, 5.6), arc(2.5, 7.4, 2, 2.1, 235, 20), line(1.9, 3.9, 6.4, 10.2), line(4.45, 7.9, 5.6, 5.4)]),
    "$": (5, [arc(2.5, 3.75, 1.9, 1.75, -25, -270), arc(2.5, 7.25, 2, 1.75, -90, 155), line(2.5, 0, 2.5, 11)]),
    "ß": (6, [line(.5, 3.5, .5, 10), arc(2.7, 3.5, 2.2, 2, 180, 440), line(2.6, 5.5, 3, 5.5), arc(3, 7.5, 2.4, 2, 270, 450), line(3, 9.5, 2, 9.5)]),
    "º": (4, [ring(2, 2.6, 1.45, 1.45), line(0, 5.5, 4, 5.5)]),
    "¿": (5, [arc(2.5, 10.1, 2, 2, 10, 205), line(.8, 9.1, 2.2, 7.6, 2.5, 6.4), line(2.5, 3.6, 2.5, 5)]),
    "¡": (1, [line(.5, 3, .5, 5), line(.5, 6, .5, 12)]),
    "~": (6, [arc(1.6, 6.2, 1.2, 1, 200, 350), arc(4.3, 5.5, 1.5, 1.1, 170, 20)]),
}


def paint(width, strokes, height=13):
    """Coverage of every pixel, 0 to 1"""
    y, x = (np.mgrid[0:height * FINE, 0:width * FINE] + 0.5) / FINE
    ink = np.zeros(x.shape, bool)
    for points, pen in strokes:
        for i, ((ax, ay), (bx, by)) in enumerate(zip(points, points[1:])):
            dx, dy = bx - ax, by - ay
            length = np.hypot(dx, dy)
            if length < 1e-6:
                continue
            along = ((x - ax) * dx + (y - ay) * dy) / length
            aside = np.abs((x - ax) * dy - (y - ay) * dx) / length
            ink |= (along >= 0) & (along <= length) & (aside <= pen / 2)
            if i + 2 < len(points):  # a round joint
                ink |= (x - bx) ** 2 + (y - by) ** 2 <= pen ** 2 / 4
    return ink.reshape(height, FINE, width, FINE).mean((1, 3))


def shapes():
    """{letter: 13 rows of pixels}"""
    out = {c: np.round(paint(width, strokes) * fit.LEVELS).astype(int) for c, (width, strokes) in DRAWN.items()}
    for c, (top, text) in signs.DRAWN.items():
        p = signs.parse(text)
        out[c] = np.zeros((13, p.shape[1]), int)
        out[c][top:top + p.shape[0]] = p
    return out


@lru_cache(None)
def small():
    """{letter: Glyph}, one empty pixel between all of them, digits are equally wide"""
    letters = shapes()
    out = {" ": fit.Glyph(SPACE, 0, 0, np.zeros((0, 0), int))}
    for c in CHARS:
        if c == " ":
            continue
        p = letters[c] if c in letters else signs.compose(c, letters, fit.LEVELS)
        if p is None:
            raise SystemExit(f"no small letter {c}")
        rows, cols = np.flatnonzero(p.max(1)), np.flatnonzero(p.max(0))
        top, p = int(rows[0]), p[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
        w = p.shape[1]
        out[c] = fit.Glyph(DIGIT, (DIGIT - 1 - w) // 2, top, p) if c in "0123456789" else fit.Glyph(w + 1, 0, top, p)
    return out

"""Big letters: pictures of Helvetica fitted to the pixels of a small display.

FreeType leaves vertical strokes between two pixels, there they are grey. Here a letter is drawn 16 times bigger, its strokes get a
whole number of pixels, its top and bottom sit on pixel lines, and of all small moves and stretches to the sides the one with the
most contrast wins. Round letters stay symmetric."""
import unicodedata
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from PIL import Image, ImageFont

S = 16  # the big letter
LEVELS = 3  # 4 shades, 2 bits
SYMMETRIC = "AHIMOTUVWXYovwx08=+-:.|!'\"^_*\u00b0"  # the left half is the right one
BOTH_SIDES = "BCDEFGKLNPQRSZabcdeghkmnpqsuz235689#$%&@<>()[]{}"  # strokes or curves at both ends


@dataclass(frozen=True)
class Style:
    path: str
    em: float  # size [px]
    x_height: int  # lines of pixels above the baseline
    cap_height: int
    ascent: int  # of the whole line, nothing may be higher
    descent: int
    stem: float  # width of a vertical stroke [px], 0 = as drawn
    bar: float = 0  # the same for a horizontal one
    narrow: float = 1.0
    digit: int = 0  # advance of the digits
    track: float = 0  # more space between letters [px]


@dataclass(frozen=True)
class Glyph:
    advance: int
    left: int
    top: int  # lines from the top of the line
    pixels: np.ndarray  # 0..LEVELS


def _big(font, c):
    """Coverage 0..1 and where it starts: x from the pen, y above the baseline"""
    mask, (left, top) = font.getmask2(c, mode="L", anchor="ls")
    if not mask.size[0] or not mask.size[1]:
        return None
    a = np.frombuffer(bytes(mask), np.uint8).reshape(mask.size[1], mask.size[0]) / 255.0
    rows, cols = np.flatnonzero(a.max(1) > 0.5), np.flatnonzero(a.max(0) > 0.5)
    a = a[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
    return a, left + cols[0], -(top + rows[0])


def _stroke(a, axis):
    """Usual length of a run of ink"""
    runs = []
    lines = a if axis == 1 else a.T
    for line in lines[::4]:
        edges = np.flatnonzero(np.diff(np.concatenate([[0], line > 0.5, [0]]).astype(int)))
        runs += list(edges[1::2] - edges[::2])
    return runs


@lru_cache(None)
def _font(path, size):
    return ImageFont.truetype(path, size)


@lru_cache(None)
def _stems(style):
    """Strokes of the font as it is [1/16 px]"""
    font = _font(style.path, round(style.em * S))
    stem = np.median(_stroke(_big(font, "l")[0], 1))
    bar = np.median(_stroke(_big(font, "-")[0], 0))
    return stem, bar


def _grow(a, by, axis):
    """Makes the strokes wider (or thinner) by so many lines"""
    if by == 0:
        return a
    pad = [(0, 0), (0, 0)]
    pad[axis] = (abs(by), abs(by))
    a = np.pad(a, pad)
    shifted = [np.roll(a, i - abs(by) // 2, axis) for i in range(abs(by) + 1)]
    return np.maximum.reduce(shifted) if by > 0 else np.minimum.reduce(shifted)


def _resize(a, height, width):
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((max(width, 1), max(height, 1)), Image.BOX)) / 255.0


def _bin(a, x, y):
    """Mean of 16x16 squares, the letter starts at x, y"""
    h, w = a.shape
    big = np.zeros((-(-(y + h) // S) * S, -(-(x + w) // S) * S))
    big[y:y + h, x:x + w] = a
    return big.reshape(big.shape[0] // S, S, big.shape[1] // S, S).mean((1, 3))


def glyph(style, c):
    font = _font(style.path, round(style.em * S))
    advance = font.getlength(c) / S * style.narrow
    if c in "0123456789" and style.digit:
        advance = style.digit
    big = _big(font, c)
    if big is None:
        return Glyph(max(round(advance), 1), 0, 0, np.zeros((0, 0), int))
    a, left, top = big
    stem, bar = _stems(style)
    if c not in "%@#&":  # they have no room
        a = _grow(a, round(style.stem * S / style.narrow - stem) if style.stem else 0, 1)  # the narrowing comes later
        a = a[:, np.flatnonzero(a.max(0) > 0.5)[0]:np.flatnonzero(a.max(0) > 0.5)[-1] + 1]
    if style.bar and a.shape[0] > 3 * bar:
        by = round(style.bar * S - bar)
        a = _grow(a, by, 0)
        a = a[np.flatnonzero(a.max(1) > 0.5)[0]:np.flatnonzero(a.max(1) > 0.5)[-1] + 1]
    bottom = top - big[0].shape[0]

    # the lines every eye sees: the baseline, the top of x and of H
    tops = {name: _big(font, letter)[2] for name, letter in (("x", "x"), ("H", "H"), ("d", "d"))}
    near = 0.035 * style.em * S
    lines = {tops["x"]: style.x_height, tops["H"]: style.cap_height, tops["d"]: style.cap_height}
    scale_y = style.x_height * S / tops["x"]
    to_top = next((v * S for k, v in lines.items() if abs(top - k) < near), None)
    to_bottom = 0 if abs(bottom) < near else None
    if to_top is None:
        to_top = round(top * scale_y / S) * S if a.shape[0] > 2 * S or c in "-_=+~" else round(top * scale_y)
    to_top = min(to_top, style.ascent * S)
    if to_bottom is None:
        to_bottom = round(bottom * scale_y / S) * S if a.shape[0] > 2 * S else to_top - round(a.shape[0] * scale_y)
    to_bottom = max(to_bottom, -style.descent * S)
    if c in "-_":  # one sharp line
        to_bottom = to_top - max(round(a.shape[0] / S), 1) * S
    height = max(to_top - to_bottom, 1)

    down = style.ascent * S - to_top
    base = unicodedata.normalize("NFD", c)[0]
    ideal_width = a.shape[1] * style.narrow
    candidates = []  # (pixels wide on the big letter, where it starts)
    if base in BOTH_SIDES + SYMMETRIC:
        # both sides on the edge of a pixel, so both strokes are sharp and a round letter is not lopsided
        whole = round(ideal_width / S)
        candidates = [(w * S, 0) for w in (whole - 1, whole, whole + 1) if w > 0 and abs(w * S / ideal_width - 1) < 0.13] or [(max(whole, 1) * S, 0)]
    else:
        stretches = np.arange(0.92, 1.081, 0.01) if a.shape[1] > 2.5 * stem else (1.0,)
        candidates = [(round(ideal_width * stretch), x) for stretch in stretches for x in range(0, S, 2)]
    best = None
    for wide, x in candidates:
        p = _bin(_resize(a, height, wide), x, down % S)
        if c in SYMMETRIC:
            p = (p + p[:, ::-1]) / 2
        score = (p * p).sum() / p.sum() - 0.6 * abs(wide / ideal_width - 1) - 0.01 * (p.shape[1] * S > wide + S)
        if best is None or score > best[0]:
            best = score, p
    p = np.round(best[1] * LEVELS).astype(int)
    rows, cols = np.flatnonzero(p.max(1)), np.flatnonzero(p.max(0))
    p = p[rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
    w = p.shape[1]
    if c in "0123456789" and style.digit:
        lsb = max((style.digit - w + 1) // 2, 0)
        return Glyph(style.digit, lsb, down // S + rows[0], p)
    lsb = min(max(round(left / S * style.narrow), 1 if left > 0.5 * S * 0.06 * style.em else 0), 3)
    tight = c in "frtvyTLPVYkKA/\\,.'\""
    rsb = min(max(round(advance + (style.stem * S - stem) / S * bool(style.stem)) - lsb - w, 0 if tight else 1), 3)
    return Glyph(lsb + w + rsb, lsb, down // S + rows[0], p)


def letter(style, c):
    """glyph() and the one letter that is not as Helvetica has it: l with a foot, so nobody takes it for I"""
    g = glyph(style, c)
    if c != "l":
        return g
    h, stem = g.pixels.shape
    p = np.zeros((h, stem + 1), int)
    p[:, :stem] = g.pixels
    p[-1] = [2] + [3] * stem
    return Glyph(g.left + stem + 2, g.left, g.top, p)

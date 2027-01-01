"""Spaces between the big letters without a kerning table: whole-pixel sides of every letter, picked so that the pairs that really are
in the texts of the product are as far from each other as Helvetica wants."""
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np

import fit
from charset import CHARS

TEXTS = Path(__file__).with_name("texts.txt")  # texts of the product, one on a line: put yours there
DIGITS = "0123456789"


@lru_cache(None)
def pairs():
    words = Counter()
    for s in TEXTS.read_text(encoding="utf-8").splitlines():
        for a, b in zip(s, s[1:]):
            if a != " " and b != " ":
                words[a, b] += 1
    return words


def _edge(g, side):
    """How empty the last column is, a light one is not a full edge"""
    column = g.pixels[:, 0 if side == "left" else -1]
    return 1 - column.max() / fit.LEVELS


@lru_cache(None)
def fitted(style):
    """{letter: Glyph} with better sides"""
    glyphs = {c: fit.letter(style, c) for c in CHARS}
    font = fit._font(style.path, round(style.em * fit.S))
    stem, _ = fit._stems(style)
    grown = (style.stem - stem / fit.S) / 2 if style.stem else 0
    ideal = {}
    for c, g in glyphs.items():
        big = fit._big(font, c)
        if big is None:
            continue
        a, left, _ = big
        ideal[c] = (left / fit.S * style.narrow - grown, (font.getlength(c) - left - a.shape[1]) / fit.S * style.narrow - grown)
    sides = {c: [g.left, g.advance - g.left - g.pixels.shape[1]] for c, g in glyphs.items() if c in ideal}
    if "l" in sides:  # the foot hangs over, it has no space of its own
        ideal["l"] = (ideal["l"][0], ideal["l"][1] - 0.6)
    used = Counter({p: n for p, n in pairs().items() if p[0] in sides and p[1] in sides})
    for c in sides:  # and a bit of everything with plain letters
        for other in "nHo":
            used[c, other] += 2
            used[other, c] += 2
    empty = {c: (_edge(glyphs[c], "left"), _edge(glyphs[c], "right")) for c in sides}

    def cost(a, b):
        want = ideal[a][1] + ideal[b][0] + style.track
        have = sides[a][1] + sides[b][0] + empty[a][1] + empty[b][0]
        touching = sides[a][1] + sides[b][0] < 1
        return (have - want) ** 2 + (20 if touching else 0)
    near = {c: [] for c in sides}
    for (a, b), n in used.items():
        near[a].append((a, b, n))
        if a != b:
            near[b].append((a, b, n))
    for _ in range(12):
        changed = False
        for c in sides:
            if c in DIGITS + "%":
                continue  # columns of numbers
            best = None
            for left in range(0, 4):
                for right in range(0, 4):
                    sides[c] = [left, right]
                    total = sum(n * cost(a, b) for a, b, n in near[c])
                    if best is None or total < best[0] - 1e-9:
                        best = total, [left, right]
            old = [glyphs[c].left, glyphs[c].advance - glyphs[c].left - glyphs[c].pixels.shape[1]]
            sides[c] = best[1]
            changed |= best[1] != old
            w = glyphs[c].pixels.shape[1]
            glyphs[c] = fit.Glyph(best[1][0] + w + best[1][1], best[1][0], glyphs[c].top, glyphs[c].pixels)
        if not changed:
            break
    return glyphs

"""Signs of the small font that are easier to draw by pixels than with a pen, and accents.

. empty   - a third   + two thirds   # full      a number is the first row, the baseline is under the row 9"""
import unicodedata

import numpy as np

DRAWN = {
    ".": (8, "## ##"), ",": (8, "## ## .# #-"), ":": (4, "## ## .. .. ## ##"), ";": (4, "## ## .. .. ## ## .# #-"),
    "!": (1, "# # # # # # . # #"),
    '"': (1, "#.# #.# #.#"), "'": (1, "# # #"), "`": (1, "#. -#"), "^": (1, "..#.. .#.#. #...#"),
    "-": (6, "####"), "_": (11, "######"), "=": (5, "###### ...... ######"), "+": (4, "..#.. ..#.. ##### ..#.. ..#.."), "*": (1, "..#.. #-#-# .###. #-#-# ..#.."),
    "|": (0, "# # # # # # # # # # # # #"),
    "[": (1, "### #.. #.. #.. #.. #.. #.. #.. #.. #.. ###"), "]": (1, "### ..# ..# ..# ..# ..# ..# ..# ..# ..# ###"),
    "{": (1, "..-# ..#. ..#. ..#. .-#. ##.. .-#. ..#. ..#. ..#. ..-#"), "}": (1, "#-.. .#.. .#.. .#.. .#-. ..## .#-. .#.. .#.. .#.. #-.."),
    "<": (3, "....-# ..-##- -##-.. #-.... -##-.. ..-##- ....-#"), ">": (3, "#-.... -##-.. ..-##- ....-# ..-##- -##-.. #-...."),
    "#": (2, "..#..#. ..#..#. ####### .#..#.. .#..#.. ####### #..#... #..#..."),
    "@": (1, "..-###-.. .#-...-#. #-.-#-.-# #.-#-#..# #.#..#..# #.#..#.-# #.-##-#-. -#....... .-#...-#. ..-###-.."),
    "±": (3, "..#.. ..#.. ##### ..#.. ..#.. ..... #####"),
}

# above a small letter: row 0 and 1, the row 2 is empty
ACCENTS = {"\u0301": ".# #-", "\u0300": "#. -#", "\u030c": "#.# .#.", "\u0302": ".#. #.#", "\u0308": "... #.#", "\u030a": ".#. #.# .#.", "\u0303": "-#.# #.#-", "\u0307": ". #"}
SHADES = {".": 0, "-": 1, "+": 2, "#": 3}


def parse(text):
    rows = text.split()
    assert len({len(r) for r in rows}) == 1, text
    return np.array([[SHADES[c] for c in r] for r in rows])


def shrink(p, lines):
    """A capital with an accent is lower: takes out the rows that are the most like the next one"""
    for _ in range(lines):
        n = p.shape[0]
        cost = [(int(np.abs(p[i] - p[i + 1]).sum()), abs(i - n / 2)) for i in range(1, n - 2)]
        p = np.delete(p, 1 + cost.index(min(cost)), 0)
    return p


def put(canvas, p, top, left):
    h, w = p.shape
    canvas[top:top + h, left:left + w] = np.maximum(canvas[top:top + h, left:left + w], p)


def compose(c, letters, full):
    """A letter with its accent, on all 13 lines. None if there is no such letter"""
    def letter(name):
        if name not in letters:
            return None
        canvas = letters[name]
        rows = np.flatnonzero(canvas.max(1))
        return int(rows[0]), canvas[rows[0]:rows[-1] + 1]

    parts = unicodedata.normalize("NFD", c)
    base, accent = parts[0], parts[1:]
    if c in "łŁ":
        top, p = letter({"ł": "l", "Ł": "L"}[c])
        canvas = np.zeros((13, p.shape[1] + 1), int)
        put(canvas, p, top, 1)
        canvas[5, 0:3] = np.maximum(canvas[5, 0:3], [0, full, full * 2 // 3])
        canvas[6, 0:3] = np.maximum(canvas[6, 0:3], [full * 2 // 3, full, 0])
        return canvas
    found = letter(base)
    if found is None or accent not in (*ACCENTS, "\u0328", "\u0327"):
        return None
    top, p = found
    w = p.shape[1]
    if accent == "\u030c" and base in "dt":  # an apostrophe beside it
        canvas = np.zeros((13, w + 2), int)
        put(canvas, p, top, 0)
        canvas[0:3, w + 1] = [full, full, full // 3]
        return canvas
    if accent in ("\u0328", "\u0327"):
        canvas = np.zeros((13, w), int)
        put(canvas, p, top, 0)
        tail = parse("#. -#") if accent == "\u0328" else parse(".# #-")
        put(canvas, tail * full // 3, 10, w - 2 if accent == "\u0328" else w // 2 - 1)
        return canvas
    mark = parse(ACCENTS[accent]) * full // 3
    if base.isupper():
        p, top = shrink(p, 2), 3
    elif base in "ij":
        p, top = p[2:], 3
    width = max(w, mark.shape[1])
    canvas = np.zeros((13, width), int)
    put(canvas, p, top, (width - w) // 2)
    put(canvas, mark, 0, (width - mark.shape[1] + (accent == "\u0301")) // 2)
    return canvas

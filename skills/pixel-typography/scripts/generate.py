"""Both fonts as C++ tables -> letters.gen:  python generate.py FONT.ttf

Big letters are pictures of an outline font, see fit.py and spacing.py. Small letters are drawn, see pen.py and signs.py. Needs numpy and Pillow, the build does not run it."""
import sys
from pathlib import Path

import pen
import spacing
from charset import CHARS
from fit import Style

FONT = Path(sys.argv[1])  # any outline font
NORMAL = Style(str(FONT), 18, 10, 13, 15, 3, stem=2, bar=1.5, narrow=0.95, digit=10, track=0.15)
SMALL_LINES, NORMAL_LINES = 13, 18


def pack(pixels):
    """2 bits a pixel, the highest ones are the first"""
    flat = [int(v) for v in pixels.ravel()]
    flat += [0] * (-len(flat) % 4)
    return [flat[i] << 6 | flat[i + 1] << 4 | flat[i + 2] << 2 | flat[i + 3] for i in range(0, len(flat), 4)]


def font(name, letters, lines):
    glyphs, bitmap = [], []
    for c in CHARS:
        g = letters[c]
        h, w = g.pixels.shape
        top = min(g.top, 15)  # 4 bits, only _ would be lower
        left, right = (g.left, g.advance - g.left - w) if w else (0, g.advance)
        assert 0 <= left < 4 and 0 <= right < 8 and w < 32 and h < 32 and top + h <= lines, (c, left, w, right, top, h)
        assert len(bitmap) < 1 << 13, name
        glyphs.append(f"    {{ {len(bitmap)}, {w}, {h}, {top}, {left}, {right} }}, // U+{ord(c):04X}{' ' + c if c != chr(92) else ''}")
        bitmap += pack(g.pixels)
    rows = [", ".join(f"0x{b:02x}" for b in bitmap[i:i + 24]) for i in range(0, len(bitmap), 24)]
    print(name, len(glyphs), "letters,", 4 * len(glyphs) + len(bitmap), "B")
    return f"\nconstinit const Glyph {name}_glyphs[] = {{\n" + "\n".join(glyphs) + f"\n}};\nconstinit const uint8_t {name}_bitmap[] = {{\n    " + ",\n    ".join(rows) + "\n};\n"


if __name__ == "__main__":
    assert sum(0x20 <= ord(c) < 0x7F for c in CHARS) == 95
    others = ", ".join(f"0x{ord(c):04x}" for c in CHARS[95:])
    text = f"// Made by generate.py\n\n/// Behind the 95 letters of ASCII\nconstexpr uint16_t other_characters[] = {{ {others} }};\n"
    text += font("buza_sans_small", pen.small(), SMALL_LINES) + font("buza_sans_normal", spacing.fitted(NORMAL), NORMAL_LINES)
    Path(__file__).with_name("letters.gen").write_bytes(text.encode("utf-8"))

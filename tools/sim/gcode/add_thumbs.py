"""Inject QOI thumbnails (16x16, 220x124, 240x240) into a G-code (PrusaSlicer CLI can't render them headless)."""
import base64, sys
import numpy as np, qoi
from PIL import Image, ImageDraw

src, dst = sys.argv[1], sys.argv[2]


def img(w, h):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = min(w, h) * 0.6
    cx, cy = w / 2, h / 2
    d.polygon([(cx - s / 2, cy - s / 4), (cx, cy - s / 2), (cx + s / 2, cy - s / 4), (cx, cy)], fill=(250, 120, 40, 255))
    d.polygon([(cx - s / 2, cy - s / 4), (cx, cy), (cx, cy + s / 2), (cx - s / 2, cy + s / 4)], fill=(200, 90, 30, 255))
    d.polygon([(cx + s / 2, cy - s / 4), (cx, cy), (cx, cy + s / 2), (cx + s / 2, cy + s / 4)], fill=(150, 60, 20, 255))
    d.rectangle([0, 0, w - 1, h - 1], outline=(90, 90, 90, 255))
    return qoi.encode(np.array(im))


blocks = []
for w, h in ((16, 16), (220, 124), (240, 240)):
    b = base64.b64encode(img(w, h)).decode()
    lines = [b[i:i + 78] for i in range(0, len(b), 78)]
    blocks.append(f'; thumbnail_QOI begin {w}x{h} {len(b)}\n' + ''.join(f'; {l}\n' for l in lines) + '; thumbnail_QOI end\n;\n')
g = open(src).read()
i = g.index('\n') + 1
open(dst, 'w').write(g[:i] + '\n' + ''.join(blocks) + '\n' + g[i:])
print('ok', dst)

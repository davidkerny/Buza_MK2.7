#!/usr/bin/env python3
"""Extract EVERY bitmap from Prusa Buddy bootloader images (MINI, MK4/MK3.9/CORE One, XL, iX).

The 2.6.0 bootloaders contain no PNG/QOI/BMP: all graphics are 4-bpp anti-aliased "fonts"
described by a packed 16-byte font_t table:
    u8 w, u8 h, u8 bytes_per_row, u32 flags, u32 data_ptr, u8 first_char, u8 last_char, (3 B pad)
Font id 4 (first table entry) is the logo (each glyph = one whole word), ids 3,2,1 = 9x16, 12x21, 11x18 ASCII 0x20-0x7F;
the code fetches them with get_font(id) through a 6-byte-stride pointer table (MINI: 0x0801311C).
The table is located by scanning (w, h, bpr == ceil(w*4/8), flags == 0, ptr inside the image).

Output (into OUTDIR):
  <bl>_logo_g<i>_<TEXT>_off0x<off>_<w>x<h>_4bpp_<size>B.png        1:1 grey (alpha) glyph
  <bl>_logo_g<i>_..._x4.png                                         4x zoom (nearest)
  <bl>_font<id>_<w>x<h>_off0x<off>_4bpp_<n>glyphs_<size>B_sheet_x2.png   char sheet, 16 per row
  ALL.png                                                           contact sheet of all of the above
Usage: bl_extract_all.py OUTDIR BIN[:name] [BIN[:name] ...]
Needs Pillow. Read-only, no hardware.
"""
import struct, sys, os
from PIL import Image, ImageDraw, ImageFont

BASE = 0x08000000
LABEL = '/usr/share/fonts/liberation/LiberationSans-Regular.ttf'
# what each logo glyph shows (confirmed by looking at the renders)
LOGO_TEXT = {
    'mini': ['ORIGINAL', 'PRUSA', 'MINI', 'i3_MK4', 'XL'],
}


def find_fonts(d):
    out = []
    for a in range(0, len(d) - 16):
        w, h, bpr = d[a], d[a + 1], d[a + 2]
        if 4 <= w <= 250 and 4 <= h <= 250 and bpr == (w * 4 + 7) // 8 and d[a + 3:a + 7] == b'\0' * 4:
            ptr = struct.unpack_from('<I', d, a + 7)[0]
            if BASE <= ptr < BASE + len(d):
                out.append(dict(tab=a, w=w, h=h, bpr=bpr, flags=struct.unpack_from('<I', d, a + 3)[0],
                                off=ptr - BASE, first=d[a + 11], last=d[a + 12]))
    return out


def decode(d, off, w, h, bpr, flags=0):
    im = Image.new('L', (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            b = d[off + y * bpr + x // 2]
            hi_first = not (flags & 2)  # flags bit1 would swap nibble order (never set in 2.6.0)
            n = (b >> 4) if (x % 2 == 0) == hi_first else (b & 15)
            px[x, y] = n * 17
    return im


def main():
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    tiles = []
    for spec in sys.argv[2:]:
        path, _, name = spec.partition(':')
        name = name or os.path.basename(os.path.dirname(path))
        d = open(path, 'rb').read()
        fonts = find_fonts(d)
        print(f'== {name}: {len(d)} B, {len(fonts)} font_t')
        for fi, f in enumerate(fonts):
            n = f['last'] - f['first'] + 1
            gsz = f['h'] * f['bpr']
            size = n * gsz
            print(f"  font_t @{f['tab']:#x}: {f['w']}x{f['h']} bpr {f['bpr']} flags {f['flags']} chars {f['first']}..{f['last']}"
                  f" data {f['off']:#x}..{f['off'] + size:#x} ({size} B)")
            if f['first'] == 0:  # logo font
                for i in range(n):
                    off = f['off'] + i * gsz
                    g = decode(d, off, f['w'], f['h'], f['bpr'], f['flags'])
                    txt = LOGO_TEXT.get(name.split('-')[0], [])
                    txt = txt[i] if i < len(txt) else f'glyph{i}'
                    fn = f"{name}_logo_g{i}_{txt}_off{off:#07x}_{f['w']}x{f['h']}_4bpp_{gsz}B"
                    g.save(f'{outdir}/{fn}.png')
                    z = g.resize((f['w'] * 4, f['h'] * 4), Image.NEAREST)
                    z.save(f'{outdir}/{fn}_x4.png')
                    tiles.append((fn, z.convert('RGB')))
            else:
                cols = 16
                sheet = Image.new('L', (cols * (f['w'] + 1), ((n + cols - 1) // cols) * (f['h'] + 1)), 40)
                for i in range(n):
                    g = decode(d, f['off'] + i * gsz, f['w'], f['h'], f['bpr'], f['flags'])
                    sheet.paste(g, ((i % cols) * (f['w'] + 1), (i // cols) * (f['h'] + 1)))
                fn = f"{name}_fontid{4 - fi}_{f['w']}x{f['h']}_off{f['off']:#07x}_4bpp_{n}glyphs_{size}B_sheet_x2"
                z = sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST)
                z.save(f'{outdir}/{fn}.png')
                tiles.append((fn, z.convert('RGB')))
    # contact sheet
    lab = ImageFont.truetype(LABEL, 13)
    W = max(t.width for _, t in tiles) + 20
    H = sum(t.height + 26 for _, t in tiles) + 10
    sheet = Image.new('RGB', (max(W, 700), H), (30, 30, 30))
    dr = ImageDraw.Draw(sheet)
    y = 5
    for fn, t in tiles:
        dr.text((10, y), fn, fill=(255, 200, 0), font=lab)
        sheet.paste(t, (10, y + 18))
        y += t.height + 26
    sheet.save(f'{outdir}/ALL.png')
    print(f'ALL.png {sheet.size}, {len(tiles)} tiles')


if __name__ == '__main__':
    main()

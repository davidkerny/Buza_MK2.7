#!/usr/bin/env python3
"""Extract / patch the splash-logo glyphs of the Prusa MINI bootloader 2.6.0.

Facts (bootloader-mini-2.6.0/bootloader.bin, 131069 B, sha256 e0ce69d2...a0a):
  font_t table @ file 0x1D17C (16 B each, packed: u8 w, u8 h, u8 bpr, u32 flags, u32 ptr, u8 first, u8 last)
  logo "font": 119x28 px, 4 bpp (high nibble = left pixel), 60 B/row, 5 glyphs, data @ 0x13AEC..0x15BBC
     0 ORIGINAL, 1 PRUSA, 2 MINI, 3 i3 MK4, 4 XL
  CRC32 (zlib) of file[0x4000:0x1FFF4] stored LE @ 0x1FFF4 (checked by preboot, sector 0)
  version major.minor.patch @ 0x1FFFA (02 06 00)

Usage (run with fw_8.0.3/.venv python, needs PIL):
  bl_logo_tool.py extract BOOTLOADER.bin OUTDIR
  bl_logo_tool.py patch BOOTLOADER.bin OUT.bin --glyph 1=bůža.png --glyph 2=mk27.png [--version 2.6.1]
  bl_logo_tool.py render-text OUT.png "TEXT" [--size 26]   (helper: make a 119x28 glyph PNG)
Nothing here talks to hardware.
"""
import argparse, struct, sys, zlib
from PIL import Image, ImageDraw, ImageFont

FONT_TABLE = 0x1D17C
CRC_OFF, CRC_START, VER_OFF = 0x1FFF4, 0x4000, 0x1FFFA
FLASH = 0x08000000


def fonts(d):
    out = []
    for i in range(4):
        a = FONT_TABLE + 16 * i
        w, h, bpr = d[a], d[a + 1], d[a + 2]
        ptr = struct.unpack_from('<I', d, a + 7)[0] - FLASH
        out.append(dict(w=w, h=h, bpr=bpr, off=ptr, first=d[a + 11], last=d[a + 12]))
    return out


def decode(d, off, w, h, bpr):
    im = Image.new('L', (w, h))
    px = im.load()
    for y in range(h):
        for x in range(w):
            b = d[off + y * bpr + x // 2]
            px[x, y] = ((b >> 4) if x % 2 == 0 else (b & 15)) * 17
    return im


def encode(im, w, h, bpr):
    im = im.convert('L')
    if im.size != (w, h):
        sys.exit(f'glyph must be exactly {w}x{h}, got {im.size}')
    px = im.load()
    out = bytearray(bpr * h)
    for y in range(h):
        for x in range(w):
            n = (px[x, y] + 8) // 17
            out[y * bpr + x // 2] |= (n << 4) if x % 2 == 0 else n
    return bytes(out)


def check(d):
    crc = zlib.crc32(d[CRC_START:CRC_OFF])
    stored = struct.unpack_from('<I', d, CRC_OFF)[0]
    return crc, stored


def cmd_extract(a):
    d = open(a.bin, 'rb').read()
    crc, stored = check(d)
    print(f'size {len(d)}  crc32 {crc:#010x} stored {stored:#010x} {"OK" if crc == stored else "MISMATCH"}  '
          f'version {d[VER_OFF]}.{d[VER_OFF+1]}.{d[VER_OFF+2]}')
    names = ['logo', 'font_9x16', 'font_12x21', 'font_11x18']
    for f, n in zip(fonts(d), names):
        cnt = f['last'] - f['first'] + 1
        size = cnt * f['h'] * f['bpr']
        print(f"{n}: {f['w']}x{f['h']} 4bpp bpr={f['bpr']} chars {f['first']}..{f['last']} "
              f"data {f['off']:#x}..{f['off']+size:#x} ({size} B)")
        if n == 'logo':
            for i in range(cnt):
                g = decode(d, f['off'] + i * f['h'] * f['bpr'], f['w'], f['h'], f['bpr'])
                g.save(f'{a.outdir}/logo_glyph{i}.png')
                g.resize((f['w'] * 4, f['h'] * 4), Image.NEAREST).save(f'{a.outdir}/logo_glyph{i}_x4.png')
        else:
            cols = 16
            sheet = Image.new('L', (cols * (f['w'] + 1), ((cnt + cols - 1) // cols) * (f['h'] + 1)), 40)
            for i in range(cnt):
                g = decode(d, f['off'] + i * f['h'] * f['bpr'], f['w'], f['h'], f['bpr'])
                sheet.paste(g, ((i % cols) * (f['w'] + 1), (i // cols) * (f['h'] + 1)))
            sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(f'{a.outdir}/{n}_sheet_x2.png')


def cmd_patch(a):
    d = bytearray(open(a.bin, 'rb').read())
    crc, stored = check(d)
    if crc != stored:
        sys.exit('input CRC mismatch, refusing')
    logo = fonts(d)[0]
    gsz = logo['h'] * logo['bpr']
    for spec in a.glyph or []:
        idx, path = spec.split('=', 1)
        idx = int(idx)
        assert 0 <= idx <= logo['last']
        off = logo['off'] + idx * gsz
        d[off:off + gsz] = encode(Image.open(path), logo['w'], logo['h'], logo['bpr'])
        print(f'glyph {idx} <- {path} @ {off:#x}')
    if a.version:
        d[VER_OFF:VER_OFF + 3] = bytes(int(x) for x in a.version.split('.'))
    struct.pack_into('<I', d, CRC_OFF, zlib.crc32(d[CRC_START:CRC_OFF]))
    crc, stored = check(d)
    assert crc == stored
    open(a.out, 'wb').write(d)
    print(f'wrote {a.out}  crc32 {crc:#010x}  version {d[VER_OFF]}.{d[VER_OFF+1]}.{d[VER_OFF+2]}')


def cmd_render(a):
    im = Image.new('L', (119, 28), 0)
    dr = ImageDraw.Draw(im)
    size = a.size
    while True:  # shrink until the text (diacritics included) fits 119x28
        font = ImageFont.truetype(a.font, size)
        l, t, r, b = dr.textbbox((0, 0), a.text, font=font)
        if (r - l) <= 119 and (b - t) <= 28:
            break
        size -= 1
    dr.text((119 - (r - l) - l, (28 - (b - t)) // 2 - t), a.text, fill=255, font=font)  # right-aligned like PRUSA/MINI
    im.save(a.out)
    print(f'{a.out}: font size {size}, text bbox {r-l}x{b-t}')


p = argparse.ArgumentParser()
s = p.add_subparsers(dest='cmd', required=True)
e = s.add_parser('extract'); e.add_argument('bin'); e.add_argument('outdir'); e.set_defaults(f=cmd_extract)
q = s.add_parser('patch'); q.add_argument('bin'); q.add_argument('out'); q.add_argument('--glyph', action='append')
q.add_argument('--version'); q.set_defaults(f=cmd_patch)
r = s.add_parser('render-text'); r.add_argument('out'); r.add_argument('text'); r.add_argument('--size', type=int, default=26)
r.add_argument('--font', default='/usr/share/fonts/liberation/LiberationSans-Bold.ttf'); r.set_defaults(f=cmd_render)
a = p.parse_args(); a.f(a)

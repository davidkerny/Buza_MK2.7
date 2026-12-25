#!/usr/bin/env python3
"""Patch the logo of the Prusa MINI bootloader 2.6.0 (data only) and fix CRC + version.

What it may touch (all inside the CRC-covered bootloader area 0x4000..0x1FFF3):
  * logo glyph bytes          font id 4 data @ file 0x13AEC (5 x 1680 B, 119x28, 4 bpp, hi nibble = left px)
  * logo font_t geometry      @ file 0x1D17C: u8 w, u8 h, u8 bytes_per_row   (--geom W,H; variant B)
  * version                   @ file 0x1FFFA (major, minor, patch)
  * CRC32 (zlib)              of file[0x4000:0x1FFF4] stored LE @ 0x1FFF4 (preboot checks it)
It refuses an input whose sha256 is not the stock 2.6.0 one (offsets are version specific),
refuses glyph data that would not fit the logo data region, and refuses glyphs with
w*h > 3840 px (the renderer copies a glyph into the 7680-B line buffer @0x20001240 unchecked).
Nothing here talks to hardware.

Usage:
  bl_patch.py IN.bin OUT.bin --glyph 1=g1.png --glyph 2=g2.png [--glyph 3=g3.png] [--version 2.6.50]
  bl_patch.py IN.bin OUT.bin --geom 28,119 --rotate-cw --glyph ...      # variant B (rotated glyphs)
  bl_patch.py --check FILE.bin
"""
import argparse, hashlib, struct, sys, zlib
from PIL import Image

STOCK_SHA = 'e0ce69d2c10542bda0a4f05f1b273e21d74f280f8ef7108885d22b12a7300a0a'
FONT_T, LOGO_DATA, LOGO_LEN = 0x1D17C, 0x13AEC, 8400
CRC_START, CRC_OFF, VER_OFF = 0x4000, 0x1FFF4, 0x1FFFA
LINEBUF_PX = 7680 // 2


def crc_ok(d):
    c = zlib.crc32(d[CRC_START:CRC_OFF])
    return c, struct.unpack_from('<I', d, CRC_OFF)[0]


def encode(im, w, h, bpr):
    im = im.convert('L')
    if im.size != (w, h):
        sys.exit(f'glyph must be {w}x{h}, got {im.size}')
    px = im.load()
    out = bytearray(bpr * h)
    for y in range(h):
        for x in range(w):
            n = (px[x, y] + 8) // 17
            out[y * bpr + x // 2] |= (n << 4) if x % 2 == 0 else n
    return bytes(out)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('inp', nargs='?'); p.add_argument('out', nargs='?')
    p.add_argument('--glyph', action='append', default=[])
    p.add_argument('--version')
    p.add_argument('--geom', help='W,H of the logo font (default stock 119,28)')
    p.add_argument('--rotate-cw', action='store_true', help='rotate glyph PNGs 90 deg CW before encoding (variant B)')
    p.add_argument('--check')
    a = p.parse_args()
    if a.check:
        d = open(a.check, 'rb').read()
        c, s = crc_ok(d)
        print(f'{a.check}: {len(d)} B sha256 {hashlib.sha256(d).hexdigest()} crc {c:#010x} stored {s:#010x} '
              f'{"OK" if c == s else "BAD"} version {d[VER_OFF]}.{d[VER_OFF+1]}.{d[VER_OFF+2]}')
        return
    d = bytearray(open(a.inp, 'rb').read())
    if hashlib.sha256(d).hexdigest() != STOCK_SHA:
        sys.exit('input is not the stock bootloader-mini 2.6.0 (offsets would be wrong)')
    w, h, bpr = d[FONT_T], d[FONT_T + 1], d[FONT_T + 2]
    old_gsz = h * bpr
    if a.geom:
        w, h = map(int, a.geom.split(','))
        bpr = (w * 4 + 7) // 8
        if w * h > LINEBUF_PX:
            sys.exit(f'{w}x{h} = {w*h} px > {LINEBUF_PX} px line buffer')
        if 5 * h * bpr > LOGO_LEN:
            sys.exit('5 glyphs do not fit the logo data region')
        # re-encode the untouched stock glyphs in the new geometry (rotated) so g0..g4 stay valid
        stock = []
        for i in range(5):
            im = Image.new('L', (d[FONT_T], d[FONT_T + 1]))
            px = im.load()
            for y in range(im.height):
                for x in range(im.width):
                    b = d[LOGO_DATA + i * old_gsz + y * d[FONT_T + 2] + x // 2]
                    px[x, y] = ((b >> 4) if x % 2 == 0 else (b & 15)) * 17
            stock.append(im)
        d[LOGO_DATA:LOGO_DATA + LOGO_LEN] = bytes(LOGO_LEN)
        d[FONT_T], d[FONT_T + 1], d[FONT_T + 2] = w, h, bpr
        for i, im in enumerate(stock):
            if a.rotate_cw:
                im = im.transpose(Image.ROTATE_270)
            off = LOGO_DATA + i * h * bpr
            d[off:off + h * bpr] = encode(im, w, h, bpr)
    gsz = h * bpr
    for spec in a.glyph:
        idx, path = spec.split('=', 1)
        idx = int(idx)
        assert 0 <= idx <= 4
        im = Image.open(path)
        if a.rotate_cw:
            im = im.transpose(Image.ROTATE_270)
        off = LOGO_DATA + idx * gsz
        d[off:off + gsz] = encode(im, w, h, bpr)
        print(f'  glyph {idx} <- {path} @ file {off:#x} ({gsz} B)')
    if a.version:
        d[VER_OFF:VER_OFF + 3] = bytes(int(x) for x in a.version.split('.'))
    struct.pack_into('<I', d, CRC_OFF, zlib.crc32(d[CRC_START:CRC_OFF]))
    c, s = crc_ok(d)
    assert c == s
    stock = open(a.inp, 'rb').read()
    diff = [i for i in range(len(d)) if d[i] != stock[i]]
    code_touched = [i for i in diff if i < 0x12EE0]
    assert not code_touched, f'code bytes changed: {code_touched[:5]}'
    assert not [i for i in diff if i < 0x4000], 'sector 0 (preboot) changed'
    open(a.out, 'wb').write(d)
    print(f'wrote {a.out}: crc32 {c:#010x}, version {d[VER_OFF]}.{d[VER_OFF+1]}.{d[VER_OFF+2]}, '
          f'{len(diff)} bytes differ in {min(diff):#x}..{max(diff):#x}, sha256 {hashlib.sha256(d).hexdigest()}')


if __name__ == '__main__':
    main()

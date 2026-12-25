#!/usr/bin/env python3
"""Landscape patch for the Prusa MINI bootloader 2.6.0 (Buza MK2.7). CODE PATCH - research prototype.

Applies, on top of stock 2.6.0 or a logo-only candidate derived from it (glyph bytes/version/CRC only):
  1. MADCTL 0xC0 -> 0xA0           file 0xA45C  (`movs r3,#0xC0` in main's LCD init; 0xA0 = the app's rot90 value)
  2. lcd_caset 0x0800870C          first 4 B -> `b.w caset_hook`
  3. lcd_raset 0x08008734          first 4 B -> `b.w raset_hook`
  4. hook blob (landscape_hook.S)  at 0x0801E000, inside the zero padding after .data (0x0801DF74..0x0801FFF3,
                                   no references into it except the CRC/version words at 0x0801FFF4/FA)
  5. version (default 2.6.51) and CRC32 of [0x4000, 0x1FFF4) at 0x1FFF4
Refuses: unknown base images, a non-zero hook area, unexpected original bytes at any patch site.
Usage: bl_landscape.py IN.bin OUT.bin [--version 2.6.51] [--bands 0:35,215:52,270:68] [--xoff 40]
"""
import argparse, hashlib, os, re, struct, subprocess, sys, tempfile, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
STOCK_SHA = 'e0ce69d2c10542bda0a4f05f1b273e21d74f280f8ef7108885d22b12a7300a0a'
BASE, HOOK_ADDR = 0x08000000, 0x0801E000
FREE_LO, FREE_HI = 0x1DF74, 0x1FFF4
MADCTL_OFF = 0xA45C
CASET, RASET = 0x0800870C, 0x08008734
LOGO_DATA, LOGO_LEN, CRC_START, CRC_OFF, VER_OFF = 0x13AEC, 8400, 0x4000, 0x1FFF4, 0x1FFFA
ORIG = {MADCTL_OFF: bytes.fromhex('c023'), CASET - BASE: bytes.fromhex('07b5030a'), RASET - BASE: bytes.fromhex('07b5030a')}


def b_w(src, dst):
    """Thumb-2 B.W (T4) at src to dst."""
    off = dst - (src + 4)
    assert -(1 << 24) <= off < (1 << 24) and off % 2 == 0
    s = (off >> 24) & 1
    i1, i2 = (off >> 23) & 1, (off >> 22) & 1
    j1, j2 = (1 - i1) ^ s, (1 - i2) ^ s
    imm10, imm11 = (off >> 12) & 0x3FF, (off >> 1) & 0x7FF
    hw1 = 0xF000 | (s << 10) | imm10
    hw2 = 0x9000 | (j1 << 13) | (j2 << 11) | imm11
    return struct.pack('<HH', hw1, hw2)


def assemble(bands, xoff):
    src = open(os.path.join(HERE, 'landscape_hook.S')).read()
    src = re.sub(r'\.equ XOFF,\s+\d+', f'.equ XOFF,    {xoff}', src)
    tbl = ''.join(f'        .hword  {y}, {s}\n' for y, s in bands) + '        .hword  0xFFFF, 0\n'
    src = re.sub(r'(bands:[^\n]*\n)(?:\s+\.hword[^\n]*\n)+', lambda m: m.group(1) + tbl, src)
    with tempfile.TemporaryDirectory() as t:
        open(f'{t}/h.S', 'w').write(src)
        subprocess.run(['arm-none-eabi-gcc', '-mcpu=cortex-m4', '-mthumb', '-nostdlib', '-nostartfiles',
                        f'-Wl,-Ttext={HOOK_ADDR:#x}', '-Wl,-e,0', '-o', f'{t}/h.elf', f'{t}/h.S'], check=True)
        subprocess.run(['arm-none-eabi-objcopy', '-O', 'binary', '-j', '.text', f'{t}/h.elf', f'{t}/h.bin'], check=True)
        syms = subprocess.run(['arm-none-eabi-nm', f'{t}/h.elf'], capture_output=True, text=True, check=True).stdout
        dis = subprocess.run(['arm-none-eabi-objdump', '-d', f'{t}/h.elf'], capture_output=True, text=True).stdout
        sym = {l.split()[2]: int(l.split()[0], 16) for l in syms.splitlines() if len(l.split()) == 3}
        return open(f'{t}/h.bin', 'rb').read(), sym, dis


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--version', default='2.6.51')
    ap.add_argument('--bands', default='0:37,215:48,270:65')
    ap.add_argument('--xoff', type=int, default=40)
    ap.add_argument('--listing', help='write the hook disassembly here')
    a = ap.parse_args()
    d = bytearray(open(a.inp, 'rb').read())
    stock = open(os.path.join(HERE, '..', 'work/bins/bootloader-mini-2.6.0/bootloader.bin'), 'rb').read()
    assert hashlib.sha256(stock).hexdigest() == STOCK_SHA
    diff = [i for i in range(len(d)) if d[i] != stock[i]]
    allowed = lambda i: LOGO_DATA <= i < LOGO_DATA + LOGO_LEN or CRC_OFF <= i < CRC_OFF + 4 or VER_OFF <= i < VER_OFF + 3
    if len(d) != len(stock) or any(not allowed(i) for i in diff):
        sys.exit('input is neither stock 2.6.0 nor a logo-only derivative of it')
    for off, want in ORIG.items():
        if bytes(d[off:off + len(want)]) != want:
            sys.exit(f'unexpected bytes at {off:#x}')
    if any(d[FREE_LO:FREE_HI]):
        sys.exit('hook area not zero')
    bands = [tuple(int(v) for v in p.split(':')) for p in a.bands.split(',')]
    assert bands[0][0] == 0 and all(bands[i][0] < bands[i + 1][0] for i in range(len(bands) - 1))
    blob, sym, dis = assemble(bands, a.xoff)
    if a.listing:
        open(a.listing, 'w').write(dis)
    off = HOOK_ADDR - BASE
    assert off + len(blob) <= FREE_HI - 16
    d[off:off + len(blob)] = blob
    d[MADCTL_OFF] = 0xA0
    d[CASET - BASE:CASET - BASE + 4] = b_w(CASET, sym['caset_hook'])
    d[RASET - BASE:RASET - BASE + 4] = b_w(RASET, sym['raset_hook'])
    d[VER_OFF:VER_OFF + 3] = bytes(int(x) for x in a.version.split('.'))
    struct.pack_into('<I', d, CRC_OFF, zlib.crc32(d[CRC_START:CRC_OFF]))
    assert not [i for i in range(0x4000) if d[i] != stock[i]], 'preboot changed'
    open(a.out, 'wb').write(d)
    code = [i for i in range(len(d)) if d[i] != stock[i] and not allowed(i)]
    print(f'wrote {a.out}: hook {len(blob)} B @ {HOOK_ADDR:#x} (caset_hook {sym["caset_hook"]:#x}, '
          f'raset_hook {sym["raset_hook"]:#x}), bands {bands}, xoff {a.xoff}')
    print(f'  code/data bytes changed outside logo/version/CRC: {len(code)} '
          f'(MADCTL {MADCTL_OFF:#x}: c0->a0; caset {CASET:#x}: {ORIG[CASET-BASE].hex()}->{bytes(d[CASET-BASE:CASET-BASE+4]).hex()}; '
          f'raset {RASET:#x}: {ORIG[RASET-BASE].hex()}->{bytes(d[RASET-BASE:RASET-BASE+4]).hex()})')
    print(f'  version {a.version}, crc32 {struct.unpack_from("<I", d, CRC_OFF)[0]:#010x}, sha256 {hashlib.sha256(d).hexdigest()}')


if __name__ == '__main__':
    main()

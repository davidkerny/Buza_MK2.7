#!/usr/bin/env python3
"""Landscape patch for the Prusa MINI bootloader 2.6.0 (Buza MK2.7). CODE PATCH - research prototype.

Applies, on top of stock 2.6.0 or a logo-only candidate derived from it (glyph bytes/version/CRC only):
  1. MADCTL 0xC0 -> 0xA0           file 0xA45C  (`movs r3,#0xC0` in main's LCD init; 0xA0 = the app's rot90 value)
  2. lcd_caset 0x0800870C          first 4 B -> `b.w caset_hook`
  3. lcd_raset 0x08008734          first 4 B -> `b.w raset_hook`
  4. hook blob (landscape_hook.S)  at 0x0801E000, inside the zero padding after .data (0x0801DF74..0x0801FFF3,
                                   no references into it except the CRC/version words at 0x0801FFF4/FA);
                                   the splash geometry in it comes from bl_fw_logo.py
  5. main S8, call at 0x0800B4E0   `bl screen_warning_ignore_cancel` -> `bl warning_hook`: no question about a missing
                                   signature; a damaged file (SHA-256) is still reported
  6. first text row of the screens `movs rN,#41` -> TEXT_TOP: headers 8 px under the top edge, new firmware 16 px
  7. texts, buttons and the header line on the full width (landscape_text.c): draw_string, draw_button and the header
     line get a `b.w` at their entry; lcd_fill_rect clips x at 320 instead of 240 (one register number)
  8. new-firmware screen: the long name of the .bbf instead of `File name: BUZA_M...` (five sites + the format string)
  9. version (default 2.6.51) and CRC32 of [0x4000, 0x1FFF4) at 0x1FFF4
Refuses: unknown base images, a non-zero hook area, unexpected original bytes at any patch site.
Usage: bl_landscape.py IN.bin OUT.bin [--version 2.6.51] [--listing hook.lst]
"""
import argparse, hashlib, os, re, struct, subprocess, sys, tempfile, zlib

from bl_fw_logo import SPLASH_CELLS, SPLASH_XOFF

HERE = os.path.dirname(os.path.abspath(__file__))
STOCK_SHA = 'e0ce69d2c10542bda0a4f05f1b273e21d74f280f8ef7108885d22b12a7300a0a'
BASE, HOOK_ADDR = 0x08000000, 0x0801E000
FREE_LO, FREE_HI = 0x1DF74, 0x1FFF4
MADCTL_OFF = 0xA45C
BANDS = [(0, 36, 0), (148, 36, 40), (215, 47, 0), (270, 73, 0)]   # y_min, shift up, x offset: text; bar + status; website; buttons
# address: original bytes (or the original target of a bl), what the hook puts there, bl or b.w
BRANCHES = {0x0800870C: ('07b5030a', 'caset_hook', False), 0x08008734: ('07b5030a', 'raset_hook', False),
            0x0800B4E0: ('fdf7a6fe', 'warning_hook', True),
            0x08009064: ('2de9704f', 'draw_string_hook', False), 0x0800BD6A: ('2de9f04f', 'draw_button_hook', False),
            0x0800BD3C: ('84b00a23', 'draw_header_rule_hook', False),
            0x08006B0E: ('db7ae52a', 'directory_entry_hook', True), 0x08006ACE: ('0df11c0c', 'newest_bbf_hook', True),
            0x0800AED6: (0x08006974, 'bbf_find_newest_hook', True), 0x0800AF4E: (0x0800974C, 'screen_new_firmware_hook', True)}
PLAIN = {0x080087EA: ('adf80e20', 'adf80e30'),                     # lcd_fill_rect: x limit = the y limit, 320
         0x080097DC: ('40f27281', '00f072b9'),                     # new firmware: never `%.6s...`
         0x0801D2CE: (b'%s\navailable.\nVersion: %s\nFile name: %s\0'.hex(), b'%s available.\n\nVersion: %s\n\n%s\0'.hex())}
TEXT_TOP_STOCK, TEXT_TOP_NEWFW, TEXT_TOP_HEADER = 41, 52, 44   # y in the 240x320 layout, band 0 takes 36 off
TEXT_TOP = {0x08009270: TEXT_TOP_HEADER, 0x080094AC: TEXT_TOP_HEADER, 0x08009B40: TEXT_TOP_HEADER,   # warning, error, erase
            0x0800980E: TEXT_TOP_NEWFW}
LOGO_DATA, LOGO_LEN, CRC_START, CRC_OFF, VER_OFF = 0x13AEC, 8400, 0x4000, 0x1FFF4, 0x1FFFA
LD_SCRIPT = 'SECTIONS { .text %#x : { *(.text) *(.text.*) *(.rodata*) } .rest : { *(.data*) *(.bss*) *(COMMON) } }\n'


def branch(src, dst, link=False):
    """Thumb-2 B.W (T4), or BL (T1) with link, at src to dst."""
    off = dst - (src + 4)
    assert -(1 << 24) <= off < (1 << 24) and off % 2 == 0
    s = (off >> 24) & 1
    i1, i2 = (off >> 23) & 1, (off >> 22) & 1
    j1, j2 = (1 - i1) ^ s, (1 - i2) ^ s
    imm10, imm11 = (off >> 12) & 0x3FF, (off >> 1) & 0x7FF
    hw1 = 0xF000 | (s << 10) | imm10
    hw2 = (0xD000 if link else 0x9000) | (j1 << 13) | (j2 << 11) | imm11
    return struct.pack('<HH', hw1, hw2)


def assemble():
    src = open(os.path.join(HERE, 'landscape_hook.S')).read()

    def fill(pattern, text):
        nonlocal src
        src, n = re.subn(pattern, lambda m: m.group(1) + text, src)
        assert n == 1, pattern

    def table(label, rows):
        lines = ('        .hword  ' + ', '.join(map(str, r)) + '\n' for r in rows)
        fill(rf'({label}:[^\n]*\n)(?:\s+\.hword[^\n]*\n)+', ''.join(lines))

    fill(r'(\.equ SPLASH_XOFF,\s+)\d+', str(SPLASH_XOFF))
    table('logo', [(*src_pos, *dst_pos) for *_, src_pos, dst_pos in SPLASH_CELLS] + [(0, 0, 0, 0)])
    table('bands', [(y, shift | xoff << 8) for y, shift, xoff in BANDS] + [(0xFFFF, 0)])
    with tempfile.TemporaryDirectory() as t:
        open(f'{t}/h.S', 'w').write(src)
        open(f'{t}/h.ld', 'w').write(LD_SCRIPT % HOOK_ADDR)
        subprocess.run(['arm-none-eabi-gcc', '-mcpu=cortex-m4', '-mthumb', '-std=c11', '-Os', '-ffreestanding',
                        '-fno-tree-loop-distribute-patterns', '-Wall', '-Wextra', '-Werror', '-nostdlib', '-nostartfiles',
                        '-Wl,-e,0', '-Wl,--build-id=none', f'-Wl,-T,{t}/h.ld', '-o', f'{t}/h.elf', f'{t}/h.S',
                        os.path.join(HERE, 'landscape_text.c')], check=True)
        subprocess.run(['arm-none-eabi-objcopy', '-O', 'binary', '-j', '.text', f'{t}/h.elf', f'{t}/h.bin'], check=True)
        syms = subprocess.run(['arm-none-eabi-nm', f'{t}/h.elf'], capture_output=True, text=True, check=True).stdout
        dis = subprocess.run(['arm-none-eabi-objdump', '-d', f'{t}/h.elf'], capture_output=True, text=True).stdout
        sym = {l.split()[2]: int(l.split()[0], 16) for l in syms.splitlines() if len(l.split()) == 3}
        size = subprocess.run(['arm-none-eabi-size', '-A', f'{t}/h.elf'], capture_output=True, text=True, check=True).stdout
        assert not re.search(r'^\.rest\s+[1-9]', size, re.M), 'the hook must not have variables: nobody would initialise them'
        return open(f'{t}/h.bin', 'rb').read(), sym, dis


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--version', default='2.6.51')
    ap.add_argument('--listing', help='write the hook disassembly here')
    a = ap.parse_args()
    d = bytearray(open(a.inp, 'rb').read())
    stock = open(os.path.join(HERE, '..', 'work/bins/bootloader-mini-2.6.0/bootloader.bin'), 'rb').read()
    assert hashlib.sha256(stock).hexdigest() == STOCK_SHA
    diff = [i for i in range(len(d)) if d[i] != stock[i]]
    allowed = lambda i: LOGO_DATA <= i < LOGO_DATA + LOGO_LEN or CRC_OFF <= i < CRC_OFF + 4 or VER_OFF <= i < VER_OFF + 3
    if len(d) != len(stock) or any(not allowed(i) for i in diff):
        sys.exit('input is neither stock 2.6.0 nor a logo-only derivative of it')
    blob, sym, dis = assemble()
    changes = {MADCTL_OFF + BASE: (b'\xc0', b'\xa0'), **{addr: (bytes([TEXT_TOP_STOCK]), bytes([y])) for addr, y in TEXT_TOP.items()},
               **{addr: (bytes.fromhex(old), bytes.fromhex(new)) for addr, (old, new) in PLAIN.items()}}
    for addr, (old, name, link) in BRANCHES.items():
        old = branch(addr, old, True) if isinstance(old, int) else bytes.fromhex(old)
        changes[addr] = (old, branch(addr, sym[name], link))
    for addr, (old, _) in changes.items():
        if bytes(d[addr - BASE:addr - BASE + len(old)]) != old:
            sys.exit(f'unexpected bytes at {addr:#x}')
    for name, addr in (('draw_string_original', 0x08009064), ('draw_button_original', 0x0800BD6A)):
        at = sym[name] - HOOK_ADDR
        assert blob[at:at + 4] == changes[addr][0], f'{name} does not start like the original'
    if any(d[FREE_LO:FREE_HI]):
        sys.exit('hook area not zero')
    if a.listing:
        open(a.listing, 'w').write(dis)
    off = HOOK_ADDR - BASE
    assert off + len(blob) <= FREE_HI - 16
    d[off:off + len(blob)] = blob
    for addr, (old, new) in changes.items():
        assert len(new) <= len(old)
        d[addr - BASE:addr - BASE + len(old)] = new.ljust(len(old), b'\0')
    d[VER_OFF:VER_OFF + 3] = bytes(int(x) for x in a.version.split('.'))
    struct.pack_into('<I', d, CRC_OFF, zlib.crc32(d[CRC_START:CRC_OFF]))
    assert not [i for i in range(0x4000) if d[i] != stock[i]], 'preboot changed'
    open(a.out, 'wb').write(d)
    code = [i for i in range(len(d)) if d[i] != stock[i] and not allowed(i)]
    print(f'wrote {a.out}: hook {len(blob)} B @ {HOOK_ADDR:#x}, {len(code)} code/data bytes changed outside logo/version/CRC')
    print(f'  version {a.version}, crc32 {struct.unpack_from("<I", d, CRC_OFF)[0]:#010x}, sha256 {hashlib.sha256(d).hexdigest()}')


if __name__ == '__main__':
    main()

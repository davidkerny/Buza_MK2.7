#!/usr/bin/env python3
"""List every geometry-looking immediate in the LCD/UI code of the MINI bootloader 2.6.0 (capstone).

For each function of the LCD/graphics/UI subsystems (functions.csv), every instruction that loads an
immediate into a register (movs/mov.w/movw/mvn, add/sub/cmp with an immediate) or a literal-pool word,
with value 1..340 or a packed (x | y<<16) pair, is listed with address, bytes, encoding class and a
classification guess:
  SCREEN   = 239/240/319/320 (panel size, clip rects, full-screen window)
  CENTRE   = 120 (x centre of a 240-wide screen) or 160 (y centre)
  coord    = other value used as x/y/w/h (judge from the function)
Output: markdown table on stdout. Usage: bl_geom_map.py BOOTLOADER.bin > table.md
"""
import csv, os, struct, sys
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
from capstone.arm import ARM_OP_IMM, ARM_OP_MEM, ARM_REG_PC

HERE = os.path.dirname(os.path.abspath(__file__))
UI_SUBSYS = {'lcd', 'gfx', 'ui'}
SCREEN = {239, 240, 319, 320}


def enc_class(ins):
    m = ins.mnemonic
    if ins.size == 2:
        return 'T1 16-bit imm8' if m.startswith(('movs', 'cmp', 'adds', 'subs')) else 'T1 16-bit'
    if m.startswith('movw'):
        return 'T3 MOVW imm16'
    return 'T2 32-bit modified-imm/imm12'


def main():
    d = open(sys.argv[1], 'rb').read()
    fns = []
    with open(os.path.join(HERE, '..', 'functions.csv'), newline='') as f:
        for r in csv.DictReader(f):
            if r['subsystem'] in UI_SUBSYS or r['name'] in ('main',):
                fns.append((int(r['addr'], 16), int(r['size']), r['name']))
    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.detail = True
    print('| function | addr | bytes | instruction | value | encoding | class |')
    print('|---|---|---|---|---|---|---|')
    n = 0
    for a, size, name in sorted(set(fns)):
        if name == 'main':  # only the LCD init / UI part of main is interesting
            ranges = [(0x0800A41E, 0x0800A4A0)]
        else:
            ranges = [(a, a + size)]
        for lo, hi in ranges:
            for ins in md.disasm(d[lo - 0x08000000:hi - 0x08000000], lo):
                vals = []
                for op in ins.operands:
                    if op.type == ARM_OP_IMM:
                        vals.append(('imm', op.imm & 0xFFFFFFFF))
                    elif op.type == ARM_OP_MEM and op.mem.base == ARM_REG_PC and ins.mnemonic.startswith('ldr'):
                        lit = ((ins.address + 4) & ~3) + op.mem.disp
                        if 0x08000000 <= lit < 0x08000000 + len(d) - 4:
                            vals.append(('lit', struct.unpack_from('<I', d, lit - 0x08000000)[0], lit))
                for v in vals:
                    val = v[1]
                    packed = val > 0xFFFF and (val & 0xFFFF) <= 340 and (val >> 16) <= 340 and v[0] == 'lit'
                    if not (1 <= val <= 340 or packed):
                        continue
                    if ins.mnemonic.startswith(('b', 'cb', 'it', 'push', 'pop', 'ldm', 'stm', 'lsl', 'lsr', 'asr', 'ubfx',
                                                'uxt', 'and', 'bic', 'orr', 'tst', 'bfi', 'sbfx')):
                        continue
                    if 'sp' in ins.op_str.split(',')[0:2] or ', sp' in ins.op_str or ins.op_str.startswith('sp'):
                        continue  # stack frame arithmetic, not geometry
                    if packed:
                        cls, shown = 'packed x|y<<16', f'x={val & 0xFFFF} y={val >> 16}'
                    else:
                        cls = 'SCREEN' if val in SCREEN else 'CENTRE' if val in (120, 160) else 'coord?'
                        shown = str(val)
                    enc = f'literal @ {v[2]:#010x}' if v[0] == 'lit' else enc_class(ins)
                    print(f'| {name} | {ins.address:#010x} | {ins.bytes.hex()} | `{ins.mnemonic} {ins.op_str}` | '
                          f'{shown} | {enc} | {cls} |')
                    n += 1
    print(f'\n{n} rows.', file=sys.stderr)


if __name__ == '__main__':
    main()

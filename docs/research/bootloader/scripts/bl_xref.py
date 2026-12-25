#!/usr/bin/env python3
"""Cross-reference map of a Prusa Buddy bootloader.bin (raw image of flash 0x08000000).

Linear Thumb-2 sweep with capstone over the code region, then:
  * literal-pool words that point into the image  -> which function loads which rodata/string
  * bl/b.w targets                                 -> call graph (callers of each function)
  * 'functions' = bl targets (good enough for this closed-source blob)

Usage (needs capstone: pip install capstone):
  bl_xref.py BOOTLOADER.bin [--code-end 0x12EE0] [--strings OUT.txt] [--calls OUT.txt]
  bl_xref.py BOOTLOADER.bin --who 0x0801D1E3        # who references this address
  bl_xref.py BOOTLOADER.bin --callers 0x080090DE    # who calls this function
Read-only, talks to no hardware.
"""
import argparse, bisect, re, struct, sys
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB

BASE = 0x08000000


def sweep(d, start, end):
    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.skipdata = True
    insns = []
    for i in md.disasm(d[start:end], BASE + start):
        insns.append((i.address, i.size, i.mnemonic, i.op_str))
    return insns


def analyse(d, code_start, code_end):
    insns = sweep(d, code_start, code_end)
    calls, lits = {}, {}
    for addr, size, mn, op in insns:
        if mn in ('bl', 'blx') or (mn in ('b.w',) and op.startswith('#')):
            m = re.match(r'#(0x[0-9a-f]+)', op)
            if m and mn != 'b.w':
                calls.setdefault(int(m.group(1), 16), []).append(addr)
        m = re.search(r'\[pc, #(-?0x[0-9a-f]+|-?\d+)\]', op)
        if mn.startswith('ldr') and m:
            off = int(m.group(1), 0)
            la = ((addr + 4) & ~3) + off
            fo = la - BASE
            if 0 <= fo <= len(d) - 4:
                val = struct.unpack_from('<I', d, fo)[0]
                lits.setdefault(val, []).append(addr)
    funcs = sorted(calls)
    return insns, calls, lits, funcs


def func_of(funcs, addr):
    i = bisect.bisect_right(funcs, addr) - 1
    return funcs[i] if i >= 0 else None


def cstr(d, fo):
    e = d.find(b'\0', fo)
    return d[fo:e].decode('latin1')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('bin')
    p.add_argument('--code-start', type=lambda s: int(s, 0), default=0x4000)
    p.add_argument('--code-end', type=lambda s: int(s, 0), default=None, help='file offset where rodata starts')
    p.add_argument('--strings', help='write string xref table here')
    p.add_argument('--calls', help='write call graph here')
    p.add_argument('--who', type=lambda s: int(s, 0))
    p.add_argument('--callers', type=lambda s: int(s, 0))
    a = p.parse_args()
    d = open(a.bin, 'rb').read()
    end = a.code_end or len(d)
    insns, calls, lits, funcs = analyse(d, a.code_start, end)
    if a.who is not None:
        for x in lits.get(a.who, []):
            print(f'{x:#010x} in func {func_of(funcs, x) or 0:#010x}')
    if a.callers is not None:
        for x in calls.get(a.callers, []):
            print(f'{x:#010x} in func {func_of(funcs, x) or 0:#010x}')
    if a.strings:
        with open(a.strings, 'w') as f:
            for val in sorted(lits):
                fo = val - BASE
                if not (end <= fo < len(d)):
                    continue
                s = cstr(d, fo)
                if len(s) >= 3 and all(32 <= ord(c) < 127 or c in '\n\t' for c in s):
                    refs = ', '.join(f'{x:#x}@f{func_of(funcs, x) or 0:#x}' for x in lits[val])
                    f.write(f'{val:#010x} {s!r:60}  <- {refs}\n')
                else:
                    refs = ', '.join(f'{x:#x}@f{func_of(funcs, x) or 0:#x}' for x in lits[val])
                    f.write(f'{val:#010x} [data]  <- {refs}\n')
    if a.calls:
        with open(a.calls, 'w') as f:
            for fn in funcs:
                cs = sorted({func_of(funcs, x) or 0 for x in calls[fn]})
                f.write(f'{fn:#010x} called from {len(calls[fn])}x: ' + ' '.join(f'{c:#x}' for c in cs) + '\n')


if __name__ == '__main__':
    main()

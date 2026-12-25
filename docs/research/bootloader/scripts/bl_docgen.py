#!/usr/bin/env python3
"""Build the published function map and string xref table for the MINI bootloader 2.6.0.

Inputs (all inside docs/research/bootloader):
  work/fm_named/functions.csv     bl_funcmap.py output run with --names scripts/names_mini-2.6.0.csv
  scripts/names_mini-2.6.0.csv    hand names: addr,name,subsystem,confidence,note
  work/disasm/mini-2.6.0.xref_rodata.txt   bl_xref.py output (string/data -> referencing insn @ function)
Outputs:
  functions.csv                   addr,size,name,subsystem,purpose,confidence
  work/strings_xref.md            markdown table: string address, text, referencing functions (named)
Unnamed functions get a range-based subsystem guess and confidence 'L'.
Usage: bl_docgen.py   (run from docs/research/bootloader)
"""
import csv, re

RANGES = [  # (lo, hi, subsystem, purpose) for unnamed functions; derived from the named neighbours
    (0x08000000, 0x08004000, 'preboot', 'preboot internal'),
    (0x08005a10, 0x08006974, 'fatfs', 'FatFs (ChaN) internal'),
    (0x0800729e, 0x0800799a, 'crypto', 'micro-ecc vli/curve internal'),
    (0x0800799a, 0x0800861c, 'usb', 'ST USB host library / MSC internal'),
    (0x0800ba58, 0x0800bc96, 'usb', 'ST USB host library internal'),
    (0x0800c5c2, 0x0800c8d4, 'fatfs', 'FatFs (ChaN) internal'),
    (0x0800cb70, 0x0800d490, 'usb', 'USB host LL/HAL HCD internal'),
    (0x0800d490, 0x0800e2b8, 'libgcc', 'libgcc soft-float / 64-bit division'),
    (0x0800e2b8, 0x08012ee0, 'newlib', 'newlib-nano libc (printf, dtoa, malloc, stdio)'),
]


def guess(a):
    for lo, hi, sub, p in RANGES:
        if lo <= a < hi:
            return sub, p
    return '', 'unknown'


names = {int(r['addr'], 16): r for r in csv.DictReader(open('scripts/names_mini-2.6.0.csv'))}
out = []
for r in csv.DictReader(open('work/fm_named/functions.csv')):
    a = int(r['addr'], 16)
    if a in names:
        n = names[a]
        out.append([f'{a:#010x}', r['size'], n['name'], n['subsystem'], n['note'], n['confidence']])
    else:
        sub, p = guess(a)
        out.append([f'{a:#010x}', r['size'], r['name'], sub, p, 'L'])
with open('functions.csv', 'w', newline='') as fo:
    w = csv.writer(fo)
    w.writerow(['addr', 'size', 'name', 'subsystem', 'purpose', 'confidence'])
    w.writerows(out)
fname = {int(r[0], 16): r[2] for r in out}

rows = []
for ln in open('work/disasm/mini-2.6.0.xref_rodata.txt'):
    m = re.match(r'(0x[0-9a-f]+) (\[data\]|\'.*?\'|".*?")\s+<- (.*)', ln.rstrip())
    if not m:
        continue
    addr, text, refs = m.groups()
    fns = sorted({fname.get(int(f, 16), f) for f in re.findall(r'@f(0x[0-9a-f]+)', refs)})
    text = text.replace('|', '\\|')
    if len(text) > 70:
        text = text[:67] + "...'"
    rows.append(f'| `{addr}` | {text} | {", ".join(fns)} |')
with open('work/strings_xref.md', 'w') as fo:
    fo.write('| address | string / data | referenced from |\n|---|---|---|\n' + '\n'.join(rows) + '\n')
print(len(out), 'functions,', sum(1 for r in out if int(r[0], 16) in names), 'hand-named;', len(rows), 'xref rows')

#!/usr/bin/env python3
"""Function map + annotated listing for a Prusa Buddy bootloader.bin (raw image @ 0x08000000).

No symbols exist (closed-source binary), so functions are found from:
  vector tables (preboot @0x08000000, bootloader @0x08004000), bl/blx targets, odd code pointers in
  literal pools (callbacks), and 'push {..lr}' prologues that follow a terminal instruction.
For each function: size (to the next start), callers, callees, referenced strings, peripherals
(literal values mapped to STM32F407 register blocks), and a name from names.csv (hand-made, can be
extended) or an automatic 'sub_XXXXXXXX'.

Outputs:
  functions.csv                  addr,end,size,name,subsystem,callers,callees,peripherals,strings,note
  listing/<bin>.annotated.S      objdump listing with function headers and xref comments
Usage:
  bl_funcmap.py BIN OUTDIR --objdump PATH [--names names.csv] [--code-end 0x12EE0]
"""
import argparse, bisect, csv, os, re, struct, subprocess
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB

BASE = 0x08000000
PERIPH = [
    (0x40000000, 'TIM2'), (0x40000400, 'TIM3'), (0x40000800, 'TIM4'), (0x40000C00, 'TIM5'), (0x40001000, 'TIM6'),
    (0x40001400, 'TIM7'), (0x40002800, 'RTC'), (0x40002C00, 'WWDG'), (0x40003000, 'IWDG'), (0x40003800, 'SPI2'),
    (0x40003C00, 'SPI3'), (0x40004400, 'USART2'), (0x40004800, 'USART3'), (0x40004C00, 'UART4'), (0x40005000, 'UART5'),
    (0x40005400, 'I2C1'), (0x40005800, 'I2C2'), (0x40005C00, 'I2C3'), (0x40007000, 'PWR'), (0x40007400, 'DAC'),
    (0x40010000, 'TIM1'), (0x40010400, 'TIM8'), (0x40011000, 'USART1'), (0x40011400, 'USART6'), (0x40012000, 'ADC'),
    (0x40012C00, 'SDIO'), (0x40013000, 'SPI1'), (0x40013800, 'SYSCFG'), (0x40013C00, 'EXTI'), (0x40014000, 'TIM9'),
    (0x40014400, 'TIM10'), (0x40014800, 'TIM11'), (0x40020000, 'GPIOA'), (0x40020400, 'GPIOB'), (0x40020800, 'GPIOC'),
    (0x40020C00, 'GPIOD'), (0x40021000, 'GPIOE'), (0x40021400, 'GPIOF'), (0x40023000, 'CRC'), (0x40023800, 'RCC'),
    (0x40023C00, 'FLASH'), (0x40024000, 'BKPSRAM'), (0x40026000, 'DMA1'), (0x40026400, 'DMA2'), (0x40028000, 'ETH'),
    (0x40040000, 'USB_OTG_HS'), (0x50000000, 'USB_OTG_FS'), (0x50060800, 'RNG'), (0xE000E010, 'SysTick'),
    (0xE000E100, 'NVIC'), (0xE000ED00, 'SCB'), (0xE0042000, 'DBGMCU'), (0x1FFF7800, 'OTP'), (0x1FFF7A10, 'UID'),
]
PSIZE = {'ETH': 0x2000, 'USB_OTG_HS': 0x40000, 'USB_OTG_FS': 0x40000, 'SCB': 0x100, 'NVIC': 0x500, 'OTP': 0x210,
         'UID': 0x20, 'BKPSRAM': 0x1000}


def periph(v):
    for base, name in PERIPH:
        if base <= v < base + PSIZE.get(name, 0x400):
            return name
    return None


def sweep(d, start, end):
    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.skipdata = True
    return [(i.address, i.size, i.mnemonic, i.op_str) for i in md.disasm(d[start:end], BASE + start)]


def cstr(d, fo):
    e = d.find(b'\0', fo)
    s = d[fo:e]
    if len(s) >= 3 and all(32 <= c < 127 or c in (9, 10) for c in s):
        return s.decode()
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument('bin'); p.add_argument('outdir')
    p.add_argument('--objdump', required=True)
    p.add_argument('--names')
    p.add_argument('--code-end', type=lambda s: int(s, 0), default=0x12EE0)
    p.add_argument('--tag', default=None)
    a = p.parse_args()
    d = open(a.bin, 'rb').read()
    tag = a.tag or os.path.splitext(os.path.basename(os.path.dirname(os.path.abspath(a.bin))))[0]
    names = {}
    if a.names and os.path.exists(a.names):
        for row in csv.DictReader(open(a.names)):
            names[int(row['addr'], 16)] = (row['name'], row.get('subsystem', ''), row.get('note', ''))

    regions = [(0x188, 0x310), (0x4188, a.code_end)]   # preboot code, bootloader code
    insns = []
    for s, e in regions:
        insns += sweep(d, s, e)
    starts, calls, fnptr = set(), {}, set()
    # vector tables
    for vt, n in ((0x0, 98), (0x4000, 98)):
        for i in range(1, n):
            v = struct.unpack_from('<I', d, vt + 4 * i)[0]
            if v & 1 and BASE <= v < BASE + len(d):
                starts.add(v & ~1)
    lits, prev = {}, None
    for addr, size, mn, op in insns:
        m = re.match(r'#(0x[0-9a-f]+)$', op)
        if mn in ('bl', 'blx') and m:
            t = int(m.group(1), 16)
            calls.setdefault(t, []).append(addr)
            starts.add(t)
        if mn.startswith('push') or (mn.startswith('stmdb') and op.startswith('sp!')):
            if 'lr' in op and prev and (prev[2] in ('bx', 'b', 'b.w', 'b.n', 'pop', 'pop.w', 'nop', 'udf')
                                        or prev[2].startswith('ldm') and 'pc' in prev[3]
                                        or prev[2] == 'pop' and 'pc' in prev[3]
                                        or prev[2].startswith('.')):
                starts.add(addr)
        m2 = re.search(r'\[pc, #(-?0x[0-9a-f]+|-?\d+)\]', op)
        if mn.startswith('ldr') and m2:
            la = ((addr + 4) & ~3) + int(m2.group(1), 0)
            if 0 <= la - BASE <= len(d) - 4:
                v = struct.unpack_from('<I', d, la - BASE)[0]
                lits.setdefault(addr, v)
                if v & 1 and BASE + 0x4000 <= v < BASE + a.code_end:
                    fnptr.add(v & ~1)
        prev = (addr, size, mn, op)
    starts |= fnptr
    starts |= {BASE + 0x310, BASE + 0x4000, BASE + 0x4188}   # region boundaries (padding, vector table)
    starts = sorted(x for x in starts if BASE <= x < BASE + a.code_end)
    endmark = BASE + a.code_end

    def owner(x):
        i = bisect.bisect_right(starts, x) - 1
        return starts[i] if i >= 0 else None

    info = {s: dict(callers=set(), callees=set(), per=set(), strs=[], consts=set()) for s in starts}
    for addr, size, mn, op in insns:
        f = owner(addr)
        if f is None:
            continue
        m = re.match(r'#(0x[0-9a-f]+)$', op)
        if mn in ('bl', 'blx') and m:
            t = int(m.group(1), 16)
            info[f]['callees'].add(t)
            if t in info:
                info[t]['callers'].add(f)
        if addr in lits:
            v = lits[addr]
            pn = periph(v)
            if pn:
                info[f]['per'].add(pn)
            elif BASE <= v < BASE + len(d):
                s = cstr(d, v - BASE)
                if s and v - BASE >= a.code_end:
                    info[f]['strs'].append(s)
    rows = []
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else endmark
        nm, sub, note = names.get(s, (f'sub_{s:08x}', '', ''))
        if s in fnptr and not note:
            note = 'address taken (callback/table)'
        inf = info[s]
        rows.append(dict(addr=f'{s:#010x}', end=f'{e:#010x}', size=e - s, name=nm, subsystem=sub,
                         callers=' '.join(sorted(names.get(c, (f'sub_{c:08x}',))[0] for c in inf['callers'])),
                         callees=' '.join(sorted(names.get(c, (f'sub_{c:08x}',))[0] for c in inf['callees'])),
                         peripherals=' '.join(sorted(inf['per'])),
                         strings=' | '.join(sorted(set(x.replace('\n', '\\n')[:40] for x in inf['strs']))),
                         note=note))
    os.makedirs(a.outdir, exist_ok=True)
    with open(f'{a.outdir}/functions.csv', 'w', newline='') as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    # annotated listing
    os.makedirs(f'{a.outdir}/listing', exist_ok=True)
    od = subprocess.run([a.objdump, '-D', '-b', 'binary', '-m', 'arm', '-M', 'force-thumb', '--adjust-vma=0x08000000',
                         '--start-address=0x08000000', f'--stop-address={endmark:#x}', a.bin],
                        capture_output=True, text=True).stdout
    byaddr = {int(r['addr'], 16): r for r in rows}
    out = [f'@ Annotated disassembly of {a.bin} (code region only; rodata is described in DISASSEMBLY.md)\n',
           '@ Function headers and comments are generated by bl_funcmap.py; names are inferred, not symbols.\n']
    for line in od.splitlines():
        m = re.match(r'\s*([0-9a-f]+):\t', line)
        if m:
            ad = int(m.group(1), 16)
            if ad in byaddr:
                r = byaddr[ad]
                out.append(f'\n@ ======== {r["name"]}  [{r["subsystem"]}]  {r["addr"]}..{r["end"]} ({r["size"]} B)\n')
                if r['note']:
                    out.append(f'@ {r["note"]}\n')
                if r['callers']:
                    out.append(f'@ called by: {r["callers"]}\n')
            com = ''
            if ad in lits:
                v = lits[ad]
                pn = periph(v)
                if pn:
                    com = f'  @ -> {pn} {v:#010x}'
                elif BASE <= v < BASE + len(d):
                    s = cstr(d, v - BASE) if v - BASE >= a.code_end else None
                    com = f'  @ -> "{s[:50]}"'.replace('\n', '\\n') if s else f'  @ -> {v:#010x}'
                else:
                    com = f'  @ = {v:#010x}'
            mb = re.search(r'\tbl\t0x([0-9a-f]+)', line)
            if mb:
                t = int(mb.group(1), 16)
                if t in byaddr:
                    com += f'  @ {byaddr[t]["name"]}'
            out.append(line + com + '\n')
    with open(f'{a.outdir}/listing/{tag}.annotated.S', 'w') as fo:
        fo.writelines(out)
    print(f'{len(rows)} functions, listing {len(out)} lines')


if __name__ == '__main__':
    main()

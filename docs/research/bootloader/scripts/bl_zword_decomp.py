#!/usr/bin/env python3
"""Decompile the MINI bootloader 2.6.0 UI/LCD functions with zword (github.com/sai2fast/zword).

zword is used as a plain CLI from an isolated scratch install; nothing here runs `zword-mcp setup`
or touches any MCP/agent configuration. State and store live under the scratch dir.

Usage: bl_zword_decomp.py [--zword PATH] [--scratch DIR] BOOTLOADER.bin OUTDIR
Writes OUTDIR/<addr>_<name>.c (pseudocode, one file per function) and OUTDIR/INDEX.md.
"""
import argparse, csv, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TARGETS = [  # (addr, name) — LCD driver, renderer, screens
    (0x080046B6, 'rgb888_to_rgb565_be'), (0x080046D4, 'linebuf_fill_rect'), (0x08004738, 'rect_clip'),
    (0x0800861C, 'font_get'), (0x08008690, 'lcd_cmd'), (0x0800870C, 'lcd_caset'), (0x08008734, 'lcd_raset'),
    (0x0800875C, 'lcd_clear'), (0x080087AC, 'lcd_fill_rect'), (0x080088D4, 'clear_status_area'),
    (0x08008902, 'draw_rounded_rect_aa'), (0x08008B6C, 'progress_bar'), (0x08008E80, 'draw_glyph'),
    (0x08009064, 'draw_string'), (0x080090DE, 'draw_splash'), (0x080091D0, 'draw_website_line'),
    (0x08009230, 'screen_warning_ignore_cancel'), (0x08009468, 'screen_error'), (0x080095A8, 'screen_status_text'),
    (0x08009620, 'draw_status_with_value'), (0x0800971C, 'draw_countdown'), (0x0800974C, 'screen_new_firmware'),
    (0x08009AE4, 'draw_percent'), (0x08009B1C, 'screen_dont_panic_erase'), (0x0800BD3C, 'draw_header_rule'),
    (0x0800BD6A, 'draw_button'), (0x0800BFF8, 'text_extent'), (0x0800CB2C, 'lcd_send_linebuf'),
    (0x08008C80, 'verify_app_in_flash'), (0x08009CF4, 'main'),
]


def z(args, env, check=True):
    r = subprocess.run(args, capture_output=True, text=True, env=env)
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        if check:
            sys.exit(f'zword failed: {args}\n{r.stdout[:500]}\n{r.stderr[:500]}')
        return {'status': 'error', 'message': r.stdout + r.stderr}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--zword', default=os.path.expanduser(
        '~/.hermes/cache/scratch/zword/zword-v0.2.4-x86_64-unknown-linux-gnu/zword'))
    ap.add_argument('--scratch', default=os.path.expanduser('~/.hermes/cache/scratch/zword'))
    ap.add_argument('bin'); ap.add_argument('out')
    a = ap.parse_args()
    env = dict(os.environ, ZWORD_STATE_DIR=os.path.join(a.scratch, 'state'))
    store = os.path.join(a.scratch, 'store')
    Z = a.zword
    os.makedirs(a.out, exist_ok=True)
    sel = z([Z, 'firmware', 'select', a.bin, '--arch', 'cortex-m', '--base', '0x08000000', '--store', store], env)
    bid = sel['binary_id']
    # names from functions.csv (hand analysis) as user definitions, so calls print with names
    defs = []
    names = {}
    with open(os.path.join(HERE, '..', 'functions.csv'), newline='') as f:
        for row in csv.DictReader(f):
            ad = int(row['addr'], 16)
            names[ad] = row['name']
            if ad >= 0x08004000:
                defs.append({'address': f'{ad | 1:#x}', 'name': row['name']})
    dpath = os.path.join(a.scratch, 'defs.json')
    json.dump(defs, open(dpath, 'w'))
    r = z([Z, 'define-function', bid, '--from', dpath, '--store', store], env, check=False)
    print('define-function:', r.get('status'), 'refused', len(r.get('refused', []) or []))
    idx = ['# zword pseudocode of the MINI bootloader 2.6.0 LCD/UI functions', '',
           f'zword 0.2.4, raw Cortex-M view base 0x08000000, binary id `{bid}`. Names come from `functions.csv`.', '',
           '| addr | name | status | lines | unknowns | min confidence |', '|---|---|---|---|---|---|']
    for ad, nm in TARGETS:
        z([Z, 'analyze-id', bid, '--address', f'{ad:#x}', '--store', store], env, check=False)
        d = z([Z, 'decompile-id', bid, '--address', f'{ad:#x}', '--store', store], env, check=False)
        if 'artifact_id' not in d:
            idx.append(f'| {ad:#010x} | {nm} | {d.get("message", "?")[:60]} | | | |')
            continue
        lines, off = [], 0
        while True:
            p = z([Z, 'read-decompilation', bid, f'{ad:#x}', d['artifact_id'], '--offset', str(off), '--limit', '128',
                   '--store', store], env, check=False)
            ls = p.get('lines', [])
            for L in ls:
                src = L.get('source') or {}
                tag = f'  /* {src["address"]:#x} */' if src.get('address') else ''
                lines.append(L['text'] + tag)
            nxt = p.get('next_offset')
            if not ls or nxt is None or nxt <= off:
                break
            off = nxt
        hdr = (f'// {nm} @ {ad:#010x} — zword 0.2.4 decompile-id, status {d.get("status")}, '
               f'coverage {json.dumps(d.get("coverage", {}))}\n')
        # zword keeps sub_<addr> at call sites even after define-function: substitute the hand names
        body = re.sub(r'sub_([0-9a-f]{7,8})', lambda m: names.get(int(m.group(1), 16), m.group(0)), '\n'.join(lines))
        open(os.path.join(a.out, f'{ad:08x}_{nm}.c'), 'w').write(hdr + body + '\n')
        idx.append(f'| {ad:#010x} | {nm} | {d.get("status")} | {len(lines)} | {d.get("unknown_count")} | '
                   f'{d.get("confidence", {}).get("min")} |')
        print(f'{ad:#x} {nm}: {d.get("status")} {len(lines)} lines')
    open(os.path.join(a.out, 'INDEX.md'), 'w').write('\n'.join(idx) + '\n')


if __name__ == '__main__':
    main()

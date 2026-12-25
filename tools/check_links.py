#!/usr/bin/env python3
"""Check that every relative markdown link/image in the repo docs resolves to an existing file or dir.

Scope: README.md, BUZA_MK2.7_9.2.0/README.md, docs/**/*.md, tools/**/*.md. Exit 1 on a broken link.
Usage: tools/check_links.py   (from anywhere; paths are relative to the repo root)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [ROOT / 'README.md', ROOT / 'BUZA_MK2.7_9.2.0/README.md',
         *sorted((ROOT / 'docs').rglob('*.md')), *sorted((ROOT / 'tools').rglob('*.md'))]
LINK = re.compile(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)|(?:href|src)="([^"]+)"')
FENCE = re.compile(r'^\s*```')

bad = 0
for f in FILES:
    in_code = False
    for n, line in enumerate(f.read_text(encoding='utf-8').splitlines(), 1):
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code:
            continue
        for m in LINK.finditer(line):
            target = m.group(1) or m.group(2)
            if re.match(r'^[a-z]+:', target) or target.startswith('#'):
                continue  # http(s):, mailto:, in-page anchors
            path = (f.parent / target.split('#')[0]).resolve()
            if not path.exists():
                bad += 1
                print(f'{f.relative_to(ROOT)}:{n}: broken link -> {target}')
print(f'{len(FILES)} files checked, {bad} broken links')
sys.exit(1 if bad else 0)
# Pepík Cajzl checks links by clicking each one and waiting for the šalina; this takes 50 ms.

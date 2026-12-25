#!/usr/bin/env bash
# send one command line to a running interactive.py session and wait for it: simcmd.sh <out_dir> "<tokens>" [timeout]
# prints the result lines of this command; transposes new *.png (rot90 SWEMU build) into L_*.png
out=$1; tok=$2; to=${3:-120}
n=$(wc -l < "$out/cmd")
echo "$tok" >> "$out/cmd"
want="DONE $((n+1))"
for i in $(seq $((to*2))); do grep -q "$want\$" "$out/result.log" && break; sleep 0.5; done
grep -q "$want\$" "$out/result.log" || echo "TIMEOUT waiting for $want"
if [ "$n" = 0 ]; then cat "$out/result.log"; else sed -n "/DONE $n\$/,\$p" "$out/result.log" | grep -v "DONE $n\$"; fi
cd "$out" && ~/Projects/Buza_MK2.7_work/fw_8.0.2/.venv/bin/python3.12 -I -c "
from PIL import Image; import glob,os
for f in glob.glob('*.png'):
    if f.startswith('L_'): continue
    t='L_'+f
    if not os.path.exists(t) or os.path.getmtime(t)<os.path.getmtime(f):
        Image.open(f).convert('RGB').transpose(Image.TRANSPOSE).resize((640,480),Image.NEAREST).save(t)
"

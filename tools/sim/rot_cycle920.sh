#!/usr/bin/env bash
# rot90 dev cycle: build simulator variant (sw transpose + skip first-run) and take landscape screenshots
# usage: rot_cycle.sh <out_name> "<steps>" [wait]
set -e
W=~/Projects/Buza_MK2.7_work
cd $W/fw_9.2.0_rot90
. ../.venv312/bin/activate
python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap \
  --version-suffix=+17496.BUZAROTSIM --version-suffix-short=+17496 --build-dir ../build_920rotsim \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DBUZA_ROT90_SWEMU:BOOL=ON -DBUZA_SIM_SKIP_INIT:BOOL=ON > ../build_920rotsim.log 2>&1 \
  || { grep -E 'error:' -A3 ../build_920rotsim.log | head -40; exit 1; }
grep -q SUCCESS ../build_920rotsim.log || { grep -E 'error:' -A3 ../build_920rotsim.log | head -40; exit 1; }
cd $W
rm -rf sim/$1
timeout 400 sim/sim.sh build_920rotsim sim/$1 --wait ${3:-90} --steps "$2" > sim/$1.log 2>&1 || true
cd sim/$1
../../fw_8.0.2/.venv/bin/python3.12 -I -c "
from PIL import Image; import glob
fs=sorted(glob.glob('[0-9][0-9].png')); ims=[Image.open(f).convert('RGB').transpose(Image.TRANSPOSE) for f in fs]
for f,i in zip(fs,ims): i.save('L_'+f)
cols=3; s=Image.new('RGB',(330*cols,250*((len(ims)+cols-1)//cols)),(255,0,255))
for k,i in enumerate(ims): s.paste(i,((k%cols)*330,(k//cols)*250))
s.resize((s.width*2,s.height*2),Image.NEAREST).save('sheet.png'); print(len(fs),'shots')"

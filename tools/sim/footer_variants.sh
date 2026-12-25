#!/usr/bin/env bash
# Build sim variants of the rot90 tree (current checkout) with different BUZA_FOOTER layouts
# + DEVELOPMENT_ITEMS off, then a release build (no SWEMU) for the flash number.
# usage: footer_variants.sh 2x3 2x4 1x4   -> build_920rotsim_<v>/, log build_920rotsim_<v>.log
W=~/Projects/Buza_MK2.7_work
cd $W/fw_9.2.0_rot90
. ../.venv312/bin/activate
for v in "$@"; do
  python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap \
    --version-suffix=+17496.BUZAROTSIM --version-suffix-short=+17496 --build-dir ../build_920rotsim_$v \
    -DBUZA_XY_MOTOR_STEPS:STRING=200 -DBUZA_ROT90_SWEMU:BOOL=ON -DBUZA_SIM_SKIP_INIT:BOOL=ON \
    -DBUZA_FOOTER:STRING=$v -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO > ../build_920rotsim_$v.log 2>&1
  echo "$v: $(grep -c SUCCESS ../build_920rotsim_$v.log) $(grep 'FLASH:' ../build_920rotsim_$v.log | tr -s ' ')"
  grep -E 'error:' -A3 ../build_920rotsim_$v.log | head -20
done
python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap \
  --version-suffix=+17496.buzaRX-200 --version-suffix-short=+17496 --build-dir ../build_920rot_nodev \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO > ../build_920rot_nodev.log 2>&1
echo "release nodev 2x3: $(grep -c SUCCESS ../build_920rot_nodev.log) $(grep 'FLASH:' ../build_920rot_nodev.log | tr -s ' ')"
grep -E 'error:' -A3 ../build_920rot_nodev.log | head -20

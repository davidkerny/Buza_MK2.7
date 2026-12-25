#!/usr/bin/env bash
# alpha: buzaR4b2 bbfs with a bootloader packed in (2.6.50 BUZA splash, 2.6.52 = Prusa splash re-versioned for the way back)
W=~/Projects/Buza_MK2.7_work; A=$W/out/alpha_r4b2
for S in 200 400; do
 for BV in 2.6.50:bootloader-mini-2.6.50-BUZA-MK2.7.bin:BL2.6.50-BUZA 2.6.52:bootloader-mini-2.6.52-STOCK-PRUSA-SPLASH.bin:BL2.6.52-PRUSA; do
  IFS=: read V F TAG <<<"$BV"
  bash $W/sim/r4b2_build.sh $S alpha_$V -DBUZA_BOOTLOADER_BIN:FILEPATH=$A/bl/$F -DBUZA_BOOTLOADER_VERSION:STRING=$V
  grep -q "BUZA: custom bootloader" $W/build_r4b2_${S}_alpha_$V.log || { echo "NO CUSTOM BL $S $V"; exit 1; }
  cp $W/build_920rot_r4b2_$S/products/mini_release_boot_9.2.0+17496.buzaR4b2-$S.bbf $A/BUZA_MK27_9.2.0_buzaR4b2-${S}_${TAG}_ALPHA.bbf
 done
 # back to the default (Prusa's 2.6.0) so the next normal build of this dir is not a surprise
 cmake -U BUZA_BOOTLOADER_BIN -U BUZA_BOOTLOADER_VERSION -DBUZA_BOOTLOADER_BIN= -DBUZA_BOOTLOADER_VERSION= $W/build_920rot_r4b2_$S >/dev/null 2>&1
done
echo ALLDONE

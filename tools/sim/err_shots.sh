#!/usr/bin/env bash
# Sim screenshots of red error screens: build build_920rotsim with an UNCOMMITTED hook in screen_home.cpp
# that calls fatal_error(<code>) ~10 s after home shows, boot, screenshot the redscreen, restore the file.
# usage: err_shots.sh ERR_A ERR_B ...   -> sim/errshots/<ERR>.png (landscape)
W=~/Projects/Buza_MK2.7_work; F=$W/fw_9.2.0_rot90/src/gui/screen_home.cpp
mkdir -p $W/sim/errshots
trap 'git -C $W/fw_9.2.0_rot90 checkout -q src/gui/screen_home.cpp' EXIT
for E in "$@"; do
  git -C $W/fw_9.2.0_rot90 checkout -q src/gui/screen_home.cpp
  python3 - "$F" "$E" <<'PY'
import sys
p,e=sys.argv[1],sys.argv[2]; s=open(p).read()
old='void screen_home_data_t::windowEvent(window_t *sender, GUI_event_t event, void *param) {\n'
assert s.count(old)==1
s=s.replace(old,'#include <bsod.h>\nstatic int buza_hook_n;\n'+old+'    if (event == GUI_event_t::LOOP && ++buza_hook_n == 400) { fatal_error(ErrCode::%s); } // SIMHOOK\n'%e)
open(p,'w').write(s)
PY
  $W/sim/rot_cycle920.sh errsim_$E "C,W40,S,W60,S,W60,S,W60,S" 100 > $W/sim/errsim_$E.cycle.log 2>&1 || { echo "BUILD/RUN FAIL $E"; tail -5 $W/sim/errsim_$E.cycle.log; continue; }
  last=$(ls $W/sim/errsim_$E/L_*.png | tail -1); cp "$last" $W/sim/errshots/$E.png; echo "OK $E"
done

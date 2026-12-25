#!/usr/bin/env bash
# Headless MINI404 simulator: ./sim.sh <build_dir> <out_dir> [--wait S] [--steps "S,C,W5,R,S"]
# Needs libGLEW.so.2.2 from sim/lib (Arch ships 2.3); does not touch the system.
here="$(cd "$(dirname "$0")" && pwd)"
cd "$here/.."
exec env -u PYTHONPATH -u PYTHONHOME LD_LIBRARY_PATH="$here/lib" \
  fw_8.0.2/.venv/bin/python3.12 "$here/run_sim.py" "$@"

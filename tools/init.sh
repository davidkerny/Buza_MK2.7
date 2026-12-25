#!/usr/bin/env bash
# Rebuild the Bůža source trees from this repo. Usage: tools/init.sh <workdir> [prusa_ver]
# Result: <workdir>/fw_<ver> (portrait base layer) and <workdir>/fw_<ver>_rot90 (branch rot90 = what we ship).
# Needs: git, network (GitHub), python3.12 for Prusa's bootstrap (~1 GB toolchain download, once).
set -euo pipefail
REPO=$(cd "$(dirname "$0")/.." && pwd)
W=${1:?workdir}; VER=${2:-9.2.0}
P=$REPO/BUZA_MK2.7_$VER/patches
mkdir -p "$W" && cd "$W"
git clone -q --depth 1 --branch v$VER https://github.com/prusa3d/Prusa-Firmware-Buddy.git fw_$VER
cd fw_$VER && rm -rf .git && git init -q && git add -A && git commit -qm "Prusa-Firmware-Buddy v$VER (upstream)"
git am -3 -q "$P"/portrait/*.patch && cd ..
git clone -q fw_$VER fw_${VER}_rot90 && cd fw_${VER}_rot90 && git checkout -qb rot90
git am -3 -q "$P"/rot90/*.patch
echo "Trees ready. Bootstrap once: cd $W/fw_$VER && python3.12 utils/bootstrap.py ; then symlink .dependencies/.venv into fw_${VER}_rot90."
git log --oneline -3

#!/usr/bin/env bash
# read X/Y-size related state from a running sim: xy_gdb.sh <build_dir> <gdb port>
E=$1/mini_release_boot/firmware
timeout 60 gdb -batch -nx "$E" -ex 'set architecture arm' -ex "target remote :$2" \
  -ex 'p marlin_server::buza_sim_step' -ex 'p soft_endstop.max' -ex 'p max_length_P' -ex 'p base_max_pos_P' \
  -ex 'p selftest::Config_XAxis.length' -ex 'p selftest::Config_XAxis.length_min' -ex 'p selftest::Config_XAxis.length_max' \
  -ex 'p selftest::Config_YAxis.length' -ex 'p selftest::Config_YAxis.length_min' -ex 'p selftest::Config_YAxis.length_max' \
  -ex 'p PrintArea::bounding_rect' -ex 'p current_position' \
  -ex 'p marlin_server::buza_sim_pos[0].pos' -ex 'p marlin_server::buza_sim_pos[1].pos' -ex 'p marlin_server::buza_sim_pos[2].pos' -ex 'p marlin_server::buza_sim_pos[3].pos' \
  -ex 'p marlin_server::buza_sim_pos[4].pos' -ex 'p marlin_server::buza_sim_pos[5].pos' -ex 'p marlin_server::buza_sim_pos[6].pos' \
  -ex 'p unified_bed_leveling::z_values' -ex detach 2>&1 | grep -v "^warning\|^The target\|^0x\|^\[Inferior\|^[0-9]*\s.*No such file"

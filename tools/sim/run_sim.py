"""Headless MINI404 simulator for the Buza MK2.7 firmware.

usage: run_sim.py <build_dir> <out_dir> [--wait S] [--steps "R,R,C,..."]
  steps: R = encoder right, L = left, C = click, W<n> = wait n s, S = screenshot
Screenshots go to out_dir/NN.png.
"""
import asyncio, shutil, sys, argparse, logging
from pathlib import Path

FW = Path('/home/bezdred/Projects/Buza_MK2.7_work/fw_8.0.2')
sys.path.insert(0, str(FW / 'utils'))
from simulator.simulator import Simulator  # noqa: E402
from simulator.printer import MachineType  # noqa: E402

logging.basicConfig(level=logging.WARNING)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('build_dir')
    ap.add_argument('out_dir')
    ap.add_argument('--wait', type=float, default=90)
    ap.add_argument('--steps', default='S')
    a = ap.parse_args()
    b = Path(a.build_dir) / 'mini_release_boot'
    out = Path(a.out_dir).absolute(); out.mkdir(parents=True, exist_ok=True)
    simdir = out / 'simdir'; usb = simdir / 'usbdir'; tmp = simdir / 'tmp'
    for d in (simdir, usb, tmp):
        d.mkdir(parents=True, exist_ok=True)
    shutil.copy(b / 'firmware.bbf', simdir / 'firmware.bbf')
    shutil.copy(b / 'firmware.bbf', usb / 'firmware.bbf')
    for g in (Path(__file__).parent / 'gcode').glob('*.*gcode'):
        if g.name.isupper() or g.stem.isupper():
            shutil.copy(g, usb / g.name)
    shutil.copy(FW / '.dependencies/bootloader-mini-2.6.0/bootloader.bin', simdir / 'bootloader.bin')
    sim_path = FW / '.dependencies/mini404-0.9.10/qemu-system-buddy'
    port = Simulator._get_available_port()
    async with Simulator.run(simulator_path=sim_path, machine=MachineType.MINI,
                             firmware_path=simdir / 'firmware.bbf', tmpdir=tmp,
                             scriptio_port=port, mount_dir_as_flash=usb,
                             nographic=True, usbserial=False) as sim:
        async def drain():
            async for line in sim.parse_simulator_stdout():
                (out / 'sim_stdout.log').open('a').write(line + '\n')
        n = 0
        print('booting…', flush=True)
        await asyncio.sleep(a.wait)
        for st in a.steps.split(','):
            st = st.strip()
            if st == 'S':
                n += 1
                p = out / f'{n:02d}.png'
                await sim.screen_take_screenshot(p)
                print('shot', p, flush=True)
            elif st == 'R':
                await sim.encoder_rotate_right()
            elif st == 'L':
                await sim.encoder_rotate_left()
            elif st == 'C':
                await sim.encoder_click()
            elif st.startswith('W'):
                await asyncio.sleep(float(st[1:]))
            await asyncio.sleep(0.7)


asyncio.run(main())

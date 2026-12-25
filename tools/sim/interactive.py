"""Interactive MINI404 session: keeps the simulator running, executes commands appended to <out>/cmd.

usage: interactive.py <build_dir> <out_dir> [--keep-eeprom]
cmd lines (comma separated tokens): R, L, C, Rn/Ln (n twists), Wn (sec), S<name> (screenshot <name>.png),
  P (log X/Y/Z/E motor positions in mm as seen by the simulator), RESET (encoder-input::Reset), QUIT
Results go to <out>/result.log, one line per token.
"""
import asyncio, shutil, sys, argparse, logging, time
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
    ap.add_argument('--gdb', type=int, default=0, help='open a gdb stub on this TCP port')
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
    cmdf = out / 'cmd'; cmdf.write_text('')
    res = (out / 'result.log').open('w', buffering=1)
    port = Simulator._get_available_port()
    async with Simulator.run(simulator_path=sim_path, machine=MachineType.MINI,
                             firmware_path=simdir / 'firmware.bbf', tmpdir=tmp,
                             scriptio_port=port, mount_dir_as_flash=usb,
                             nographic=True, usbserial=False,
                             extra_arguments=['-gdb', f'tcp::{a.gdb}'] if a.gdb else None) as sim:
        res.write(f'{time.strftime("%T")} started\n')
        done = 0
        while True:
            lines = cmdf.read_text().splitlines()
            if len(lines) <= done:
                await asyncio.sleep(0.5)
                continue
            line = lines[done]; done += 1
            for st in [t.strip() for t in line.split(',') if t.strip()]:
                try:
                    if st == 'QUIT':
                        res.write('quit\n'); return
                    elif st == 'RESET':
                        await sim.command('encoder-input::Reset()')
                    elif st[0] in 'RL' and (len(st) == 1 or st[1:].isdigit()):
                        for _ in range(int(st[1:] or 1)):
                            await (sim.encoder_rotate_right() if st[0] == 'R' else sim.encoder_rotate_left())
                            await asyncio.sleep(0.4)
                    elif st == 'C':
                        await sim.encoder_click()
                    elif st[0] == 'W':
                        await asyncio.sleep(float(st[1:]))
                    elif st[0] == 'S':
                        await sim.screen_take_screenshot(out / f'{st[1:] or "shot"}.png')
                    elif st == 'P':
                        v = []
                        for ax in 'XYZE':
                            v.append(f'{ax}={await sim.command(f"{ax}::GetPosFloat()", readline=True)}')
                        st = 'P ' + ' '.join(v)
                    res.write(f'{time.strftime("%T")} {st}\n')
                except Exception as e:  # keep the session alive
                    res.write(f'{time.strftime("%T")} ERR {st}: {e!r}\n')
                await asyncio.sleep(0.6)
            res.write(f'{time.strftime("%T")} DONE {done}\n')


asyncio.run(main())

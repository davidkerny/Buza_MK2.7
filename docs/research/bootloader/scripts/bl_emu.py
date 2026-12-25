#!/usr/bin/env python3
"""Run the REAL drawing code of a Prusa MINI bootloader.bin in an emulator and capture the screen.

Unicorn executes the bootloader's own UI functions (splash, progress bar, status line, warning,
error, new-firmware and erase screens). The low-level ST7789 functions are hooked and fed into
a small ST7789 model that honours MADCTL (MY/MX/MV), CASET/RASET and RAMWR, so the output is
the picture a stock MINI shows (240x320 portrait) and the picture as seen on the
Buza landscape mount (GRAM rotated so the app's rot90 MADCTL 0xA0 frame reads upright).

This is how a patched bootloader is checked BEFORE it goes near a printer: same harness, two
binaries, compare the pictures.

Addresses are for bootloader-mini 2.6.0 (sha256 e0ce69d2...). Hooked functions:
  0x08008690 lcd_cmd(cmd, data*, len)   0x0800CB2C lcd_send_linebuf(len) (buffer 0x20001240)
  0x080058B0 delay_ms                   0x080059DA delay_us-ish
Usage:  bl_emu.py BOOTLOADER.bin OUTDIR [--prefix NAME]
Needs: pip install unicorn pillow. Read-only, no hardware.
"""
import argparse, os, struct, sys
from unicorn import Uc, UcError, UC_ARCH_ARM, UC_MODE_THUMB, UC_HOOK_CODE
from unicorn.arm_const import *
from PIL import Image

FLASH, RAM, LINEBUF = 0x08000000, 0x20000000, 0x20001240
RET_MAGIC = 0x0801FF00          # inside zero padding of the image: we stop when PC gets here
F_CMD, F_SEND, F_DELAY, F_DELAY2 = 0x08008690, 0x0800CB2C, 0x080058B0, 0x080059DA
F_CLEAR, F_SPLASH, F_BAR, F_STATUS = 0x0800875C, 0x080090DE, 0x08008B6C, 0x080095A8
F_PCT, F_WARN, F_ERR, F_NEWFW, F_ERASE = 0x08009AE4, 0x08009230, 0x08009468, 0x0800974C, 0x08009B1C
MADCTL_IMM_OFF = 0xA45C          # 'movs r3, #0xC0' feeding MADCTL in the init sequence
S = {'warning': 0x0801D210, 'prefix': 0x0801D390, 'verify': 0x0801D3AC, 'flash': 0x0801D3BF,
     'erase': 0x0801D394}


class ST7789:
    """GRAM 240 cols x 320 rows. MADCTL MY=0x80 MX=0x40 MV=0x20."""

    def __init__(s, madctl):
        s.gram = bytearray(240 * 320 * 2)
        s.madctl = madctl
        s.xs = s.xe = s.ys = s.ye = 0
        s.cx = s.cy = 0
        s.writing = False
        s.pend = b''

    def logical_size(s):
        return (320, 240) if s.madctl & 0x20 else (240, 320)

    def put(s, lx, ly, hi, lo):
        mv, mx, my = s.madctl & 0x20, s.madctl & 0x40, s.madctl & 0x80
        # ST7789 datasheet 8.12: MV exchanges row/col, then MX mirrors columns, MY mirrors rows
        if mv:
            col, row = ly, lx
        else:
            col, row = lx, ly
        if mx:
            col = 239 - col
        if my:
            row = 319 - row
        if 0 <= col < 240 and 0 <= row < 320:
            i = (row * 240 + col) * 2
            s.gram[i], s.gram[i + 1] = hi, lo

    def cmd(s, c, data):
        s.writing = False
        if c == 0x2A and len(data) >= 4:
            s.xs, s.xe = struct.unpack('>HH', data[:4])
        elif c == 0x2B and len(data) >= 4:
            s.ys, s.ye = struct.unpack('>HH', data[:4])
        elif c == 0x36 and data:
            s.madctl = data[0]
        elif c == 0x2C:
            s.cx, s.cy, s.writing, s.pend = s.xs, s.ys, True, b''
            if data:
                s.pixels(data)

    def pixels(s, data):
        if not s.writing:
            return
        data = s.pend + data
        n = len(data) // 2
        for i in range(n):
            s.put(s.cx, s.cy, data[2 * i], data[2 * i + 1])
            s.cx += 1
            if s.cx > s.xe:
                s.cx = s.xs
                s.cy += 1
                if s.cy > s.ye:
                    s.cy = s.ys
        s.pend = data[2 * n:]

    def image(s):
        im = Image.new('RGB', (240, 320))
        px = im.load()
        g = s.gram
        for r in range(320):
            for c in range(240):
                v = (g[(r * 240 + c) * 2] << 8) | g[(r * 240 + c) * 2 + 1]
                px[c, r] = (((v >> 11) & 31) * 255 // 31, ((v >> 5) & 63) * 255 // 63, (v & 31) * 255 // 31)
        return im


def portrait_view(gram_img):
    """What a stock MINI shows (panel in its native place, knob below the screen): the stock
    MADCTL 0xC0 (MY|MX) stores the picture rotated 180 deg in GRAM."""
    return gram_img.transpose(Image.ROTATE_180)


def as_mounted(gram_img):
    """Picture as seen on the Buza landscape mount. The panel (with its knob) is turned 90 deg
    counter-clockwise against the MINI (knob below -> knob right); the app's rot90 compensates with
    MADCTL 0xA0, confirmed upright on the printer. So the viewer sees the stock portrait picture
    turned 90 deg CCW = GRAM turned 90 deg CW. Cross-check: under the ST7789 model above, a landscape
    pixel (x,y) written with MADCTL 0xA0 lands at GRAM(col=y,row=319-x), i.e. the same mapping."""
    return gram_img.transpose(Image.ROTATE_270)


class Emu:
    def __init__(s, binpath, madctl=None):
        s.bin = open(binpath, 'rb').read()
        s.mu = Uc(UC_ARCH_ARM, UC_MODE_THUMB)
        mu = s.mu
        mu.mem_map(FLASH, 0x20000)
        mu.mem_write(FLASH, s.bin)
        mu.mem_map(RAM, 0x20000)
        mu.mem_map(0x10000000, 0x10000)            # CCM
        mu.mem_map(0x40000000, 0x100000)           # APB/AHB1 peripherals (reads 0)
        mu.mem_map(0x50000000, 0x100000)           # AHB2 (USB OTG)
        mu.mem_map(0xE0000000, 0x100000)           # SCB/SysTick
        # .data initialisers (reset handler copies 0x0801D960 -> 0x20000068 .. 0x2000067C)
        mu.mem_write(0x20000068, s.bin[0x1D960:0x1D960 + 0x614])
        mu.reg_write(UC_ARM_REG_C1_C0_2, mu.reg_read(UC_ARM_REG_C1_C0_2) | (0xF << 20))
        mu.reg_write(UC_ARM_REG_FPEXC, 0x40000000)
        imm = s.bin[MADCTL_IMM_OFF]
        s.lcd = ST7789(madctl if madctl is not None else imm)
        s.madctl_from_bin = imm
        s.delays = 0
        s.max_delays = 10 ** 9
        mu.hook_add(UC_HOOK_CODE, s.hook, begin=FLASH, end=FLASH + 0x20000)

    def ret(s):
        lr = s.mu.reg_read(UC_ARM_REG_LR)
        s.mu.reg_write(UC_ARM_REG_PC, lr | 1)

    def hook(s, mu, addr, size, _):
        if addr == RET_MAGIC:
            mu.emu_stop()
        elif addr == F_CMD:
            c = mu.reg_read(UC_ARM_REG_R0) & 0xFF
            p, n = mu.reg_read(UC_ARM_REG_R1), mu.reg_read(UC_ARM_REG_R2) & 0xFFFF
            data = bytes(mu.mem_read(p, n)) if p and n else b''
            s.lcd.cmd(c, data)
            s.ret()
        elif addr == F_SEND:
            n = mu.reg_read(UC_ARM_REG_R0) & 0xFFFF
            s.lcd.pixels(bytes(mu.mem_read(LINEBUF, n)))
            s.ret()
        elif addr in (F_DELAY, F_DELAY2):
            s.delays += 1
            if s.delays >= s.max_delays:
                mu.emu_stop()
            else:
                s.ret()

    def call(s, fn, *args, max_delays=10 ** 9, stack_args=()):
        mu = s.mu
        sp = RAM + 0x1F000
        for i, a in enumerate(stack_args):
            mu.mem_write(sp + 4 * i, struct.pack('<I', a))
        mu.reg_write(UC_ARM_REG_SP, sp)
        for r, a in zip((UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3), args):
            mu.reg_write(r, a & 0xFFFFFFFF)
        mu.reg_write(UC_ARM_REG_LR, RET_MAGIC | 1)
        s.delays, s.max_delays = 0, max_delays
        try:
            mu.emu_start(fn | 1, RET_MAGIC, count=60_000_000)
        except UcError as e:
            pc = mu.reg_read(UC_ARM_REG_PC)
            print(f'  ! {fn:#x}: {e} at pc {pc:#x}', file=sys.stderr)

    def scratch_str(s, addr, text):
        s.mu.mem_write(addr, text.encode() + b'\0')
        return addr


def run_all(binpath, outdir, prefix, only=None):
    os.makedirs(outdir, exist_ok=True)
    shots = []

    class Done(Exception):
        pass

    def shot(name, e):
        g = e.lcd.image()
        portrait_view(g).save(f'{outdir}/{prefix}_{name}_portrait_240x320.png')
        m = as_mounted(g)
        m.save(f'{outdir}/{prefix}_{name}_as_mounted_320x240.png')
        shots.append((name, portrait_view(g), m))
        if only == 'splash':
            raise Done

    def fresh():  # noqa
        e = Emu(binpath)
        e.lcd.cmd(0x36, bytes([e.madctl_from_bin]))
        e.call(F_CLEAR, 0)
        return e

    try:
        _screens(fresh, shot, bar=RAM + 0x1E000)
    except Done:
        pass
    return shots


def _screens(fresh, shot, bar):
    # 1 boot splash with version, bar 0 then 60 %
    e = fresh(); e.call(F_SPLASH, 1)
    e.mu.mem_write(bar, b'\0\0')
    e.call(F_BAR, bar, 0, 0); e.call(F_BAR, bar, 124, 1)
    shot('01_boot_splash_verifying_app', e)
    # 2 USB update: 'Verifying firmware'
    e = fresh(); e.call(F_SPLASH, 0); e.call(F_STATUS, S['verify'])
    e.mu.mem_write(bar, b'\0\0'); e.call(F_BAR, bar, 0, 0); e.call(F_BAR, bar, 70, 1)
    shot('02_usb_verifying_bbf', e)
    # 3 'Flashing firmware...  42%'
    e = fresh(); e.call(F_SPLASH, 0)
    e.mu.mem_write(bar, b'\0\0'); e.call(F_BAR, bar, 0, 0); e.call(F_BAR, bar, 87, 1)
    e.call(F_PCT, S['flash'], 42)
    shot('03_flashing_percent', e)
    # 4 erase XFLASH & EEPROM
    e = fresh(); e.call(F_SPLASH, 0); e.call(F_STATUS, S['erase'])
    shot('04_erasing_xflash_eeprom', e)
    # 5/6 orange warning: signature (6) / hash (7) failed, IGNORE / CANCEL
    for code, nm in ((6, '05_warning_signature_IGNORE_CANCEL'), (7, '06_warning_hash')):
        e = fresh(); e.call(F_WARN, S['prefix'], code, max_delays=2); shot(nm, e)
    # 7 red error screens, all 16 table entries
    for idx in range(16):
        e = fresh(); e.call(F_ERR, S['prefix'], idx, 0, max_delays=2)
        shot(f'07_error_{idx:02d}', e)
    # 8 DON'T PANIC erase confirmation
    e = fresh(); e.call(F_ERASE, max_delays=2); shot('08_dont_panic_erase', e)
    # 9 new firmware found on USB (FLASH / SKIP, 30 s countdown)
    e = fresh()
    info = RAM + 0x1D000
    e.mu.mem_write(info, bytes(64))
    e.mu.mem_write(info, struct.pack('<BBB', 6, 4, 2))          # version guess, fields unknown
    fname = e.scratch_str(RAM + 0x1D100, 'BUZA_MK27_9.2.0_buzaR3-200.bbf')
    e.call(F_NEWFW, info, 0, fname, max_delays=3)
    shot('09_new_firmware_found', e)


def sheet(shots, path, which):
    W, H = (240, 320) if which == 1 else (320, 240)
    cols = 6
    rows = (len(shots) + cols - 1) // cols
    sh = Image.new('RGB', (cols * (W + 8) + 8, rows * (H + 8) + 8), (40, 40, 40))
    for i, s in enumerate(shots):
        sh.paste(s[which], (8 + (i % cols) * (W + 8), 8 + (i // cols) * (H + 8)))
    sh.save(path)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('bin'); p.add_argument('outdir'); p.add_argument('--prefix', default='mini')
    p.add_argument('--only', choices=['splash'], help='stop after the boot splash')
    a = p.parse_args()
    shots = run_all(a.bin, a.outdir, a.prefix, a.only)
    sheet(shots, f'{a.outdir}/{a.prefix}_SCREENS_portrait.png', 1)
    sheet(shots, f'{a.outdir}/{a.prefix}_SCREENS_as_mounted.png', 2)
    print(f'{len(shots)} screens -> {a.outdir}')

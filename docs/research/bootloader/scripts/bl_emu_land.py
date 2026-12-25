#!/usr/bin/env python3
"""Landscape-prototype checker for the Prusa MINI bootloader 2.6.0 (Unicorn, no hardware).

Runs two binaries (REF = stock/logo-only, DUT = landscape-patched) through the same harness and checks:
  screens  every screen bl_emu.py can draw (splash, verifying, flashing %, erasing, 2 warnings, 16 errors,
           DON'T PANIC, new firmware), plus extra states: warning/new-firmware with the knob moved to the
           2nd button, countdown ticks, and the progress bar from 0 to 100 %.
  stream   the RAMWR pixel byte stream of every screen must be byte-identical REF vs DUT (only CASET/RASET/
           MADCTL may differ), every DUT window must be the band-mapped REF window, and every pixel must
           land on the panel (no wrap, no out-of-range write).
  memory   line-buffer bounds: any write by the renderer (lcd_clear, lcd_fill_rect, linebuf_fill_rect,
           draw_rounded_rect_aa, draw_glyph, the hook) outside the 7 680-B buffer and the stack is an error;
           any write to flash, or to RAM between .bss end and the stack (except the hook's 4-B stash) is
           an error; lcd_send_linebuf length must be <= 7 680.
  main     main() from Reset_Handler with a small MMIO model, three boot scenarios (valid-looking app,
           blank app = error 12, update flag 0xAA without USB = error 2). The basic-block trace outside
           the LCD window functions, all peripheral writes and all flash writes must be identical REF vs DUT.
Outputs (OUTDIR): <screen>.png as seen on the landscape-mounted panel (320x240), ALL.png, REPORT.txt.
Usage: bl_emu_land.py REF.bin DUT.bin OUTDIR [--bands 0:35,215:52,270:68 --xoff 40]
"""
import argparse, hashlib, os, struct, sys
from unicorn import (Uc, UcError, UC_ARCH_ARM, UC_MODE_THUMB, UC_HOOK_CODE, UC_HOOK_BLOCK, UC_HOOK_MEM_WRITE,
                     UC_HOOK_MEM_READ, UC_PROT_READ, UC_PROT_EXEC, UC_PROT_ALL)
from unicorn.arm_const import *
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_emu as B  # noqa: E402

LINEBUF, LINEBUF_LEN = 0x20001240, 7680
BSS_END, STASH = 0x20003064, 0x20010000
F_CASET, F_RASET, F_RESET, F_MAIN, F_JUMP = 0x0800870C, 0x08008734, 0x0800E488, 0x08009CF4, 0x080041D0
F_UECC = 0x0800C084   # uECC_verify: optionally stubbed to 'valid' (an emulator cannot sign a fake app)
UWTICK = 0x20000BFC
HOOK_LO, HOOK_HI = 0x0801E000, 0x0801E200
RENDER_FNS = [(0x080046D4, 100), (0x0800875C, 80), (0x080087AC, 296), (0x08008902, 618), (0x08008E80, 484),
              (HOOK_LO, 0x200)]
# excluded from the trace comparison: the window functions, the hook, and lcd_cmd's entry block (its calls are
# compared separately as the LCD command sequence: the DUT sends CASET from the raset hook instead of from caset)
WINDOW_FNS = [(F_CASET, 40), (F_RASET, 40), (HOOK_LO, 0x200), (0x08008690, 124)]
APP_STOP = 0x080FFF00


class Panel(B.ST7789):
    def __init__(s, madctl):
        super().__init__(madctl)
        s.log, s.errors, s.stream, s.cmds = [], [], bytearray(), []
        s.win_px = s.sent_px = 0

    def put(s, lx, ly, hi, lo):
        w, h = s.logical_size()
        if not (0 <= lx < w and 0 <= ly < h):
            s.errors.append(f'pixel outside the {w}x{h} panel at ({lx},{ly})')
        super().put(lx, ly, hi, lo)

    def close_ramwr(s):
        if s.writing and s.sent_px > s.win_px:
            s.errors.append(f'RAMWR wrapped: {s.sent_px} px into a {s.win_px}-px window {s.log[-1]}')

    def cmd(s, c, data):
        s.cmds.append(c)
        if c in (0x2A, 0x2B, 0x2C, 0x36):
            s.close_ramwr()
        if c == 0x2C:   # before super(): RAMWR may carry pixel data itself (draw_glyph sends it that way)
            if s.xe < s.xs or s.ye < s.ys:
                s.errors.append(f'inverted window {(s.xs, s.xe, s.ys, s.ye)}')
            s.log.append((s.xs, s.xe, s.ys, s.ye))
            s.win_px, s.sent_px = (s.xe - s.xs + 1) * (s.ye - s.ys + 1), 0
        super().cmd(c, data)

    def pixels(s, data):
        if s.writing:
            s.stream += data
            s.sent_px += len(data) // 2
        super().pixels(data)


class Emu:
    def __init__(s, binpath, flash_extra=None):
        s.bin = open(binpath, 'rb').read()
        mu = s.mu = Uc(UC_ARCH_ARM, UC_MODE_THUMB)
        mu.mem_map(0x08000000, 0x100000, UC_PROT_READ | UC_PROT_EXEC)   # 1 MB flash, read/exec only
        img = bytearray(b'\xff' * 0x100000)
        img[:len(s.bin)] = s.bin
        for addr, blob in (flash_extra or {}).items():
            img[addr - 0x08000000:addr - 0x08000000 + len(blob)] = blob
        mu.mem_write(0x08000000, bytes(img))
        mu.mem_map(0x00000000, 0x100000, UC_PROT_READ | UC_PROT_EXEC)   # boot alias
        mu.mem_write(0, bytes(img))
        mu.mem_map(0x1FFF0000, 0x10000)                                  # system memory + OTP (erased)
        mu.mem_write(0x1FFF7800, b'\xff' * 0x400)
        # OTP lock byte of block 0: 0x00 = locked, as on a production board. With 0xFF AND PC7 read low 10x,
        # main (0x0800A03C) skips all UI and jumps straight to the app (factory path).
        mu.mem_write(0x1FFF7A00, b'\x00')
        mu.mem_map(0x20000000, 0x20000)
        mu.mem_map(0x10000000, 0x10000)
        mu.mem_map(0x40000000, 0x100000)
        mu.mem_map(0x50000000, 0x100000)
        mu.mem_map(0xA0000000, 0x1000)
        mu.mem_map(0x42000000, 0x2000000)                                # peripheral bit-band alias
        mu.mem_map(0x22000000, 0x400000)                                 # SRAM bit-band alias (128 KB)
        mu.hook_add(UC_HOOK_MEM_WRITE, s.on_bitband_w, begin=0x42000000, end=0x43FFFFFF)
        mu.hook_add(UC_HOOK_MEM_READ, s.on_bitband_r, begin=0x42000000, end=0x43FFFFFF)
        mu.hook_add(UC_HOOK_MEM_WRITE, s.on_bitband_w, begin=0x22000000, end=0x223FFFFF)
        mu.hook_add(UC_HOOK_MEM_READ, s.on_bitband_r, begin=0x22000000, end=0x223FFFFF)
        mu.mem_map(0xE0000000, 0x100000)
        mu.mem_write(0x20000068, s.bin[0x1D960:0x1D960 + 0x614])
        mu.reg_write(UC_ARM_REG_C1_C0_2, mu.reg_read(UC_ARM_REG_C1_C0_2) | (0xF << 20))
        mu.reg_write(UC_ARM_REG_FPEXC, 0x40000000)
        s.lcd = Panel(s.bin[B.MADCTL_IMM_OFF])
        s.madctl_from_bin = s.bin[B.MADCTL_IMM_OFF]
        s.delays, s.max_delays = 0, 10 ** 9
        s.errors, s.trace, s.mmio, s.flashw = [], [], [], []
        s.min_sp = 0x20020000
        s.stack_lo = 0x20018000
        s.tracing = False
        s.stopped_at = None
        s.ecc_ok = False
        for a in (B.RET_MAGIC, APP_STOP, F_JUMP, F_UECC, B.F_CMD, B.F_SEND, B.F_DELAY, B.F_DELAY2):   # single-address hooks: fast
            mu.hook_add(UC_HOOK_CODE, s.hook, begin=a, end=a)
        # writes to the stack and to the line buffer itself are legal and frequent: not hooked
        mu.hook_add(UC_HOOK_MEM_WRITE, s.on_write, begin=0x20000000, end=LINEBUF - 1)
        mu.hook_add(UC_HOOK_MEM_WRITE, s.on_write, begin=LINEBUF + LINEBUF_LEN, end=0x20017FFF)
        mu.hook_add(UC_HOOK_MEM_WRITE, s.on_write, begin=0x40000000, end=0x5FFFFFFF)

    def enable_trace(s):
        s.tracing = True
        s.mu.hook_add(UC_HOOK_BLOCK, s.on_block, begin=0x08000000, end=0x080FFFFF)

    # -- hooks ---------------------------------------------------------------------------------
    def ret(s):
        s.mu.reg_write(UC_ARM_REG_PC, s.mu.reg_read(UC_ARM_REG_LR) | 1)

    def hook(s, mu, addr, size, _):
        if addr in (B.RET_MAGIC, APP_STOP, F_JUMP):
            s.stopped_at = addr
            mu.emu_stop()
        elif addr == F_UECC:
            if s.ecc_ok:
                mu.reg_write(UC_ARM_REG_R0, 1)
                s.ret()
        elif addr == B.F_CMD:
            c = mu.reg_read(UC_ARM_REG_R0) & 0xFF
            p, n = mu.reg_read(UC_ARM_REG_R1), mu.reg_read(UC_ARM_REG_R2) & 0xFFFF
            s.lcd.cmd(c, bytes(mu.mem_read(p, n)) if p and n else b'')
            s.ret()
        elif addr == B.F_SEND:
            n = mu.reg_read(UC_ARM_REG_R0) & 0xFFFF
            if n > LINEBUF_LEN:
                s.errors.append(f'lcd_send_linebuf({n}) > {LINEBUF_LEN}')
            s.lcd.pixels(bytes(mu.mem_read(LINEBUF, min(n, LINEBUF_LEN))))
            s.ret()
        elif addr in (B.F_DELAY, B.F_DELAY2):
            s.delays += 1
            s.tick(5)
            if s.delays >= s.max_delays:
                s.stopped_at = addr
                mu.emu_stop()
            else:
                s.ret()

    def tick(s, n=1):
        t = struct.unpack('<I', s.mu.mem_read(UWTICK, 4))[0]
        s.mu.mem_write(UWTICK, struct.pack('<I', (t + n) & 0xFFFFFFFF))

    def on_block(s, mu, addr, size, _):
        if s.tracing and not any(a <= addr < a + n for a, n in WINDOW_FNS):
            s.trace.append(addr)

    def on_write(s, mu, access, addr, size, value, _):
        pc = mu.reg_read(UC_ARM_REG_PC)
        if 0x08000000 <= addr < 0x08100000 or addr < 0x00100000:
            s.errors.append(f'write to flash {addr:#x} by pc {pc:#x}')
        elif 0x20000000 <= addr < 0x20020000:
            in_stack = addr >= s.stack_lo
            if any(a <= pc < a + n for a, n in RENDER_FNS):
                if not (LINEBUF <= addr < LINEBUF + LINEBUF_LEN or in_stack or STASH <= addr < STASH + 4):
                    s.errors.append(f'renderer write outside line buffer/stack: {addr:#x} ({size} B) by pc {pc:#x}')
            elif BSS_END <= addr < s.stack_lo and not (STASH <= addr < STASH + 4) and not s.allow_heap(addr):
                s.errors.append(f'stray RAM write {addr:#x} by pc {pc:#x}')
        elif addr >= 0x40000000 and s.tracing:
            s.mmio.append((pc, addr, size, value & 0xFFFFFFFF))

    @staticmethod
    def _bb(addr):
        base = 0x40000000 if addr >= 0x42000000 else 0x20000000
        off = addr - (base + 0x02000000)
        return base + (off >> 5), (off >> 2) & 7

    def on_bitband_w(s, mu, access, addr, size, value, _):
        byte, bit = s._bb(addr)
        b = mu.mem_read(byte, 1)[0]
        b = (b | (1 << bit)) if value & 1 else (b & ~(1 << bit))
        mu.mem_write(byte, bytes([b]))
        if s.tracing:
            s.mmio.append((mu.reg_read(UC_ARM_REG_PC), addr, size, value & 1))

    def on_bitband_r(s, mu, access, addr, size, value, _):
        byte, bit = s._bb(addr)
        if byte >= 0x40000000 and hasattr(s, 'on_read'):
            s.on_read(mu, access, byte & ~3, 4, 0, None)
        v = (mu.mem_read(byte, 1)[0] >> bit) & 1
        mu.mem_write(addr & ~3, struct.pack('<I', v))

    def paint_stack(s, top):
        s.mu.mem_write(s.stack_lo, b'\xa5' * (top - s.stack_lo))
        s.paint_top = top

    def measure_stack(s):
        m = bytes(s.mu.mem_read(s.stack_lo, s.paint_top - s.stack_lo))
        i = next((k for k, b in enumerate(m) if b != 0xA5), len(m))
        s.min_sp = min(s.min_sp, s.stack_lo + i)

    def allow_heap(s, addr):
        return False

    # -- calls ---------------------------------------------------------------------------------
    def call(s, fn, *args, max_delays=10 ** 9, stack_args=(), count=80_000_000):
        mu = s.mu
        sp = 0x2001C000             # emulator scratch args live above, at 0x2001D000/0x2001E000
        s.stack_lo = 0x20018000
        for i, a in enumerate(stack_args):
            mu.mem_write(sp + 4 * i, struct.pack('<I', a))
        mu.reg_write(UC_ARM_REG_SP, sp)
        s.paint_stack(sp)
        for r, a in zip((UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3), args):
            mu.reg_write(r, a & 0xFFFFFFFF)
        mu.reg_write(UC_ARM_REG_LR, B.RET_MAGIC | 1)
        s.delays, s.max_delays = 0, max_delays
        try:
            mu.emu_start(fn | 1, B.RET_MAGIC, count=count)
        except UcError as e:
            s.errors.append(f'CRASH in {fn:#x}: {e} at pc {mu.reg_read(UC_ARM_REG_PC):#x}')
        s.measure_stack()

    def scratch_str(s, addr, text):
        s.mu.mem_write(addr, text.encode() + b'\0')
        return addr


# ---- MMIO model for main() ---------------------------------------------------------------------
class MainEmu(Emu):
    """Enough of RCC/PWR/FLASH/SPI/I2C/RNG/USB for main() to boot. Reads return 'ready' values."""

    def __init__(s, binpath, flash_extra=None, dx_flag=0x00):
        super().__init__(binpath, flash_extra)
        s.mu.hook_add(UC_HOOK_MEM_READ, s.on_read, begin=0x40000000, end=0x5FFFFFFF)
        s.mu.hook_add(UC_HOOK_MEM_READ, s.on_tick_read, begin=UWTICK, end=UWTICK + 3)
        s.mu.mem_write(0x20000000, bytes([dx_flag]))
        s.reads = 0

    def on_tick_read(s, mu, access, addr, size, value, _):
        s.reads += 1
        if s.reads % 4 == 0:
            t = struct.unpack('<I', mu.mem_read(UWTICK, 4))[0]
            mu.mem_write(UWTICK, struct.pack('<I', t + 1))

    def on_read(s, mu, access, addr, size, value, _):
        a = addr & ~3
        cur = struct.unpack('<I', mu.mem_read(a, 4))[0]
        v = cur
        if a == 0x40023800:                       # RCC_CR: *RDY follow *ON
            v = cur | ((cur & 1) << 1) | ((cur >> 16 & 1) << 17) | ((cur >> 24 & 1) << 25) | ((cur >> 26 & 1) << 27)
        elif a == 0x40023808:                     # RCC_CFGR: SWS = SW
            v = (cur & ~0xC) | ((cur & 3) << 2)
        elif a == 0x40023874:                     # RCC_CSR: LSIRDY
            v = cur | ((cur & 1) << 1)
        elif a == 0x40007004:                     # PWR_CSR: VOSRDY
            v = cur | (1 << 14)
        elif a in (0x40003808, 0x40003C08, 0x40013008):   # SPI SR: TXE|RXNE, not busy
            v = 0x3
        elif a == 0x40005414:                     # I2C1 SR1: SB ADDR BTF RXNE TXE
            v = 0xC7
        elif a == 0x40005418:                     # I2C1 SR2: MSL, not BUSY
            v = 0x1
        elif a == 0x50060804:                     # RNG SR: DRDY
            v = 0x1
        elif a in (0x40040010, 0x50000010):       # OTG GRSTCTL: AHBIDL, resets done
            v = 0x80000000
        elif a in (0x40040014, 0x50000014):       # OTG GINTSTS: host mode, nothing pending
            v = 0x1
        elif a == 0x40023C0C:                     # FLASH_SR: not busy
            v = 0
        if v != cur:
            mu.mem_write(a, struct.pack('<I', v))


def fake_app(valid_len=1024):
    """App image at 0x08020000: SHA-256 + length header as the bootloader expects, garbage signature,
    vector table at 0x08020200 whose reset vector is the emulator stop address."""
    import hashlib as H
    body = bytearray(b'\x00' * (480 + valid_len))
    struct.pack_into('<I', body, 0, valid_len)          # 0x08020020: length
    vec = struct.pack('<II', 0x20020000, APP_STOP | 1)
    body[0x1E0:0x1E0 + 8] = vec                         # 0x08020200 = 0x08020020 + 0x1E0
    digest = H.sha256(bytes(body)).digest()
    img = digest + bytes(body) + b'\x5a' * 64           # signature right after the image (invalid)
    return {0x08020000: img}


def run_main(binpath, scenario):
    extra = {} if scenario == 'blank_app' else fake_app()
    flag = 0xAA if scenario == 'update_flag_no_usb' else 0x00
    e = MainEmu(binpath, extra, flag)
    e.ecc_ok = scenario in ('valid_app', 'update_flag_no_usb')
    e.enable_trace()
    e.mu.reg_write(UC_ARM_REG_SP, 0x20020000)
    e.stack_lo = 0x20018000
    e.mu.reg_write(UC_ARM_REG_LR, B.RET_MAGIC | 1)
    e.max_delays = 20000
    e.paint_stack(0x20020000)
    try:
        e.mu.emu_start(F_RESET | 1, B.RET_MAGIC, count=400_000_000)
    except UcError as ex:
        e.errors.append(f'CRASH in main ({scenario}): {ex} at pc {e.mu.reg_read(UC_ARM_REG_PC):#x}')
    e.measure_stack()
    return e


# ---- expected mapping ---------------------------------------------------------------------------
def mapped(win, bands, xoff):
    x0, x1, y0, y1 = win
    if (x0, x1, y0, y1) == (0, 239, 0, 319):
        return (0, 319, 0, 239)
    sh = 0
    if y0 < 320:
        for ymin, s in bands:
            if y0 >= ymin:
                sh = s
    ny0 = max(0, y0 - sh)
    ny1 = ny0 + (y1 - y0)
    if ny1 > 239:
        ny1, ny0 = 239, min(ny0, 239)
    return (x0 + xoff, x1 + xoff, ny0, ny1)


# ---- screens -------------------------------------------------------------------------------------
def screens(binpath):
    shots = []

    def fresh():
        e = Emu(binpath)
        e.lcd.cmd(0x36, bytes([e.madctl_from_bin]))
        e.call(B.F_CLEAR, 0)
        return e

    def shot(name, e):
        e.lcd.close_ramwr()
        shots.append((name, e))

    B._screens(fresh, shot, bar=0x2001E000)
    # extra states
    bar = 0x2001E000
    e = fresh(); e.call(B.F_SPLASH, 1); e.mu.mem_write(bar, b'\0\0')
    for pct in (0, 25, 50, 75, 100):
        e.call(B.F_BAR, bar, pct * 206 // 100, 1)
    shot('10_splash_bar_0_to_100', e)
    e = fresh(); e.call(B.F_SPLASH, 0); e.call(0x0800971C, B.S['verify'], 7)   # draw_countdown
    shot('11_status_countdown', e)
    for code, nm in ((6, '12_warning_long_loop'),):
        e = fresh(); e.call(B.F_WARN, B.S['prefix'], code, max_delays=40); shot(nm, e)
    e = fresh()
    info = 0x2001D000
    e.mu.mem_write(info, bytes(64)); e.mu.mem_write(info, struct.pack('<BBB', 6, 4, 2))
    fname = e.scratch_str(0x2001D100, 'BUZA_MK27_9.2.0_buzaR3-200.bbf')
    e.call(B.F_NEWFW, info, 1, fname, max_delays=40)
    shot('13_new_firmware_variant_countdown', e)
    return shots


def view(e):
    return B.as_mounted(e.lcd.image())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ref'); ap.add_argument('dut'); ap.add_argument('out')
    ap.add_argument('--bands', default='0:37,215:48,270:65'); ap.add_argument('--xoff', type=int, default=40)
    ap.add_argument('--skip-main', action='store_true')
    ap.add_argument('--skip-screens', action='store_true')
    a = ap.parse_args()
    bands = [tuple(int(v) for v in p.split(':')) for p in a.bands.split(',')]
    os.makedirs(a.out, exist_ok=True)
    rep, fails = [], 0
    R, D = ([], []) if a.skip_screens else (screens(a.ref), screens(a.dut))
    assert [n for n, _ in R] == [n for n, _ in D]
    tiles = []
    for (name, r), (_, d) in zip(R, D):
        errs = list(d.errors) + list(d.lcd.errors)
        ref_errs = list(r.errors) + list(r.lcd.errors)
        if r.lcd.cmds != d.lcd.cmds:
            errs.append('LCD command sequence differs')
        if bytes(r.lcd.stream) != bytes(d.lcd.stream):
            errs.append(f'pixel stream differs ({len(r.lcd.stream)} vs {len(d.lcd.stream)} B)')
        if len(r.lcd.log) != len(d.lcd.log):
            errs.append(f'window count differs {len(r.lcd.log)} vs {len(d.lcd.log)}')
        else:
            bad = [(w, v) for w, v in zip(r.lcd.log, d.lcd.log) if mapped(w, bands, a.xoff) != v]
            if bad:
                errs.append(f'{len(bad)} windows not band-mapped, e.g. {bad[0]}')
        ys = [w[3] for w in d.lcd.log if w != (0, 319, 0, 239)]
        img = view(d)
        img.save(f'{a.out}/{name}.png')
        view(r).save(f'{a.out}/{name}_ref_as_mounted.png')
        tiles.append((name, img))
        st = 'OK' if not errs else 'FAIL'
        fails += bool(errs)
        rep.append(f'{st:4} {name}: {len(d.lcd.log)} windows, stream {len(d.lcd.stream)} B, lowest row {max(ys) if ys else "-"}, '
                   f'min SP {d.min_sp:#x}' + (f'  REF-errors {ref_errs[:2]}' if ref_errs else ''))
        rep += [f'       ! {x}' for x in errs[:6]]
    # main() scenarios
    if not a.skip_main:
        for sc in ('valid_app', 'unsigned_app', 'blank_app', 'update_flag_no_usb'):
            r, d = run_main(a.ref, sc), run_main(a.dut, sc)
            errs = list(d.errors) + list(d.lcd.errors)
            same_trace = r.trace == d.trace
            same_mmio = r.mmio == d.mmio
            if not same_trace:
                k = next((i for i, (x, y) in enumerate(zip(r.trace, d.trace)) if x != y), min(len(r.trace), len(d.trace)))
                errs.append(f'block trace differs at #{k}: {r.trace[k-2:k+3] if k < len(r.trace) else "end"} vs '
                            f'{d.trace[k-2:k+3] if k < len(d.trace) else "end"}')
            if not same_mmio:
                errs.append(f'MMIO writes differ ({len(r.mmio)} vs {len(d.mmio)})')
            if bytes(r.lcd.stream) != bytes(d.lcd.stream):
                errs.append('pixel stream differs')
            if r.lcd.cmds != d.lcd.cmds:
                errs.append('LCD command sequence differs')
            img = view(d); tiles.append((f'main_{sc} (real main() from reset)', img)); img.save(f'{a.out}/main_{sc}.png'); view(r).save(f'{a.out}/main_{sc}_ref_as_mounted.png')
            stop = {F_JUMP: 'jump_to_app reached', APP_STOP: 'app reset reached', B.RET_MAGIC: 'main returned',
                    B.F_DELAY: 'waiting (delay budget used up, screen idle)'}.get(d.stopped_at, f'stopped at {d.stopped_at}')
            st = 'OK' if not errs else 'FAIL'
            fails += bool(errs)
            rep.append(f'{st:4} main/{sc}: {stop}; {len(d.trace)} blocks, {len(d.mmio)} MMIO writes, trace identical {same_trace}, '
                       f'MMIO identical {same_mmio}, windows {len(d.lcd.log)}, min SP {d.min_sp:#x}, REF stop {r.stopped_at}')
            rep += [f'       ! {x}' for x in errs[:6]]
    # contact sheet
    W, H, cols = 320, 240, 5
    rows = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (cols * (W + 10) + 10, rows * (H + 24) + 10), (40, 40, 40))
    dr = ImageDraw.Draw(sh)
    for i, (n, im) in enumerate(tiles):
        x, y = 10 + (i % cols) * (W + 10), 10 + (i // cols) * (H + 24)
        sh.paste(im, (x, y + 14)); dr.text((x, y), n, fill=(220, 220, 220))
    if tiles:
        sh.save(f'{a.out}/ALL.png')
    rep.append(f'== {fails} failing checks; REF {hashlib.sha256(open(a.ref,"rb").read()).hexdigest()[:16]} '
               f'DUT {hashlib.sha256(open(a.dut,"rb").read()).hexdigest()[:16]}; bands {bands} xoff {a.xoff}')
    open(f'{a.out}/REPORT.txt', 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()

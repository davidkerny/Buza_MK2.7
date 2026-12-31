#!/usr/bin/env python3
"""Landscape-prototype checker for the Prusa MINI bootloader 2.6.0 (Unicorn, no hardware).

Runs two binaries (REF = stock/logo-only, DUT = landscape-patched) through the same harness and checks:
  screens  every screen bl_emu.py can draw (splash, verifying, flashing %, erasing, 2 warnings, 16 errors,
           DON'T PANIC, new firmware), plus extra states: warning/new-firmware with the knob moved to the
           2nd button, countdown ticks, and the progress bar from 0 to 100 %.
  splash   (splash, verifying, flashing, erasing, bar, countdown) the drawing calls and the RAMWR pixel stream must be
           identical REF vs DUT, only the windows move.
  text     (warnings, errors, DON'T PANIC, new firmware) the same words in the same places of the screen, broken for the
           wide box; every letter inside the 10-px side margins, no letter over another one; buttons and line at their
           new places; the knob gives the same answer after the same time.
  windows  every DUT window must be the one computed from the DUT's own drawing calls and the band table of
           bl_landscape.py, and every pixel must land on the panel (no wrap, no out-of-range write).
  memory   line-buffer bounds: any write by the renderer (lcd_clear, lcd_fill_rect, linebuf_fill_rect,
           draw_rounded_rect_aa, draw_glyph, the hook) outside the 7 680-B buffer and the stack is an error;
           any write to flash, or to RAM between .bss end and the stack (except the hook's 6-B stash) is
           an error; lcd_send_linebuf length must be <= 7 680.
  main     main() from Reset_Handler with a small MMIO model, three boot scenarios (valid-looking app,
           blank app = error 12, update flag 0xAA without USB = error 2). The basic-block trace outside
           the LCD window functions, all peripheral writes and all flash writes must be identical REF vs DUT
           (with an error on the screen: outside all the drawing functions).
  update   main() from Reset_Handler, moved to S6 "Verifying firmware" with a bbf in memory instead of a USB stick,
           through erase, programming and the boot check to jump_to_app: signed, unsigned (the REF asks, the DUT
           flashes and its screen equals the signed one), damaged (both warn, the old app stays), unsigned with an
           intact appendix (both refuse, the old app stays).
  files    bbf_find_newest on a FAT16 stick made in memory (long names, deleted and orphaned entries, two versions, a
           directory longer than one sector): the same file and result as the REF, and its long name on the screen.
Outputs (OUTDIR): <screen>.png as seen on the landscape-mounted panel (320x240), ALL.png, REPORT.txt.
Usage: bl_emu_land.py REF.bin DUT.bin OUTDIR [--only screens|main|update|files]
       (the parts are independent and can run side by side, each with its own OUTDIR)
"""
import argparse, hashlib, os, re, struct, sys
from unicorn import (Uc, UcError, UC_ARCH_ARM, UC_MODE_THUMB, UC_HOOK_CODE, UC_HOOK_BLOCK, UC_HOOK_MEM_WRITE,
                     UC_HOOK_MEM_READ, UC_PROT_READ, UC_PROT_EXEC, UC_PROT_ALL)
from unicorn.arm_const import *
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bl_emu as B  # noqa: E402
from bl_fw_logo import CELL_H, CELL_W, SPLASH_CELLS, SPLASH_XOFF  # noqa: E402
from bl_landscape import BANDS  # noqa: E402

LINEBUF, LINEBUF_LEN = 0x20001240, 7680
BSS_END, STASH, STASH_LEN = 0x20003064, 0x20010000, 0x21C   # scratch of the windows, LongName of landscape_text.c
F_CASET, F_RASET, F_RESET, F_MAIN, F_JUMP = 0x0800870C, 0x08008734, 0x0800E488, 0x08009CF4, 0x080041D0
F_UECC = 0x0800C084   # uECC_verify: optionally stubbed to 'valid' (an emulator cannot sign a fake app)
F_LOOP, F_OPEN, F_READ, F_LSEEK, F_CLOSE = 0x0800AB3E, 0x0800621C, 0x08006358, 0x0800657A, 0x0800C5C2
F_USBH, USB_CONNECTED, USB_CLASS_STATE = 0x0800CF6E, 0x200006A0 + 0x83C, 0x200006A0 + 0x5B8
GPIOA_IDR, PA13 = 0x40020010, 1 << 13
FLASH_CR, FLASH_SER, FLASH_STRT, APP, SECTOR = 0x40023C10, 1 << 1, 1 << 16, 0x08020000, 0x20000   # sectors 5..11
UWTICK = 0x20000BFC
HOOK_LO, HOOK_LEN = 0x0801E000, 0x500
F_GLYPH, F_ROUNDED, F_FILL = 0x08008E80, 0x08008902, 0x080087AC
F_FIND, F_DISK_STATUS, F_DISK_READ = 0x08006974, 0x080044D4, 0x080044EC
KNOB, FATFS_TABLE, DISK_READY = 0x200006A0 + 0x834, 0x200011B8, 0x200006A0 + 0x4D8
RENDER_FNS = [(0x080046D4, 100), (0x0800875C, 80), (0x080087AC, 296), (0x08008902, 618), (0x08008E80, 484),
              (HOOK_LO, HOOK_LEN)]
# excluded from the trace comparison: the window functions, the hook, and lcd_cmd's entry block (its calls are
# compared separately as the LCD command sequence: the DUT sends CASET from the raset hook instead of from caset)
WINDOW_FNS = [(F_CASET, 40), (F_RASET, 40), (HOOK_LO, HOOK_LEN), (0x08008690, 124),
              (0x08009064, 8), (0x0800BD6A, 8)]   # draw_string, draw_button: the hook splits their first block
# with a text screen also all the drawing: colours and line buffer, chip select, fills, glyphs, strings, buttons, strlen, SPI
DRAW_FNS = WINDOW_FNS + [(0x080046B6, 0xB0), (0x0800861C, 0x74), (0x080087AC, 0x128), (0x08008902, 0x26A), (0x08008E80, 0x25E),
                         (0x0800BD3C, 0xC0), (0x0800CB2C, 0x40), (0x0800D530, 0x10)]
APP_STOP = 0x080FFF00


class Panel(B.ST7789):
    def __init__(s, madctl):
        super().__init__(madctl)
        s.log, s.errors, s.stream, s.cmds, s.calls = [], [], bytearray(), [], []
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
        mu.mem_write(STASH, b'\xff' * STASH_LEN)                         # RAM is random after power-on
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
        s.untraced, s.knob = WINDOW_FNS, {}
        for a in (B.F_CLEAR, F_GLYPH, F_ROUNDED, F_FILL):
            mu.hook_add(UC_HOOK_CODE, s.on_draw, begin=a, end=a)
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

    def on_draw(s, mu, addr, size, _):
        """The drawing calls in layout coordinates: (function, x, y, w, h, character)."""
        r0, r1, r2 = (mu.reg_read(r) for r in (UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2))
        x, y, char = r0 & 0xFFFF, r0 >> 16, ''
        if addr == B.F_CLEAR:
            x, y, w, h = 0, 0, 240, 320
        elif addr == F_GLYPH:
            font = mu.mem_read(r2, 13)
            w, h, char = font[0], font[1], chr(r1 & 0xFF)
            if not font[11] <= ord(char) <= font[12]:
                return                                                   # drawn by lcd_fill_rect, which comes next
        else:
            w, h = r1 & 0xFFFF, r1 >> 16
        s.lcd.calls.append((addr, x, y, w, h, char))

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
            for offset, value in s.knob.get(s.delays, ()):               # 0: button on the screen, 4: pressed
                mu.mem_write(KNOB + offset, struct.pack('<I', value))
            if s.delays >= s.max_delays:
                s.stopped_at = addr
                mu.emu_stop()
            else:
                s.ret()

    def tick(s, n=1):
        t = struct.unpack('<I', s.mu.mem_read(UWTICK, 4))[0]
        s.mu.mem_write(UWTICK, struct.pack('<I', (t + n) & 0xFFFFFFFF))

    def on_block(s, mu, addr, size, _):
        if s.tracing and not any(a <= addr < a + n for a, n in s.untraced):
            s.trace.append(addr)

    def on_write(s, mu, access, addr, size, value, _):
        pc = mu.reg_read(UC_ARM_REG_PC)
        if 0x08000000 <= addr < 0x08100000 or addr < 0x00100000:
            s.errors.append(f'write to flash {addr:#x} by pc {pc:#x}')
        elif 0x20000000 <= addr < 0x20020000:
            in_stack = addr >= s.stack_lo
            if any(a <= pc < a + n for a, n in RENDER_FNS):
                if not (LINEBUF <= addr < LINEBUF + LINEBUF_LEN or in_stack or STASH <= addr < STASH + STASH_LEN):
                    s.errors.append(f'renderer write outside line buffer/stack: {addr:#x} ({size} B) by pc {pc:#x}')
            elif BSS_END <= addr < s.stack_lo and not (STASH <= addr < STASH + STASH_LEN) and not s.allow_heap(addr):
                s.errors.append(f'stray RAM write {addr:#x} by pc {pc:#x}')
        elif addr >= 0x40000000 and s.tracing and not any(a <= pc < a + n for a, n in s.untraced):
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
    return {APP: img}


class UpdateEmu(MainEmu):
    """main() with an app in flash, sent to S6 on its first pass; FatFs reads the bbf from memory, flash can be written."""

    def __init__(s, binpath, bbf, signed, appendix_broken):
        super().__init__(binpath, fake_app())
        s.bbf, s.pos, s.ecc_ok = bbf, 0, signed
        s.outcome = s.flashing = None
        s.started = False
        s.mu.mem_write(GPIOA_IDR, struct.pack('<I', PA13 if appendix_broken else 0))
        s.mu.mem_protect(0x08000000, 0x100000, UC_PROT_ALL)
        for a in (F_USBH, F_LOOP, F_OPEN, F_READ, F_LSEEK, F_CLOSE, B.F_WARN, B.F_ERR):
            s.mu.hook_add(UC_HOOK_CODE, s.on_call, begin=a, end=a)
        s.mu.hook_add(UC_HOOK_MEM_WRITE, s.on_flash, begin=0x08000000, end=0x080FFFFF)
        s.mu.hook_add(UC_HOOK_MEM_WRITE, s.on_flash_cr, begin=FLASH_CR, end=FLASH_CR + 3)

    def app(s, size):
        return bytes(s.mu.mem_read(APP, size))

    def on_call(s, mu, addr, size, _):
        if addr == F_LOOP:
            if not s.started:
                s.started = True
                mu.reg_write(UC_ARM_REG_R10, 6)     # state S6,
                mu.reg_write(UC_ARM_REG_R5, 2)      # came from S2
            return
        if addr in (B.F_WARN, B.F_ERR):
            s.outcome = f"{'warning' if addr == B.F_WARN else 'error'} {mu.reg_read(UC_ARM_REG_R1) & 0xFF}"
            return
        if addr == F_USBH:                          # the stick stays mounted
            mu.mem_write(USB_CONNECTED, b'\1')
            mu.mem_write(USB_CLASS_STATE, b'\2')
        elif addr == F_OPEN:
            s.pos = 0
        elif addr == F_LSEEK:
            s.pos = mu.reg_read(UC_ARM_REG_R1)
        elif addr == F_READ:
            data = s.bbf[s.pos:s.pos + mu.reg_read(UC_ARM_REG_R2)]
            s.pos += len(data)
            mu.mem_write(mu.reg_read(UC_ARM_REG_R1), data)
            mu.mem_write(mu.reg_read(UC_ARM_REG_R3), struct.pack('<I', len(data)))
        mu.reg_write(UC_ARM_REG_R0, 0)              # FR_OK
        s.ret()

    def on_flash(s, mu, access, addr, size, value, _):
        if addr < APP:
            s.errors.append(f'flash write below the app: {addr:#x}')

    def on_flash_cr(s, mu, access, addr, size, value, _):
        if value & FLASH_STRT and value & FLASH_SER:
            n = value >> 3 & 0xF
            if n < 5:
                s.errors.append(f'erase of sector {n}')
            else:
                mu.mem_write(APP + (n - 5) * SECTOR, b'\xff' * SECTOR)
            s.flashing = s.flashing or view(s)


UPDATES = {   # name: signed, damaged, appendix broken, outcome in the REF, outcome in the DUT
    'signed': (True, False, 1, 'flashed', 'flashed'),
    'unsigned': (False, False, 1, 'warning 6', 'flashed'),
    'damaged': (False, True, 1, 'warning 7', 'warning 7'),
    'unsigned_appendix_intact': (False, False, 0, 'error 6', 'error 6'),
}


def run_update(binpath, name):
    signed, damaged, appendix_broken, *_ = UPDATES[name]
    old, new = fake_app()[APP], fake_app(5000)[APP]
    bbf = bytearray(new[-64:] + new[:-64])          # the app in flash = bbf from offset 64, its signature behind it
    if damaged:
        bbf[1000] ^= 1
    e = boot(UpdateEmu(binpath, bytes(bbf), signed, appendix_broken), f'update_{name}')
    if e.outcome is None and e.stopped_at == F_JUMP and e.app(len(new)) == new:
        e.outcome = 'flashed'
    elif e.app(len(old)) != old:
        e.errors.append(f'the old app is damaged, outcome {e.outcome}, stop {e.stopped_at}')
    return e


def run_main(binpath, scenario):
    extra = {} if scenario == 'blank_app' else fake_app()
    flag = 0xAA if scenario == 'update_flag_no_usb' else 0x00
    e = MainEmu(binpath, extra, flag)
    e.ecc_ok = scenario in ('valid_app', 'update_flag_no_usb')
    if scenario in ('unsigned_app', 'blank_app'):                    # end with an error on the screen
        e.untraced = DRAW_FNS
    e.enable_trace()
    return boot(e, scenario)


def boot(e, scenario):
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


# ---- expected windows and texts -------------------------------------------------------------------
def expected_windows(calls):
    """The windows that belong to the drawing calls. One bit of state: a logo cell starts the splash mode, a clear ends it."""
    splash, cells = False, {src: dst for *_, src, dst in SPLASH_CELLS}
    for addr, x, y, w, h, _ in calls:
        if addr == B.F_CLEAR:
            splash = False
            yield (0, 319, 0, 239)
            continue
        if addr == F_FILL:
            w, h = min(x + w, 320) - x, min(y + h, 320) - y
        if w <= 0 or h <= 0 or addr == F_ROUNDED and (x >= 240 or y >= 320):
            continue
        for top in range(y, y + h, 16 if addr == F_ROUNDED else h):      # rounded rectangles go out by 16 rows
            rows = min(16, y + h - top) if addr == F_ROUNDED else h
            if (w, rows) == (CELL_W, CELL_H):
                splash, (nx, ny) = True, cells[x, top]
            elif splash:
                nx, ny = x + SPLASH_XOFF, top
            else:
                shift, xoff = next((s, o) for y_min, s, o in reversed(BANDS) if top >= y_min)
                nx, ny = x + xoff, top - shift
            yield (nx, nx + w - 1, ny, ny + rows - 1)


def last_screen(calls):
    return calls[max(i for i, c in enumerate(calls) if c[0] == B.F_CLEAR) + 1:]


def text_lines(calls):
    """{y: text} of the last screen, letters drawn over an older one count."""
    cells = {(y, x): char for addr, x, y, w, h, char in last_screen(calls) if addr == F_GLYPH}
    lines = {}
    for (y, x), char in sorted(cells.items()):
        lines[y] = lines.get(y, '') + char
    return lines


def words(calls):
    """Words by the parts of the screen: header, message, website, buttons."""
    parts = ['', '', '', '']
    for y, line in text_lines(calls).items():
        i = (y >= 70) + (y >= 215) + (y >= 270)
        parts[i] += line[:-1] if line.endswith('-') and i == 1 else line + ' '
    return [part.split() for part in parts]


def error_text(binpath, code):
    """The whole message. The REF loses the end of #06, #07 and #14: a line of 20 letters fills its box and ends the text."""
    b = open(binpath, 'rb').read()
    at = 0x1313A + 0x97 * code
    return b[at:b.index(0, at)].decode().replace('-\n', '').split()


def gap_errors(calls):
    """New firmware: what / gap / version / gap / name. The same two gaps, 9 px, or none with a name of three lines."""
    ys = [y for y in text_lines(calls) if y < 148]
    steps = [b - a - 18 for a, b in zip(ys, ys[1:])]
    gap = 9 if len(ys) <= 4 else 0
    want = [gap, gap] + [0] * (len(ys) - 3)
    errs = [] if steps == want else [f'gaps {steps} instead of {want}']
    if ys[0] != 52 or ys[-1] + 18 > 142:
        errs.append(f'text rows {ys[0]}..{ys[-1] + 18}, not inside 52..142')
    return errs


def text_errors(calls, columns=27):
    errs, seen = [], set()
    for addr, x, y, w, h, char in last_screen(calls):
        if addr == F_GLYPH and x + w > 310 or x < 10 and char:
            errs.append(f'{char!r} at x {x} is outside the margins')
        if addr == F_GLYPH and y < 148:
            seen |= {(x, y, w, h)}
    if any(abs(a[1] - b[1]) < a[3] and abs(a[0] - b[0]) < a[2] for a in seen for b in seen if a < b):
        errs.append('letters over each other')
    if any(len(line) > columns for line in text_lines(calls).values()):
        errs.append('a line is too long')
    return errs


def buttons(calls):
    return sorted({(x, w) for addr, x, y, w, h, _ in last_screen(calls) if addr == F_ROUNDED and y == 275})


def rule(calls):
    return [(x, w) for addr, x, y, w, h, _ in last_screen(calls) if addr == F_FILL and h == 1]


PAIR, SINGLE = [(10, 140), (170, 140)], [(40, 240)]
STICK_NAME = 'BUZA_MK27_9.2.0_buzaR4b5-200_TEST'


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
    # the screens with buttons, answered by the knob: the same answer after the same number of delays
    press = {3: [(4, 1)], 5: [(4, 0)]}
    turn = {2: [(0, 1)], **{n + 3: v for n, v in press.items()}}
    back = {2: [(0, 0)], **{n + 3: v for n, v in press.items()}}
    info = 0x2001D000
    for nm, fn, args in (('new_firmware', F_NEW_FIRMWARE.get(binpath, B.F_NEWFW), (info, 1, 0x2001D100)),
                         ('warning', B.F_WARN, (B.S['prefix'], 7)), ('erase', B.F_ERASE, ())):
        for knob_name, knob in (('press', press), ('turn', turn), ('back', back), ('wait', {})):
            e = fresh()
            e.mu.mem_write(info, bytes(64)); e.mu.mem_write(info, struct.pack('<BBB', 9, 2, 0))
            e.scratch_str(0x2001D100, 'BUZA_M~1.BBF')
            if fn != B.F_NEWFW:
                e.scratch_str(LONG_NAME_NEWEST, STICK_NAME + '.bbf')
            e.knob = knob
            e.call(fn, *args, max_delays=400)
            e.answer = (e.stopped_at == B.RET_MAGIC and e.mu.reg_read(UC_ARM_REG_R0), e.delays)
            shot(f'13_{nm}_{knob_name}', e)
    return shots


# ---- a stick in memory ------------------------------------------------------------------------------
def lfn_entries(name, short, part_sum=None):
    total = 0
    for c in short:
        total = ((total << 7 | total >> 1) + c) & 0xFF
    chars = [ord(c) for c in name] + [0] * bool(len(name) % 13)
    chars += [0xFFFF] * (-len(chars) % 13)
    parts = [struct.pack('<13H', *chars[i:i + 13]) for i in range(0, len(chars), 13)]
    return [bytes([n | (0x40 if n == len(parts) else 0)]) + p[:10] + bytes([0x0F, 0, total if part_sum is None else part_sum])
            + p[10:22] + b'\0\0' + p[22:] for n, p in reversed(list(enumerate(parts, 1)))]


class Stick:
    """FAT16: boot sector 0, FAT at 1, root directory (512 entries) at 65, data from 97, 8 sectors a cluster."""

    def __init__(s, files):
        s.sectors, s.data, entries, cluster = {}, [], [b'BUZA       \x08' + bytes(20)], 2
        fat = [0xFFF8, 0xFFFF]
        for short, name, body, extra in files:
            n = -(-len(body) // 4096)
            entry = short + b'\x20' + bytes(14) + struct.pack('<HI', cluster, len(body))
            for kind in extra:
                if kind == 'deleted':                                    # an erased file with a long name in front
                    entries += [b'\xe5' + e[1:] for e in lfn_entries('BUZA_OLD_ERASED_FILE.bbf', b'BUZA_O~1BBF')]
                    entries.append(b'\xe5UZA_O~1BBF\x20' + bytes(20))
                if kind == 'orphan':                                     # a long name that belongs to nobody
                    entries += lfn_entries('BUZA_WRONG_NAME.bbf', b'BUZA_W~1BBF')
                if kind == 'other':
                    entries += lfn_entries('PSCUBE_PETG_0.2mm.bgcode', b'PSCUBE~1BGC') + [b'PSCUBE~1BGC\x20' + bytes(20)]
            entries += (lfn_entries(name, short) if name else []) + [entry]
            s.data.append((97 + (cluster - 2) * 8, body))
            fat += [*range(cluster + 1, cluster + n), 0xFFFF]
            cluster += n
        s.put(0, struct.pack('<3s8sHBHBHHBHHHII', b'\xeb\x3c\x90', b'MSDOS5.0', 512, 8, 1, 1, 512, 0, 0xF8, 64, 63, 255, 0, 0x20000)
              + bytes([0x80, 0, 0x29]) + bytes(4) + b'BUZA       FAT16   ' + bytes(448) + b'\x55\xaa')
        s.put(1, struct.pack(f'<{len(fat)}H', *fat))
        s.put(65, b''.join(entries))

    def put(s, sector, blob):
        for i in range(0, len(blob), 512):
            s.sectors[sector + i // 512] = blob[i:i + 512].ljust(512, b'\0')

    def read(s, sector):
        for first, body in s.data:
            at = (sector - first) * 512
            if 0 <= at < len(body):
                return body[at:at + 512].ljust(512, b'\0')
        return s.sectors.get(sector, bytes(512))


def small_bbf(version):
    """An app of 1 KB: signature, SHA-256, length, version at 0x64, the rest of the 480-byte header, code."""
    body = bytearray(64 + 32 + 480 + 1024)
    struct.pack_into('<I3B', body, 0x60, 1024, *version)
    body[0x6F:0x73] = b'\2\2\0\1'                                     # printer type 2, header version 2, board 1.0
    return bytes(body)


OLD, NEW = small_bbf((9, 1, 0)), small_bbf((9, 2, 0))
STICKS = {   # name: files (8.3 name, long name, content, what lies in front of it), lines expected under the version
    'one': ([(b'BUZA_M~1BBF', STICK_NAME + '.bbf', NEW, [])], ['BUZA_MK27_9.2.0', 'buzaR4b5-200_TEST']),
    'newest_first': ([(b'BUZA_M~1BBF', STICK_NAME + '.bbf', NEW, []), (b'BUZA_M~2BBF', 'BUZA_MK27_9.1.0_older.bbf', OLD, [])],
                     ['BUZA_MK27_9.2.0', 'buzaR4b5-200_TEST']),
    'newest_last': ([(b'BUZA_M~2BBF', 'BUZA_MK27_9.1.0_older.bbf', OLD, ['other']),
                     (b'BUZA_M~1BBF', STICK_NAME + '.bbf', NEW, ['deleted', 'other', 'deleted'])],
                    ['BUZA_MK27_9.2.0', 'buzaR4b5-200_TEST']),
    'short_only': ([(b'FIRMWAREBBF', None, NEW, ['other'])], ['FIRMWARE']),
    'orphan': ([(b'BUZA_M~1BBF', None, NEW, ['orphan'])], ['BUZA_M~1']),
    'orphan_then_long': ([(b'BUZA_M~1BBF', 'Bůža MK2.7 nejnovější verze.bbf', NEW, ['orphan', 'deleted'])],
                         ['B??a MK2.7 nejnov?j?? verze']),
    'exactly_13_and_27': ([(b'ABCDEF~1BBF', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0.bbf', NEW, [])], ['ABCDEFGHIJKLMNOPQRSTUVWXYZ0']),
    'no_place_to_break': ([(b'ABCDEF~1BBF', 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.bbf', NEW, [])],
                          ['ABCDEFGHIJKLMNOPQRSTUVWXYZ0', '123456789']),
    'alpha': ([(b'BUZA_M~1BBF', 'BUZA_MK27_9.2.0_buzaR4b2-200_BL2.6.50-BUZA_ALPHA.bbf', NEW, [])],
              ['BUZA_MK27_9.2.0', 'buzaR4b2-200_BL2.6.50-BUZA', 'ALPHA']),
    'short_long_name': ([(b'BUZA    BBF', 'buza.bbf', NEW, [])], ['buza']),
    'two_lines_b6': ([(b'BUZA_M~1BBF', 'BUZA_MK27_9.2.0_buzaR4b6-200_TEST.bbf', NEW, [])], ['BUZA_MK27_9.2.0', 'buzaR4b6-200_TEST']),
    'spaces': ([(b'BUZAMK~1BBF', 'BUZA MK27 9.2.0 buzaR4b6-200 TEST.bbf', NEW, [])], ['BUZA MK27 9.2.0', 'buzaR4b6-200 TEST']),
    'no_underscore': ([(b'BUZA-M~1BBF', 'BUZA-MK27-9.2.0-buzaR4b6-200-TEST.bbf', NEW, [])], ['BUZA-MK27-9.2.0-buzaR4b6-20', '0-TEST']),
    'long_255': ([(b'XXXXXX~1BBF', 'X' * 251 + '.bbf', NEW, [])], ['X' * 27] * 3),
    'no_bbf': ([(b'PSCUBE~1BGC', 'PSCUBE_PETG_0.2mm.bgcode', b'x' * 600, [])], None),
}


def run_stick(binpath, name, find):
    """bbf_find_newest(file, version, header) with the calls of main, then the new-firmware screen."""
    stick = Stick(STICKS[name][0])
    e = Emu(binpath)

    def disk(mu, addr, size, _):
        if addr == F_DISK_READ:
            to, sector, count = (mu.reg_read(r) for r in (UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3))
            mu.mem_write(to, b''.join(stick.read(sector + i) for i in range(count)))
        mu.reg_write(UC_ARM_REG_R0, 0)
        e.ret()
    for a in (F_DISK_READ, F_DISK_STATUS):
        e.mu.hook_add(UC_HOOK_CODE, disk, begin=a, end=a)
    fs, file, version, header = 0x2001D800, 0x2001D000, 0x2001D040, 0x2001D080
    e.mu.mem_write(FATFS_TABLE, struct.pack('<I', fs))
    e.mu.mem_write(DISK_READY, b'\1')
    e.mu.mem_write(header, bytes([0, 0, 0, 0, 2, 1, 0]))                 # what main knows about the board
    e.lcd.cmd(0x36, bytes([e.madctl_from_bin]))
    e.call(find, file, version, header)
    result = e.mu.reg_read(UC_ARM_REG_R0) & 0xFF, bytes(e.mu.mem_read(file, 24)), bytes(e.mu.mem_read(version, 10))
    if result[0] == 0:
        e.call(F_NEW_FIRMWARE.get(binpath, B.F_NEWFW), version, 1, file + 9, max_delays=5)
    e.lcd.close_ramwr()
    return e, result


F_NEW_FIRMWARE, F_FIND_HOOK, LONG_NAME_NEWEST = {}, {}, STASH + 0x10 + 261     # {binary: address of the hook}


def bl_target(binpath, addr):
    b = open(binpath, 'rb').read()
    h1, h2 = struct.unpack_from('<HH', b, addr - 0x08000000)
    s, j1, j2 = h1 >> 10 & 1, h2 >> 13 & 1, h2 >> 11 & 1
    off = s << 24 | (1 - (j1 ^ s)) << 23 | (1 - (j2 ^ s)) << 22 | (h1 & 0x3FF) << 12 | (h2 & 0x7FF) << 1
    return addr + 4 + off - (s << 25)


def cell_drawn(e):
    return any((w, h) == (CELL_W, CELL_H) for _, _, _, w, h, _ in last_screen(e.lcd.calls))


def view(e):
    return B.as_mounted(e.lcd.image())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ref'); ap.add_argument('dut'); ap.add_argument('out')
    ap.add_argument('--only', choices=('screens', 'main', 'update', 'files'))
    a = ap.parse_args()
    part = lambda name: a.only in (None, name)
    F_NEW_FIRMWARE[a.dut], F_FIND_HOOK[a.dut] = bl_target(a.dut, 0x0800AF4E), bl_target(a.dut, 0x0800AED6)
    os.makedirs(a.out, exist_ok=True)
    rep, fails = [], 0
    R, D = (screens(a.ref), screens(a.dut)) if part('screens') else ([], [])
    assert [n for n, _ in R] == [n for n, _ in D]
    tiles = []
    for (name, r), (_, d) in zip(R, D):
        errs = list(d.errors) + list(d.lcd.errors)
        ref_errs = list(r.errors) + list(r.lcd.errors)
        if not text_lines(d.lcd.calls) or cell_drawn(d):                 # the splash and what is drawn on it
            if r.lcd.calls != d.lcd.calls or r.lcd.cmds != d.lcd.cmds or r.lcd.stream != d.lcd.stream:
                errs.append('not drawn like the REF')
        else:
            errs += text_errors(d.lcd.calls)
            if getattr(r, 'answer', None) != getattr(d, 'answer', None):
                errs.append(f'answer {d.answer}, REF {r.answer}')
            want, got = words(r.lcd.calls), words(d.lcd.calls)
            new_firmware = 'new_firmware' in name
            if name.startswith('07_error_'):
                want[1] = error_text(a.ref, int(name[-2:]))
            if new_firmware:
                lines = list(text_lines(d.lcd.calls).values())
                if lines[0] not in ('New firmware available.', 'Firmware available.') or not lines[1].startswith('Version: '):
                    errs.append(f'new-firmware text {lines[:3]}')
                errs += gap_errors(d.lcd.calls)
                want[0], want[1], got[0], got[1] = [], [], [], []
            if want != got:
                errs.append(f'other words: {got} instead of {want}')
            if buttons(d.lcd.calls) not in (PAIR, SINGLE) or len(buttons(d.lcd.calls)) != len(buttons(r.lcd.calls)):
                errs.append(f'buttons {buttons(d.lcd.calls)}')
            if not new_firmware and rule(d.lcd.calls) != [(10, 300)]:
                errs.append(f'header line {rule(d.lcd.calls)}')
        if list(expected_windows(d.lcd.calls)) != d.lcd.log:
            errs.append('windows not mapped as expected')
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
    if part('main'):
        for sc in ('valid_app', 'unsigned_app', 'blank_app', 'update_flag_no_usb'):
            r, d = run_main(a.ref, sc), run_main(a.dut, sc)
            errs = list(d.errors) + list(d.lcd.errors)
            text = not cell_drawn(d)
            same_trace = r.trace == d.trace
            same_mmio = r.mmio == d.mmio
            if not same_trace:
                k = next((i for i, (x, y) in enumerate(zip(r.trace, d.trace)) if x != y), min(len(r.trace), len(d.trace)))
                errs.append(f'block trace differs at #{k}: {r.trace[k-2:k+3] if k < len(r.trace) else "end"} vs '
                            f'{d.trace[k-2:k+3] if k < len(d.trace) else "end"}')
            if not same_mmio:
                errs.append(f'MMIO writes differ ({len(r.mmio)} vs {len(d.mmio)})')
            if not text and (bytes(r.lcd.stream) != bytes(d.lcd.stream) or r.lcd.cmds != d.lcd.cmds):
                errs.append('not drawn like the REF')
            if text and (words(r.lcd.calls) != words(d.lcd.calls) or text_errors(d.lcd.calls)):
                errs.append(f'text {words(d.lcd.calls)} {text_errors(d.lcd.calls)}')
            if list(expected_windows(d.lcd.calls)) != d.lcd.log:
                errs.append('windows not mapped as expected')
            if d.lcd.log[0] != (0, 319, 0, 239):
                errs.append('the first window is not the full clear: the hook would start with a random splash mode')
            img = view(d); tiles.append((f'main_{sc} (real main() from reset)', img)); img.save(f'{a.out}/main_{sc}.png'); view(r).save(f'{a.out}/main_{sc}_ref_as_mounted.png')
            stop = {F_JUMP: 'jump_to_app reached', APP_STOP: 'app reset reached', B.RET_MAGIC: 'main returned',
                    B.F_DELAY: 'waiting (delay budget used up, screen idle)'}.get(d.stopped_at, f'stopped at {d.stopped_at}')
            st = 'OK' if not errs else 'FAIL'
            fails += bool(errs)
            rep.append(f'{st:4} main/{sc}: {stop}; {len(d.trace)} blocks, {len(d.mmio)} MMIO writes, trace identical {same_trace}, '
                       f'MMIO identical {same_mmio}, windows {len(d.lcd.log)}, min SP {d.min_sp:#x}, REF stop {r.stopped_at}')
            rep += [f'       ! {x}' for x in errs[:6]]
    if part('update'):
        signed_screen = None
        for name, (*_, want_ref, want_dut) in UPDATES.items():
            r, d = run_update(a.ref, name), run_update(a.dut, name)
            errs = list(d.errors) + list(d.lcd.errors)
            if (r.outcome, d.outcome) != (want_ref, want_dut):
                errs.append(f'expected {want_ref} / {want_dut}')
            if list(expected_windows(d.lcd.calls)) != d.lcd.log:
                errs.append('windows not mapped as expected')
            img = d.flashing or view(d)
            signed_screen = signed_screen or img
            if d.flashing and img.tobytes() != signed_screen.tobytes():
                errs.append('the flashing screen differs from the one of a signed bbf')
            tiles.append((f'update_{name}', img)); img.save(f'{a.out}/update_{name}.png')
            fails += bool(errs)
            rep.append(f'{"FAIL" if errs else "OK":4} update/{name}: REF {r.outcome}, DUT {d.outcome}, min SP {d.min_sp:#x}')
            rep += [f'       ! {x}' for x in errs[:6]]
    if part('files'):
        for name, (_, want) in STICKS.items():
            (r, r_result), (d, d_result) = run_stick(a.ref, name, F_FIND), run_stick(a.dut, name, F_FIND_HOOK[a.dut])
            errs = list(d.errors) + list(d.lcd.errors)
            if r_result != d_result or (r_result[0] == 0) != (want is not None):
                errs.append(f'found {d_result}, REF {r_result}')
            lines = []
            if want is not None and d_result[0] == 0:
                errs += text_errors(d.lcd.calls) + gap_errors(d.lcd.calls)
                lines = [v for y, v in text_lines(d.lcd.calls).items() if y < 148][2:]
                if lines != want:
                    errs.append(f'expected {want}')
                if list(expected_windows(d.lcd.calls)) != d.lcd.log:
                    errs.append('windows not mapped as expected')
                img = view(d); tiles.append((f'stick_{name}', img)); img.save(f'{a.out}/stick_{name}.png')
            fails += bool(errs)
            rep.append(f'{"FAIL" if errs else "OK":4} files/{name}: result {d_result[0]}, {" | ".join(lines)}, min SP {d.min_sp:#x}')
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
               f'DUT {hashlib.sha256(open(a.dut,"rb").read()).hexdigest()[:16]}; bands {BANDS}')
    open(f'{a.out}/REPORT.txt', 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))


if __name__ == '__main__':
    main()

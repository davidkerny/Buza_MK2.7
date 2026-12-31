# Prusa MINI bootloader 2.6.0: disassembly notes

Binary: `work/bins/bootloader-mini-2.6.0/bootloader.bin`, the file in `fw_9.2.0_rot90/.dependencies/bootloader-mini-2.6.0/`.
It is 131 069 B, sha256 `e0ce69d2…0a0a`, and a raw image of flash from `0x08000000`. It is closed source and has no symbols.
Every name in this file is inferred from the code.

**Confidence.** **H** = read in the code, or the behaviour was reproduced in the emulator (`scripts/bl_emu.py` renders the real
screens from the real code). **M** = strong pattern match: library constants, call shape, peripheral registers. **L** = a guess
from the neighbourhood.

Method: capstone and `arm-none-eabi-objdump -M force-thumb`. `scripts/bl_funcmap.py` finds functions from the vectors, `bl` targets
and prologues. Hand names come from `scripts/names_mini-2.6.0.csv`, and `scripts/bl_docgen.py` writes `functions.csv` (311 functions:
94 H, 63 M, 154 L) and `listing/mini-2.6.0.strings_xref.md`. Unicorn emulation is in `scripts/bl_emu.py`.

Libraries recognised by their constants:
- STM32 HAL (GPIO, SPI, I2C, RCC, FLASH, HCD)
- ST USB Host Library with the MSC class
- ChaN FatFs (code page 437, no LFN)
- mbedTLS-style SHA-256 (108-B context)
- micro-ecc on secp256k1
- newlib-nano and libgcc. The build path in the asserts is `GCC-10-pipeline … 20211018`, so arm-gcc 10.3-2021.10.

---

## 1. Memory map

### Flash
| Address | Size | Content | Conf |
|---|---|---|---|
| `0x08000000` | 0x310 | **preboot** (sector 0): vectors (SP 0x20020000, reset 0x080001D1). The rest of sector 0 is zero | H |
| `0x08004000` | 0x188 | bootloader vector table (98 entries) | H |
| `0x08004188`–`0x08012ED0` | ~60 KB | bootloader code: app code, then HAL/USB/FatFs/crypto, then newlib | H |
| `0x08012EE0` | 0x80 | FatFs `ExCvt` cp437 upper-case table. Also the base for `font_get` (+0x23C) | H |
| `0x08012F68` | 0xA4 | micro-ecc `uECC_Curve` secp256k1: words=8, bytes=32, nbits=256; p, n, G, b=7; 4 function pointers | H |
| `0x0801301C` | 0x100 | SHA-256 K table | H |
| `0x0801311C` | 5×6 | font table `{font_t* ptr, u16 13}` for ids 0..4. Id 0 is empty | H |
| `0x08013139` | 16×151 | error table `{u8 code, char text[150]}`. The screen shows `#126` + the 2-digit *index* | H (emulated) |
| `0x08013AC0` | 5×4 | FatFs diskio driver: USBH_initialize `0x080042BD`, USBH_status `0x080042C1`, USBH_read `0x08008355`, USBH_write `0x080083F9`, USBH_ioctl `0x08004B79` | M |
| `0x08013AEC` | 8 400 | **logo font** id 4: 5 glyphs of 119×28, 4 bpp, 60 B/row | H |
| `0x08015BBC` | 7 680 | font id 3, 9×16, chars 0x20–0x7F | H |
| `0x080179BC` | 12 096 | font id 2, 12×21 | H |
| `0x0801A8FC` | 10 368 | font id 1, 11×18 (most UI text) | H |
| `0x0801D17C` | 4×16 | `font_t {u8 w, u8 h, u8 bpr, u32 flags, u32 data, u8 first, u8 last}` packed | H |
| `0x0801D1CC` | | FatFs invalid-SFN-character table, `"/"`, `"*.bbf"`, then UI strings (§9) | H |
| `0x0801D3D8`–`0x0801D8E0` | | newlib strings and tables (printf, dtoa) | H |
| `0x0801D8EC` | | init/fini arrays | M |
| `0x0801D960` | 0x614 | `.data` initialiser, copied to `0x20000068`. The **ECDSA public key** is at `0x0801D994` (64 B, see §6) | H |
| `0x0801FFF4` | 4 | CRC32 (zlib, LE) of `[0x08004000, 0x0801FFF4)` | H |
| `0x0801FFFA` | 3 | version `02 06 00` | H |
| `0x08020000` | 0x200 | app header written by the bootloader: SHA-256 (32 B), then the BBF header (§6) | H |
| `0x08020200` | | app vectors (`stm32f407vg_boot.ld`) | H |

### RAM (SRAM, stack top `0x20020000`)
| Address | Use | Conf |
|---|---|---|
| `0x20000000`–`0x20000063` | `DataExchange`, shared with preboot and app (`src/common/data_exchange.cpp`): `+0` fw_update_flag (0xAA on, 0x55 older, 0xBB specified, 0xCA–0xCD tester), `+1` appendix_status, `+2` fw_signature, `+3` bootloader_valid (preboot writes 0), `+4` bbf_sfn[13] | H |
| `0x20000068` | `.data` start. `SystemCoreClock` is the first word | M |
| `0x2000009C` | 64-B ECDSA public key (copy from flash) | H |
| `0x200000DC` | newlib `_impure_ptr` | M |
| `0x200006A0` | section anchor: the code reaches most `.bss` globals as `[0x200006A0 + off]` | H |
| `0x20000BA4` (`+0x504`) | LCD pin shadow: bit0 CS, bit1 RS, bit2 RST | H |
| `0x20000BA8` (`+0x508`) | I2C1 handle (config EEPROM) | M |
| `0x20000BFC` (`+0x55C`) | HAL `uwTick` | H |
| `0x20000C00` | SPI3 handle (xflash) | H |
| `0x20000C58` (`+0x5B8`) | USB application state: 1 connected, 2 class active (mounted), 3 disconnected | H |
| `0x200011B8` | FatFs `FatFs[]` | M |
| `0x200011C0` | SPI2 handle (LCD) | H |
| `0x20001218` / `0x2000121A` | countdown seconds / percent shown | M |
| `0x20001220` | HAL `pFlash` (error code at +0x1C) | M |
| `0x20001240`–`0x2000303F` | **7 680-B LCD line buffer**: 240 px × 16 rows × 2 B | H |
| `0x2000067C`–`0x20003064` | `.bss` (10 728 B). The heap (`_sbrk`) follows it | H |
| `0x20003064`–`0x20020000` | heap and stack (~116 KB, mostly unused) | H |

`.data` is 1 556 B and `.bss` 10 728 B. The bootloader uses less than 13 KB of static RAM.

---

## 2. Boot flow

1. **preboot** `0x080001D0` (H):
   - sets FPU, RCC and VTOR (`preboot_SystemInit` `0x080002AC`)
   - in `0x08000224`, writes `bootloader_valid = 0`
   - feeds `0x08004000..0x0801FFF3` word by word into the hardware CRC unit, with `rbit` on input and output, so the result is the zlib CRC32
   - compares `~crc` with `0x0801FFF4`. Equal: load SP/PC from `0x08004000`. Different: from **`0x00020200`**, the app's vectors through the flash alias
   - **A bad bootloader CRC boots the app directly.** The app then sees `bootloader_valid == 0` and reinstalls the bootloader from its bbf.
2. **Reset_Handler** `0x0800E488` (H): copies `.data`, clears `.bss`, then `SystemInit` (VTOR=0x08004000), `__libc_init_array`, `main`.
3. **main** `0x08009CF4` (H, 7.5 KB, everything inlined):
   - flash latency, PLL and clocks, HAL tick on TIM6 (`0x08004E16`)
   - GPIO, SPI2/SPI3 (`0x080047D0`), I2C1, RNG
   - LCD init (§3) and `draw_splash(0)`
   - USB host start, then `USBH_Process` polled for up to 5 000 ms until the MSC class is active
   - the 12-state update machine (§8)
   - normal exit: `verify_app_in_flash` (`0x08008C80`, with a progress bar), FatFs/USB stop, `HAL_RCC_DeInit`, peripheral reset, `jump_to_app` (`0x080041D0`: VTOR=0x00020200, MSP, BLX).

---

## 3. LCD (ST7789V, 240×320, SPI2)

| Item | Value | Conf |
|---|---|---|
| Pins | CS **PC9** (`0x08008630` set / `0x08008650` clear), RS/DC **PD11** (`0x08008670` data; `lcd_cmd` clears it for the command byte), RST **PC8** (`0x08004786`) | H |
| Transport | `HAL_SPI_Transmit(&hspi2, …)` `0x0800CA00`, one byte for the command, then data. Pixels go through the line buffer (`lcd_send_linebuf` `0x0800CB2C`) | H |
| Init (in main `0x0800A41E…0x0800A49C`) | RST high, CS high, RS high, RST low, 15 ms, RST high, 120 ms, **SLPOUT 0x11**, 120 ms, **MADCTL 0x36 = 0xC0** (MY\|MX, portrait turned 180°), **COLMOD 0x3A = 0x05** (RGB565), **DISPON 0x29**, 10 ms, `lcd_clear(black)` | H |
| Window | `lcd_caset` `0x0800870C` = 0x2A x0,x1. `lcd_raset` `0x08008734` = 0x2B y0,y1. RAMWR 0x2C | H |
| Full screen | `lcd_clear` `0x0800875C`: window 0..239 × 0..319, 20 chunks × 7 680 B = 240×320×2 | H |
| Colours | 24-bit `0x00RRGGBB` in the code. `rgb888_to_rgb565_be` `0x080046B6` converts them for the wire | H |
| No INVON, gamma or porch commands | the panel runs on its reset defaults, as in the app | H |

The app's rot90 build uses MADCTL 0xA0 (references/rot90-landscape). The bootloader always uses 0xC0, so on a landscape-mounted
Bůža its screens appear turned 90° (`images/screens/*_as_mounted_320x240.png`).

---

## 4. Graphics and screens

| Function | Address | What it does | Conf |
|---|---|---|---|
| `font_get(id)` | `0x0800861C` | `*(font_t**)(0x0801311C + 6*id)` | H |
| `draw_glyph(font, ch, x\|y<<16, fg, bg)` | `0x08008E80` | 4-bpp glyph, high nibble = left pixel. Each pixel is blended between bg and fg by the nibble, and the **whole cell is written** (opaque) | H |
| `draw_string` | `0x08009064` | strlen, then draw_glyph at x += font.w | H |
| `text_extent` | `0x0800BFF8` | width and line count of a string | M |
| `lcd_fill_rect(rect, colour)` | `0x080087AC` | clipped rect through the line buffer | H |
| `draw_rounded_rect_aa` | `0x08008902` | rect with radius and anti-aliased corners | H |
| `progress_bar(state*, target, animate)` | `0x08008B6C` | rounded bar x16 y148 w206 h12 r6, grey track `0x808080`, orange fill `0xF8651B`, animated in 10 steps | H |
| `draw_splash(show_version)` | `0x080090DE` | logo font 4: glyph 2 `MINI` at (105,110) orange, glyph 0 `ORIGINAL` at (16,91) grey, glyph 1 `PRUSA` at (16,110) white, drawn last and covering MINI x105–134. With an argument, also `Bootloader %d.%d.%d` from `0x0801FFFA` in font 3 | H |
| `screen_status_text` | `0x080095A8` | one status line under the logo | H |
| `draw_status_with_value`, `draw_countdown` (`%3ds`), `draw_percent` (`%3d%%`) | `0x08009620`, `0x0800971C`, `0x08009AE4` | status line with a right-aligned value | H |
| `draw_header_rule` | `0x0800BD3C` | white line x10 y69 w220 under the headers | M |
| `draw_button` | `0x0800BD6A` | rounded rect with a centred label | M |
| `draw_website_line` | `0x080091D0` | `Website:\nprusa.io/126NN` | H |
| `screen_warning_ignore_cancel` | `0x08009230` | orange `Warning!`, `126 #NN`, signature or hash text, **IGNORE / CANCEL**, knob loop | H |
| `screen_error` | `0x08009468` | red `Error! #126NN`, table text, **RESET** (and CONTINUE) | H |
| `screen_new_firmware` | `0x0800974C` | `New firmware`/`Firmware` `available. Version: … File name: …` (name cut to `%.6s...`), **FLASH / SKIP**, countdown, `Waiting ...`. Returns 1 FLASH or 2 SKIP | H |
| `screen_dont_panic_erase` | `0x08009B1C` | `DON'T PANIC`, "This operation can not be undone…", **ERASE** | H |
| `clear_status_area` | `0x080088D4` | clears from y180 down, font-1 height | M |

Input: TIM6_DAC_IRQHandler `0x08004F06` samples the knob and button pins with `gpio_read_pin` (`0x08004766`). The pin decode
was not traced (L).

All screens, rendered from the real code: `images/screens/stock_*` (01 splash, 02 verifying, 03 flashing %, 04 erasing,
05/06 warnings, 07_00..15 errors, 08 DON'T PANIC, 09 new firmware). Each is in two views: portrait as the panel is, and as mounted on Bůža.

---

## 5. USB host, MSC and FatFs

| Part | Addresses | Conf |
|---|---|---|
| OTG_HS core with the embedded FS PHY, IRQ `OTG_HS_IRQHandler` `0x0800509C` (HAL_HCD_IRQHandler) | | H |
| `HAL_HCD_Start` `0x0800BF4A`, VBUS on `0x0800BF20` (HPRT bit 12) | | M |
| `USBH_Process` `0x0800CF6E`: enumeration (`USBH_Get_DevDesc` `0x0800BA58`, `USBH_Get_CfgDesc` `0x0800BAD8`, `USBH_Get_StringDesc` `0x0800BBF0`, `USBH_CtlReq` `0x0800799A`) | | H/M |
| `USBH_UserProcess` `0x08004A3C`: CONNECT → state 1, CLASS_ACTIVE → `f_mount` + state 2, DISCONNECT → unmount + state 3 | | H |
| MSC: `USBH_MSC_BOT_Init` `0x080084D8` (CBW `USBC`, tag 0x20304050), `USBH_MSC_BOT_Process` `0x08007C1A` (CSW `USBS`, BOT reset 0x21/0xFF), `GetMaxLUN` `0x08007BA4`, SCSI READ(10) `0x080081BC`, WRITE(10) `0x0800824C`, REQUEST SENSE `0x08007E40` | | H/M |
| FatFs: `f_mount` `0x0800BFBC`, `find_volume` `0x08005F98` (FSINFO `RRaA`, FAT12/16/32 limits), `check_fs` `0x08005AB4` (0xAA55, `FAT`), `follow_path` `0x08005DF0`, `f_open` `0x0800621C`, `f_read` `0x08006358`, `f_lseek` `0x0800657A`, close/sync `0x0800C5C2`, wildcard `pattern_matching` `0x08004600` | | M |
| BBF search: `bbf_find_first` `0x08006974` looks for `*.bbf` in `0:/`. With fw_update_flag 0xBB, the 8.3 name in `DataExchange.bbf_sfn` is used instead (`strncpy` of 13 B in main) | | H |

---

## 6. BBF parsing and verification

BBF layout, from `utils/pack_fw.py`:
- `[0:64]` ECDSA signature (r‖s)
- `[64:96]` SHA-256 of the payload
- `[96:]` payload = header, then the firmware binary, then TLVs. The header is u32 fw length, version (major, minor, patch, prerelease[5], build u16), board, printer type, bbf_version, subversion, printer_version, and zero padding to 480 B.

| Step | Where | Conf |
|---|---|---|
| Header read, size limit `0xDFDBF`, board, printer type and version checks (errors 9–11, 14) | `bbf_read_header` `0x080064E6`, `bbf_check_header` `0x08006904`, `bbf_check_size` `0x08006924` | L/M |
| Version compare with the installed app (`0x08020024`) | `version_is_older` `0x08004268` | H |
| **Hash + signature over the file**: SHA-256 in 1 KB chunks with a progress bar, compared with `bbf[64:96]`, then `uECC_verify` | `bbf_verify_hash_and_signature` `0x0800679C` | H |
| SHA-256 (mbedTLS layout: init inline, `update` `0x0800C54E`, `finish` `0x0800C448`, `process` `0x08006B8C`) | | H |
| ECDSA: micro-ecc `uECC_verify` `0x0800C084` on **secp256k1**, curve struct `0x08012F68` (double_jacobian `0x0800764A`, mod_sqrt `0x080075D4`, x_side `0x0800772E`, mmod_fast `0x080073C4`) | | H |
| **Public key**: 64 B at RAM `0x2000009C`, flash file offset `0x1D994`. The **same key** is in the MK4 (`0x1DB64`), XL (`0x1D39C`) and iX (`0x1D7DC`) bootloaders | | H |
| Bad signature: `Warning! … Firmware signature verification failed!` with **IGNORE / CANCEL**. IGNORE flashes anyway, and `fw_signature` in DataExchange tells the app | `0x08009230` | H (screen) / M (flow) |
| Bad hash: same warning screen with the hash text | | H (screen) |
| "Fingerprint": nothing found. No strings or code compare a board fingerprint. The OTP byte read in main (`0x1FFF7A00`) is the only OTP access, and its purpose was not traced | | L |

**`verify_app_in_flash` `0x08008C80`** runs on every boot (H):
- reads 32 B at `0x08020000`. If all are 0xFF, the blank check `app_flash_is_blank` gives error 12
- length at `0x08020020` must be `< 0xE0000`, else error 8
- SHA-256 over `0x08020020 .. +len+480`, with the bar
- compares the hash, then `uECC_verify` with the **64-B signature stored right after the image**
- writes the signature result for the app (DataExchange).
So the bootloader writes bbf bytes from offset 64 on to `0x08020000` and keeps the signature behind the image.

---

## 7. Flash, xflash and EEPROM

- **Internal flash** (main, state 9; H):
  - unlock with KEYR `0x45670123` / `0xCDEF89AB`
  - clear SR `0xF3`
  - sector erase from **sector 5** up to the sector the image needs: PSIZE x32 (`CR |= 0x200`), SNB, SER, STRT
  - after each operation `FLASH_WaitForLastOperation` `0x0800BC96` (50 s timeout, error bits into `pFlash`)
  - program, with `Flashing firmware... NN%`
  - `HAL_FLASH_Lock` `0x0800C8F8`
  - sectors 0–4 (preboot and bootloader) are never erased by the bootloader. The program granularity was not traced.
- **xflash** (SPI3, CS **PD7**): `xflash_cs_high` `0x080042A0`, `xflash_spi_txrx_byte` `0x08004A1C`. Used by the *Erasing XFLASH & EEPROM* path (state 4). The opcode sequence was not traced (M).
- **Config EEPROM** (I2C1, PB8/PB9): `HAL_I2C_Master_Transmit` `0x08004C1C`, `eeprom_write_byte` `0x080059B4` (`[addr hi, addr lo, value]` + 5 ms). The erase path writes it (M).

---

## 8. Update state machine (main, `tbh` at `0x0800AB46`, state in `sl`, next state in `r5`)

The compiler shares tails between states, so the edges are **M/L**. The entry addresses and the calls in each state are **H**.

```mermaid
stateDiagram-v2
    [*] --> S0
    S0: S0 0x0800ADC2 wait for USB (USBH_Process, 1 ms ticks)
    S1: S1 0x0800AE02 find BBF (*.bbf or bbf_sfn), read header, size/type/version checks, compare with app 0x08020024
    S2: S2 0x0800AF44 screen_new_firmware FLASH / SKIP + countdown
    S3: S3 0x0800AF78 screen_dont_panic_erase ERASE?
    S4: S4 0x0800AF90 Erasing XFLASH & EEPROM (SPI3 + I2C1, bar)
    S5: S5 0x0800AF32 shared tail / transition (L)
    S6: S6 0x0800B44E Verifying firmware: SHA-256 + uECC over the file
    S7: S7 0x0800B4B6 signature result, debugger/tester check (DBGMCU_CR, PA13 probe)
    S8: S8 0x0800B4DC Warning! IGNORE / CANCEL
    S9: S9 0x0800B4FC Flashing firmware... erase sectors 5.., program, NN%
    S10: S10 0x0800B92C wait up to 500 ms
    S11: S11 0x0800B94C boot: splash, verify_app_in_flash, deinit, jump_to_app
    ERR: screen_error #126NN RESET
    S0 --> S1: MSC mounted (state 2)
    S0 --> S11: no USB / timeout, no update requested
    S0 --> ERR: update requested (0xAA/0xBB) but no USB (error 2)
    S1 --> S2: newer BBF found
    S1 --> S11: no BBF or not newer
    S1 --> ERR: invalid size/type/version, FS error
    S2 --> S6: FLASH
    S2 --> S11: SKIP / timeout
    S2 --> S3: erase request (L)
    S3 --> S4: ERASE
    S4 --> S11
    S6 --> S7
    S7 --> S9: signature + hash OK
    S7 --> S8: signature or hash failed, appendix broken off (PA13 high)
    S7 --> ERR: signature failed, appendix intact (PA13 low): error 6, nothing erased
    S8 --> S9: IGNORE
    S8 --> S11: CANCEL
    S9 --> S10: done
    S9 --> ERR: erase/program error (5)
    S10 --> S11
    S11 --> ERR: app blank (12) / corrupted (8)
    S11 --> [*]: jump_to_app 0x08020200
```

fw_update_flag behaviour (main `0x0800AAA6…`, H for the reads, M for the meaning):
- 0xAA ("on"): update from any `*.bbf` that is newer
- 0x55 ("older"): also allows an older file
- 0xBB: use the given file name
- 0xCA–0xCD: tester modes.
`DBGMCU_CR != 0` (debugger attached) sets a flag that skips a check before the signature step (L).

---

## 9. Strings and cross-references

All 83 referenced strings and data items, with their functions: `listing/mini-2.6.0.strings_xref.md`.
Raw string dump: `listing/mini-2.6.0.strings.txt`. UI strings:

| Address | String | Used by |
|---|---|---|
| `0x0801D1DD` | `*.bbf` | bbf_find_first |
| `0x0801D1E3` | `Bootloader %d.%d.%d` | draw_splash |
| `0x0801D1F7` | `Website:\nprusa.io/%s%.2d` | draw_website_line |
| `0x0801D210` | `Warning!`, `%s #%s%.2d` | screen_warning_ignore_cancel |
| `0x0801D224` / `0x0801D24C` | `Firmware signature\nverification failed!` / `Firmware hash\nverification failed!` | screen_warning_ignore_cancel |
| `0x0801D26F` / `0x0801D276` | `IGNORE` / `CANCEL` | screen_warning_ignore_cancel |
| `0x0801D27D` / `0x0801D283` | `RESET` / `CONTINUE` | screen_error |
| `0x0801D28C` | `Error! #%s%.2d` | screen_error |
| `0x0801D29B` / `0x0801D30D` | `%3ds` / `%3d%%` | draw_countdown / draw_percent |
| `0x0801D2A0`–`0x0801D2F6` | `New firmware`, `Firmware`, `%d.%d.%d-%s+%hd`, `%.6s...`, `%s\navailable.\nVersion: %s\nFile name: %s`, `Waiting ...` | screen_new_firmware |
| `0x0801D302` / `0x0801D308` | `FLASH` / `SKIP` | screen_new_firmware |
| `0x0801D313`, `0x0801D31F`, `0x0801D387` | `DON'T PANIC`, `This operation can\nnot be undone…`, `ERASE` | screen_dont_panic_erase |
| `0x0801D390` | `126` (error prefix of the MINI; XL `176`, iX `166`, MK4 computed at run time) | main |
| `0x0801D394` / `0x0801D3AC` / `0x0801D3BF` | `Erasing XFLASH & EEPROM` / `Verifying firmware` / `Flashing firmware...` | main |

Error table (`0x08013139`, stride 151; shown as `#126` + index, checked in the emulator, `images/screens/stock_07_error_NN`):

| # | Text |
|---|---|
| 00 | No error |
| 01 | This error code is not found in our database. Contact the support. |
| 02 | USB drive not connected! Please insert a USB drive with a valid firmware file. |
| 03 | Firmware file has invalid size! Check the file on the USB drive and try again. |
| 04 | Firmware file missing in the USB flash! |
| 05 | Error erasing flash! Restart the printer and try again. |
| 06 | Firmware signature verification failed! Only official signed firmware can be flashed. |
| 07 | Firmware hash verification failed! Firmware file is damaged. … |
| 08 | Firmware in the internal flash corrupted! Please reflash the firmware. |
| 09 | Firmware&hardware versions do not match. … |
| 10 | Firmware/printer types do not match. … |
| 11 | Firmware/printer versions do not match! … other revision of the Buddy board. |
| 12 | No firmware found in the internal flash! Please flash firmware first! |
| 13 | File system error! Try a different USB drive or format the drive with FAT32 … |
| 14 | USB flash drive contains unsupported firmware BBF file. |
| 15 | Unable to verify the extruder type, check the wiring and connectors. (shared code, not reached on the MINI as far as seen) |

Colours used: orange `0xF8651B`, grey `0x808080`, white `0xFFFFFF`, black, red (error background), and orange for the warning background.

---

## 10. Function map

The full list is `functions.csv` (`addr,size,name,subsystem,purpose,confidence`). The annotated listing with these names in
the headers and in the caller/callee comments is `listing/mini-2.6.0.annotated.S`. A plain objdump is `listing/mini-2.6.0.full.S`.

| Subsystem | Range / key functions |
|---|---|
| preboot | `0x08000188`–`0x0800030F` |
| startup, IRQ | Reset_Handler `0x0800E488`, SystemInit `0x0800580C`, handlers `0x08004E14`–`0x08004F06`, `0x0800509C`, `0x0800574C`, Default `0x0800E4D8` |
| boot logic | main `0x08009CF4`, jump_to_app `0x080041D0`, verify_app_in_flash `0x08008C80`, app_flash_is_blank `0x08004234` |
| LCD | `0x080046B6`, `0x080046D4`, `0x08004786`, `0x08008630`–`0x080087AC`, `0x0800CB2C` |
| graphics, UI | `0x0800861C`, `0x080088D4`–`0x08009B1C`, `0x0800BD3C`, `0x0800BD6A`, `0x0800BFF8` |
| USB host | `0x0800509C`, `0x0800799A`–`0x080084D8`, `0x0800BA58`–`0x0800BBF0`, `0x0800BF20`, `0x0800BF4A`, `0x0800CB70`–`0x0800D474` |
| FatFs | `0x080044D4`–`0x08004600`, `0x08005A10`–`0x0800657A`, `0x0800BFBC`, `0x0800C5C2`–`0x0800C8C4` |
| BBF, crypto | `0x0800679C`–`0x08006B8C`, micro-ecc `0x08004698`, `0x08004A78`, `0x0800729E`–`0x08007956`, `0x0800BE88`, `0x0800BED2`, `0x0800C084`; SHA `0x0800C448`, `0x0800C54E` |
| flash, xflash, EEPROM | `0x0800BC96`, `0x0800C8F8`, `0x080042A0`, `0x08004A1C`, `0x0800496C`–`0x08004C1C`, `0x080059B4` |
| HAL misc | GPIO `0x080042E8`/`0x080044A8`, NVIC `0x08004928`, delays `0x080058B0`/`0x080059DA`, SPI `0x0800CA00`/`0x0800BDFC`, RCC `0x0800C908`/`0x0800C8D4` |
| libgcc, newlib | `0x0800D490`–`0x08012ED0` (printf with float, dtoa, malloc, assert) |

## 11. Open points (not verified)
- The exact edges of states 2/3/5/10. (`probe_pa13_swdio` `0x080058C8` is the appendix check: its result goes to `appendix_status` in
  DataExchange, and PA13 low makes the bootloader refuse unsigned firmware. Seen in the emulator, not measured on a board.)
- The xflash erase opcode and the EEPROM range.
- The program granularity of the flash write.
- What the OTP byte at `0x1FFF7A00` decides.
- The knob and button pin decode in the TIM6 IRQ.

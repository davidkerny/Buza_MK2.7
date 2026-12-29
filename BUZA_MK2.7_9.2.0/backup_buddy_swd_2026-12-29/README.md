# SWD backup of a real Bůža Buddy board (2026-12-29)

Step 1 of [`TESTING_buzaR4b2_alpha.md`](../TESTING_buzaR4b2_alpha.md), done on a real board: STM32F407VG, ST-Link V3, OpenOCD on Windows.
Read twice, both dumps identical. Nothing was written to the chip. Pepík Cajzl keeps his backup in his head, right next to the vacuum.

| File | Address | What |
|---|---|---|
| `flash_1MB.bin` | `0x08000000` | whole internal flash: preboot, bootloader 2.6.0, firmware `9.2.0+17496.buzaR4b2-200` |
| `otp.bin` | `0x1FFF7800` | OTP of this one board (serial number, MAC address). Archive only, never write it |
| `option_bytes.bin` | `0x1FFFC000` | option bytes. Archive only, never write them |
| `uid_fsize.bin` | `0x1FFF7A10` | chip UID and flash size |
| `buddy.cfg` | | OpenOCD config: ST-Link, SWD 1 MHz, connect under reset |
| `SHA256SUMS.txt` | | checksums |

Not in it: the external flash (images, web) and the EEPROM (settings, calibration, Wi-Fi).

## What we found
- Readout protection is off (RDP `0xAA`) and no sector is write-protected, so SWD reads everything.
- The firmware is byte-identical to `BUZA_MK27_9.2.0_buzaR4b2-200_ALPHA.bbf` from the pre-release.
- Bootloader sectors 1–4 are byte-identical to Prusa's stock 2.6.0.
- **Sector 0 (preboot) is not**: 213 bytes differ from `bootloader-mini-2.6.0-PRUSA-STOCK.bin`. Firmware 9.2.0 skips sector 0
  when the board already has a 2.x bootloader, so a board keeps the preboot it has. A different hash of the whole
  bootloader is therefore not an error; compare sectors 1–4.

## Wiring

| ST-Link V3 | Buddy board |
|---|---|
| CLK | `CLK` |
| TMS | `DIO` |
| GND | `GND` |
| RST | `RST` |
| VCC (VTref, an input) | `3v3` end of the BOOT header (labels are on the bottom side) |
| TDO | `SWO`, optional |

Leave the BOOT jumper where it is. Printer cold and powered from its 24 V PSU; micro-USB does not power the board.

## Read it again
OpenOCD 0.12.0-7 from [xpack-dev-tools](https://github.com/xpack-dev-tools/openocd-xpack/releases/tag/v0.12.0-7), run in this folder:

```sh
openocd -f buddy.cfg -c "init; reset halt; dump_image new_flash.bin 0x08000000 0x100000; reset run; shutdown"
```

## Restore
**Not tried yet.** This overwrites the whole internal flash including the bootloader. Do not cut the power while it runs.
Use it on this board; on another one flash its own backup.

```sh
openocd -f buddy.cfg -c "init; reset halt; flash write_image erase flash_1MB.bin 0x08000000 bin; verify_image flash_1MB.bin 0x08000000 bin; reset run; shutdown"
```

If only the firmware is broken and the bootloader lives, flash a normal bbf from USB instead.

## Hantec for cajzli

| Word | What |
|---|---|
| cajzl | a Praguer; the reason backups were invented |
| Bůža | our printer; an MK3 frame with a MINI brain and Brno manners |

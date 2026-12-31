# buzaR4b2 ALPHA – test scenario

⚠ **Step 1 (ST-Link backup) first, no exceptions.** Do the steps in order, stop at the first thing that smells, take a photo of every new screen.

| Step | Result 2026-12-29 (`-200`, bare board with the display) |
|---|---|
| 1 Backup | ✅ two identical dumps |
| 2 New GUI | ✅ runs; the single checks not reported |
| 3 Bootloader 2.6.50 from a bbf | ✅ installed and works; the single checks not reported |
| 4 Way back 2.6.52 | ❔ emulator only |
| 5 Landscape bootloader 2.6.51 (ST-Link) | ✅ works, error screens too |
| `-400` firmware | ❔ simulator only |

Newer: the beta [`fw-9.2.0-buzaR4b10-beta1`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b10-beta1). Backup and recovery (steps 1 and 6) are the same for it. ⚠ If your board already has 2.6.51, skip steps 3 and 4: the 2.6.52 file would replace it.

## Files

Pre-release `fw-9.2.0-buzaR4b2-alpha1`, check them with `SHA256SUMS.txt`. Below it says `-200`; take `-400` for 0.9° X/Y motors.

| File | What |
|---|---|
| `BUZA_MK27_9.2.0_buzaR4b2-200_ALPHA.bbf` | new GUI, the bootloader stays |
| `…_BL2.6.50-BUZA_ALPHA.bbf` | the same + installs bootloader 2.6.50 (BŮŽA splash) |
| `…_BL2.6.52-PRUSA_ALPHA.bbf` | the same + installs 2.6.52 = Prusa's bootloader with a higher number, the way back without an ST-Link |
| `bootloader-mini-2.6.0-PRUSA-STOCK.bin` | Prusa's bootloader for the ST-Link |
| `bootloader-mini-2.6.50-BUZA-MK2.7.bin` | 2.6.50 for the ST-Link |
| `bootloader-mini-2.6.51-LANDSCAPE-PROTOTYPE-SWD-ONLY_at_0x08004000.bin` | landscape bootloader, ST-Link only, step 5 |

The firmware installs a bootloader only when its version is **higher** than the one in the printer, never lower.

## 0. What you need

- ST-Link V2 or V3 on SWDIO, SWCLK, GND and VTref (3V3; a V3 must have it), NRST optional. Printer on its own supply.
  Wiring and the Windows / OpenOCD way: [`backup_buddy_swd_2026-12-29/`](backup_buddy_swd_2026-12-29/README.md).
- A board with a broken appendix (every Bůža has it).
- pyOCD: `uv venv -p 3.12 ~/stlink_venv && uv pip install --python ~/stlink_venv/bin/python pyocd && ~/stlink_venv/bin/pyocd pack install stm32f407vg`.
  `pyocd list` must see the probe; if not, a udev rule is missing.
- FAT32 USB stick, a short G-code with a thumbnail and one without.

## 1. Backup

```sh
P=~/stlink_venv/bin/pyocd; T="-t stm32f407vg -M attach -O frequency=4000000"
$P commander $T -c halt -c 'savemem 0x08000000 0x100000 mini_flash_1.bin' -c 'savemem 0x1FFF7800 528 mini_otp.bin' -c 'savemem 0x1FFFC000 16 mini_optbytes.bin' -c resume
$P commander $T -c halt -c 'savemem 0x08000000 0x100000 mini_flash_2.bin' -c resume
sha256sum mini_flash_1.bin mini_flash_2.bin      # must be equal, otherwise read again
tail -c +16385 mini_flash_1.bin | head -c 114685 | sha256sum     # stock bootloader 2.6.0, sectors 1-4 = 7ff816ca…96e5
```

- Keep a copy on a second disk.
- Sector 0 (preboot) can differ from the stock file, so the hash of the whole stock file (`e0ce69d2…0a0a`) does not have to match.
- The external flash and the settings are not in the backup, they come back from a bbf.
- ❌ "No available debug probes", "IDCODE error" → udev rule, wiring, VTref. **Do not go on without a backup.**

## 2. New GUI

Flash `…buzaR4b2-200_ALPHA.bbf`, signature warning → IGNORE.

- [ ] Home: six tiles, orange focus, "BUZA MK2.7", footer on one line.
- [ ] File list: placeholder first, real picture a moment later, smooth scrolling.
- [ ] Pre-print: big thumbnail, time, material, Back left, Print right.
- [ ] Print: thumbnail left (none = sphere, box or B), the name stands 4 s then rolls, %, bar, times.
- [ ] Pause → Resume, Tune, Stop → "Do you really want to stop the print?" with No as default; after Stop the remaining time shows "-".
- [ ] Menus open fast, nothing left of the previous screen, nothing blue, nothing cut off.
- [ ] Settings, Wi-Fi, Connect, steps and lengths survived; a real print looks as with buzaR3.

❌ → photo, flash buzaR3, the settings stay.

## 3. Bootloader 2.6.50 from a bbf

Flash `…_BL2.6.50-BUZA_ALPHA.bbf`. The printer installs the bootloader and restarts by itself. ⚠ **Do not switch it off meanwhile.**

- [ ] Splash: ORIGINAL + **BŮŽA MK2.7**, version 2.6.50. It is sideways, that's expected.
- [ ] Start an update from the menu: FLASH / SKIP and IGNORE / CANCEL work with the knob (try CANCEL once), "Flashing firmware… NN %" runs to the end.
- [ ] The firmware starts after every restart.

❌ Black or frozen screen → step 6. An interrupted write heals itself; only a bootloader that starts and then hangs needs the ST-Link.

## 4. Way back without an ST-Link

Flash `…_BL2.6.52-PRUSA_ALPHA.bbf`.

- [ ] Prusa's splash, bootloader 2.6.52.
- [ ] Flash `…BL2.6.50…` again: Prusa's splash **must stay** (2.6.50 is lower). BŮŽA then needs 2.6.53 or higher.

## 5. Landscape bootloader 2.6.51 – optional, highest risk

⚠ It changes **code**. ST-Link only, after steps 1–4, with the backup at hand. The firmware in the printer must not be the `…BL2.6.52…` one,
it would put 2.6.52 over it at the next start.

```sh
$P load -t stm32f407vg -O frequency=4000000 --base-address 0x08004000 bootloader-mini-2.6.51-LANDSCAPE-PROTOTYPE-SWD-ONLY_at_0x08004000.bin
$P commander $T -c halt -c 'savemem 0x08004000 114685 readback.bin' -c reset
cmp readback.bin bootloader-mini-2.6.51-LANDSCAPE-PROTOTYPE-SWD-ONLY_at_0x08004000.bin && echo OK
```

- [ ] Splash in landscape, bar, "Bootloader 2.6.51", the firmware starts.
- [ ] The screens from step 3 sit on the display in landscape.
- [ ] Optional: update without a USB stick → error #12602 with RESET.

❌ blank, frozen, garbage → step 6. Sector 0 stays untouched. The firmware leaves 2.6.51 alone.

## 6. Recovery over the ST-Link

```sh
# stock bootloader back (sectors 0–4, the firmware stays):
$P load -t stm32f407vg -O frequency=4000000 --base-address 0x08000000 bootloader-mini-2.6.0-PRUSA-STOCK.bin
# or everything as before step 1 (bootloader + firmware):
$P load -t stm32f407vg -O frequency=4000000 --base-address 0x08000000 mini_flash_1.bin
```

- The stock file overwrites the preboot too; only your own `mini_flash_1.bin` has the original one.
- Then flash a normal bbf from USB, the pictures in the external flash must match the firmware.
- ⚠ **Never write the OTP or the option bytes.**

## 7. Report

Per step ✅/❌, photos of the splash and new screens, the bootloader version, anything slow.

Pepík Cajzl reported "it works" and sent a photo of his toaster.

## Hantec for cajzli
**cajzl** – a Praguer. **šalina** – a Brno tram; one letter group in the bootloader says ŠALINA, the MINI never draws it.

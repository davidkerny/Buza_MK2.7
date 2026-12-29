# buzaR4b2 ALPHA – test scenario (GUI overhaul + BŮŽA bootloader)

**Status 2026-12-29:** step 1 is done and `buzaR4b2-200` runs on a real Bůža. **Bootloader 2.6.50 (BŮŽA splash)
installed itself from the bbf in the normal way and works. Landscape bootloader 2.6.51, flashed with an ST-Link, works too.**
The single checks in steps 2, 3 and 5 were not reported one by one. Not on real hardware yet: the `-400` firmware (simulator) and
the way back 2.6.52 (emulator).
Do the steps **in order** and stop at the first thing that smells. Take a photo or a video of every new screen.

Files are in the GitHub pre-release `fw-9.2.0-buzaR4b2-alpha1` (check them against `SHA256SUMS.txt`).
Use `-200` or `-400` according to your X/Y motors. Below it says `-200`.

| File | What it is |
|---|---|
| `BUZA_MK27_9.2.0_buzaR4b2-200_ALPHA.bbf` | new GUI, Prusa's bootloader 2.6.0 inside (no bootloader change) |
| `BUZA_MK27_9.2.0_buzaR4b2-200_BL2.6.50-BUZA_ALPHA.bbf` | same firmware + installs bootloader **2.6.50** (BŮŽA MK2.7 splash, data-only patch) |
| `BUZA_MK27_9.2.0_buzaR4b2-200_BL2.6.52-PRUSA_ALPHA.bbf` | same firmware + installs **2.6.52** = Prusa's stock bootloader, only the version number raised → the way back without ST-Link |
| `bootloader-mini-2.6.0-PRUSA-STOCK.bin` | Prusa's original bootloader, SWD recovery |
| `bootloader-mini-2.6.50-BUZA-MK2.7.bin` | the 2.6.50 splash bootloader as a raw file (SWD) |
| `bootloader-mini-2.6.51-LANDSCAPE-PROTOTYPE-SWD-ONLY_at_0x08004000.bin` | landscape bootloader prototype, **code patch**, SWD only, step 5 |

How the bootloader update works: the firmware carries a bootloader inside; at start it installs it **only when its version is
higher** than the one in the printer (never down). That's why the way back is 2.6.52 and not 2.6.0.
The bootloader splash is still drawn portrait (the landscape one is step 5), so on the MK2.7 it shows sideways. That's expected.

## 0. What you need
- Wiring table and a Windows / OpenOCD way (no Python): [`backup_buddy_swd_2026-12-29/`](backup_buddy_swd_2026-12-29/README.md). An ST-Link V3 needs VTref connected.
- ST-Link (V2 or V3) on the SWD pins of the Buddy board (SWDIO, SWCLK, GND, VTref to 3V3; NRST optional), printer on its PSU.
  SWD only works on boards with the broken appendix – every Bůža board has it broken, otherwise it would not run our firmware.
- pyOCD: `uv venv -p 3.12 ~/stlink_venv && uv pip install --python ~/stlink_venv/bin/python pyocd && ~/stlink_venv/bin/pyocd pack install stm32f407vg`.
  `pyocd list` must see the probe (no probe = missing udev rule, not a missing ST-Link).
- A FAT32 USB stick, a short test G-code with a thumbnail and one without.

## 1. ST-Link backup – FIRST, no exceptions
```sh
P=~/stlink_venv/bin/pyocd; T="-t stm32f407vg -M attach -O frequency=4000000"
$P commander $T -c halt -c 'savemem 0x08000000 0x100000 mini_flash_1.bin' -c 'savemem 0x1FFF7800 528 mini_otp.bin' -c 'savemem 0x1FFFC000 16 mini_optbytes.bin' -c resume
$P commander $T -c halt -c 'savemem 0x08000000 0x100000 mini_flash_2.bin' -c resume
sha256sum mini_flash_1.bin mini_flash_2.bin      # must be equal, otherwise read again
tail -c +16385 mini_flash_1.bin | head -c 114685 | sha256sum     # stock bootloader 2.6.0, sectors 1-4 = 7ff816ca…96e5
```
Sector 0 (preboot) is left out of the check on purpose: on a real board it differed from the stock file and the firmware does not rewrite it on a 2.x
bootloader. The hash of the whole stock file (`e0ce69d2…0a0a`) therefore does not have to match.
Keep the backup on a second disk. The external flash (resources) and the EEPROM (settings) are not in it – they come back from a bbf.
✅ two identical dumps → go on. ❌ "No available debug probes" / "IDCODE error" → udev rule, wiring, VTref; don't continue without a backup.
**Result 2026-12-29: ✅** two identical dumps, sectors 1-4 = stock 2.6.0, see [`backup_buddy_swd_2026-12-29/`](backup_buddy_swd_2026-12-29/README.md).

## 2. New GUI (bootloader untouched)
Flash `…buzaR4b2-200_ALPHA.bbf` like any bbf (signature warning → IGNORE). Check:
- [ ] Home: six tiles, orange focus, header "BUZA MK2.7"; footer = nozzle, bed, filament, speed in one line.
- [ ] File list: 16×16 previews (placeholder first, real thumbnail a moment later), scrolling is smooth.
- [ ] Pre-print: big thumbnail, Print time / Material / Used, Back left, Print right.
- [ ] Print the test file: thumbnail left (no-thumbnail file → sphere / box / B), file name stands 4 s then rolls, %, bar, times.
- [ ] Pause → Resume, Tune, Stop → "Do you really want to stop the print?" with No as default; after Stop the remaining time shows "-".
- [ ] Menus open fast, no leftovers of the previous screen, Back always left, nothing blue, nothing cut off.
- [ ] Settings, Wi-Fi/Connect, steps and axis lengths survived the update; a real print looks the same as with buzaR3.
❌ anything wrong → photo, go back with buzaR3 (settings survive within 9.2.0).

## 3. BŮŽA splash bootloader 2.6.50 (via bbf, no ST-Link needed)
Flash `…buzaR4b2-200_BL2.6.50-BUZA_ALPHA.bbf`. After the firmware install the printer updates its bootloader (progress screen)
and restarts by itself – **don't switch it off during that**.
**Result 2026-12-29: ✅** flashed like any other bbf, the custom bootloader installed and works. Checklist below not reported yet.
- [ ] Restart shows ORIGINAL (grey) + **BŮŽA MK2.7** (Helvetica Neue) instead of PRUSA MINI, bootloader version 2.6.50. Photo!
- [ ] Put any of our bbfs on the stick and start an update from the menu: "New firmware" FLASH/SKIP works with the knob,
      the orange signature warning IGNORE/CANCEL works (try CANCEL once), "Flashing firmware… NN %" runs to the end.
- [ ] The firmware boots normally after each restart.
❌ Black or frozen screen after the bootloader update → step 6 (SWD recovery). An interrupted write heals itself (the printer
starts the firmware, which installs the bootloader again); only a bootloader that starts and then hangs needs the ST-Link.

## 4. Way back without ST-Link: 2.6.52 (Prusa splash)
Flash `…buzaR4b2-200_BL2.6.52-PRUSA_ALPHA.bbf`.
- [ ] Restart shows the original ORIGINAL PRUSA MINI splash, bootloader 2.6.52.
- [ ] Flash `…BL2.6.50-BUZA_ALPHA.bbf` once more: the splash must stay Prusa's (2.6.50 < 2.6.52, never down).
      That's correct – write it down as "version rule works". BŮŽA comes back later as 2.6.53+.

## 5. Landscape bootloader 2.6.51 – optional, ST-Link only, highest risk
This one changes **code**, not only pictures. Only after 1–4 passed and with the backup from step 1 at hand.
The firmware in the printer must be `…_ALPHA.bbf` or `…BL2.6.50…` (after step 4 it is). With the `…BL2.6.52…` firmware
the printer would overwrite 2.6.51 with 2.6.52 on the next start.
```sh
$P load -t stm32f407vg -O frequency=4000000 --base-address 0x08004000 bootloader-mini-2.6.51-LANDSCAPE-PROTOTYPE-SWD-ONLY_at_0x08004000.bin
$P commander $T -c halt -c 'savemem 0x08004000 114685 readback.bin' -c reset
cmp readback.bin bootloader-mini-2.6.51-LANDSCAPE-PROTOTYPE-SWD-ONLY_at_0x08004000.bin && echo OK
```
Sector 0 (preboot) stays untouched. It can differ from the stock file (step 1); 2.6.51 works with such a preboot too.
**Result 2026-12-29: ✅** written over ST-Link V3 with OpenOCD (sectors 1-4 only), read back identical, preboot and firmware unchanged.
Owner's report: landscape, error screens, everything works, the firmware boots.
- [ ] Splash in landscape: ORIGINAL / BŮŽA MK2.7, progress bar, "Bootloader 2.6.51", then the firmware boots as before.
- [ ] Repeat the screens from step 3 (New firmware FLASH/SKIP, signature warning, Flashing %) – all must sit on the screen in landscape.
- [ ] Optional: update flag without a USB stick → error screen #12602 with RESET.
❌ blank / frozen / garbage → step 6.
The firmware leaves 2.6.51 alone (2.6.51 is higher than what it requires). Way back: step 4 bbf or step 6.

## 6. SWD recovery
```sh
# stock bootloader back (sectors 0–4, the firmware stays):
$P load -t stm32f407vg -O frequency=4000000 --base-address 0x08000000 bootloader-mini-2.6.0-PRUSA-STOCK.bin
# or everything as it was before step 1 (bootloader + firmware):
$P load -t stm32f407vg -O frequency=4000000 --base-address 0x08000000 mini_flash_1.bin
```
The stock file also replaces the preboot in sector 0; only your own `mini_flash_1.bin` brings back the original one.
Then flash a normal bbf from USB (resources in the external flash must match the firmware). Never write OTP or option bytes.

## 7. Report back
Per step ✅/❌, photos of the splash and the new screens, the bootloader version shown, anything that took longer than you'd like.
After that: buzaR4 release + the decision whether BŮŽA splash goes into the normal builds.

Pepík Cajzl skipped step 1 once. His printer has been "in Prague for repair" since 2019.

## Hantec for cajzli
- *cajzl* – a Praguer; *Pepík Cajzl* – the house example of how not to do it.
- *šalina* – Brno tram; the third logo glyph says ŠALINA, the MINI never draws it, it's there for the soul.

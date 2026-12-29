# Bůža MK2.7 – firmware 9.2.0 (the Brno edition, šohaji)

Prusa MK3 frame + Prusa MINI Buddy board = **Bůža MK2.7**. Built on Prusa-Firmware-Buddy **v9.2.0** (MINI build 17496).
The firmware is betálné, the documentation is in hantec. If you don't gómat, the glossary is at the bottom.

## Landscape only from buzaR4

Every MK2.7 has the display mounted landscape (lying on its side, knob on the right). So from **buzaR4** on we build only
the landscape firmware: two files per release, `-200` and `-400`. Portrait builds (`buza<N>`) ended with **buza3**; the
files stay here for history, new ones are not made. Even Pepík Cajzl can now pick the right file on the first try. Second.

## Version scheme

`9.2.0+17496.buzaR<N>[b<M>]-<200|400>`, e.g. `9.2.0+17496.buzaR4b2-200`
- `9.2.0+17496` = the official Prusa version and MINI build number. Prusa Connect looks at this part, so we leave it alone, like the Prýgl in August.
- `buzaR` = landscape (320×240). `buza` without the R = portrait, **buza3 and older only**.
- `<N>` = our release counter; `b<M>` = test build (beta) before release N, file name ends with `_TEST`
- `-200` / `-400` = X/Y motors 1.8° / 0.9°

## Files

| File | What | Tested |
|---|---|---|
| `BUZA_MK27_9.2.0_buzaR3-200.bbf` / `-400.bbf` | landscape, **current release** | buzaR3-200 on a real printer |
| `BUZA_MK27_9.2.0_buzaR4b2-200_TEST.bbf` / `-400_TEST.bbf` | landscape **GUI v2** test build (see below) | buzaR4b2-200 runs on a real printer (2026-12-29), checklist still open; -400 simulator only |
| `BUZA_MK27_9.2.0_buza3-200.bbf` / `-400.bbf` | portrait, the last one ever | compiled, not on a printer |
| `Configuration_MINI.h`, `Configuration_MINI_adv.h` | Marlin config | |
| [`patches/portrait/`](patches/portrait/) | base layer: everything we changed against clean Prusa v9.2.0 (13 patches) | |
| [`patches/rot90/`](patches/rot90/) | landscape display and GUI v2, applied on top of portrait (68 patches) | |

## What's different from Prusa (aneb co jsme tam nadrbli)

- MK3 frame motion: X/Y/Z/E steps, directions and currents for the MK3 mechanics; motion limits follow the MK3.5, not a šalina driver late for his shift.
- 400-step variant gets lower limits for **all** firmware moves (XY 150 mm/s, accel 1000, probe/homing/park slower). 0.9° motors lose torque at speed.
- Crash detection is **off** by default: the MINI stallguard tuning on an MK3 frame throws false crashes.
- Experimental menu (Settings → Hardware → Experimental, from Kerny's 6.6.0): steps, directions, currents for X Y Z E, Z length, **X/Y axis length**.
- **X/Y axis length = printer size** (100–600 mm): travel limits, homing, bed mesh, probe range, print area, parking, power panic, selftest and first layer calibration all follow it.
- **Ignore Calibration** switch (Settings → Hardware, off by default): no calibration wizard and no "Please complete Calibrations" nagging. The selftest still runs from the menu if you feel like some hokna.
- MK3.5/MK3.5S G-codes are accepted as compatible. For Prusa Connect the printer stays a MINI. In the slicer add the MINI thumbnails `16x16, 220x124, 240x240` QOI, otherwise the printer shows you as much preview as a Praguer sees zoncna.
- No BSOD on a blank OTP (boards without a serial number), from Kerny.
- Bůža boot logo, header **BUZA MK2.7**, no QR code and no "Scan me!" anywhere. Red error screens say MK2.7 instead of MINI, otherwise they stay Prusa's.

What we **didn't** touch: thermal protection, heating, safety checks. Those stay exactly Prusa's. We joke about Brno, not about a hotend on fire.

### buzaR4 – major GUI overhaul (test build buzaR4b2, the -200 runs on a real printer)

**Testing:** follow [`TESTING_buzaR4b2_alpha.md`](TESTING_buzaR4b2_alpha.md) (ST-Link backup → GUI → BŮŽA bootloader 2.6.50 → way back 2.6.52 → optional landscape bootloader 2.6.51). Files: GitHub pre-release `fw-9.2.0-buzaR4b2-alpha1`. SWD backup of a real board: [`backup_buddy_swd_2026-12-29/`](backup_buddy_swd_2026-12-29/README.md).

Not a polish, a rebuild: every screen of the landscape UI got a new layout, new buttons, new icons, a new footer and a
faster redraw. The biggest change since we put a MINI board into an MK3 frame and called it Bůža. Pepík Cajzl calls it
"a reskin" – the same way he calls Brno "a suburb of Vienna that got lost".

<p align="center"><a href="../images/mk27_fw_9.2.0_gui_v2.png"><img src="../images/mk27_fw_9.2.0_gui_v2.png" width="90%" alt="GUI v2 in the simulator: home, printing, pre-print, settings, file list, stop dialog"></a></p>

PrusaSlicer 3.0 calm in Prusa colours: black background, white text, orange for what you picked, dark grey tiles and
buttons, nothing blue (the MINI panel shows dark half-tones about as well as a Praguer shows manners).
- **Home:** six big tiles with 48×48 icons.
- **Printing:** thumbnail on the left (no thumbnail = a lit sphere, box or letter B, picked by the file name), big file name
  without the extension (stands 4 s, then rolls), status line, %, thin orange bar, Elapsed / Remaining, buttons with an icon and text.
  One knob step past the last button shows the big preview screen.
- **Pre-print:** big thumbnail, print time, material, filament used; Back on the left, Print on the right.
- **File list:** 16×16 previews, a placeholder at once, the real thumbnail loads in the background.
- **Footer:** one line – nozzle and bed always, two slots of your choice (default filament and speed).
- **Menus and dialogs:** orange focus bar, labels in sentence case, Back / No always on the left, the safe button stays the default.
  Stop asks *"Do you really want to stop the print?"*.
- **Faster menus:** every pixel goes to the display once instead of up to three times (opening a menu ~224 → ~83 ms).
- Flash 95.5 % (buzaR3: 99.96 %): the 9×16 font went, two font sizes are enough.

Flash it like any other bbf (the bootloader warns that it's not signed by Prusa → IGNORE). To go back, flash buzaR3;
between 9.2.0 builds the settings survive. Full change list version by version (Czech): [`docs/ZMENY.md`](../docs/ZMENY.md).
GUI spec for the curious: [`docs/design/GUI_v2.md`](../docs/design/GUI_v2.md). Photo of anything that smells of Pepík Cajzl → Kerny.

### Axis length – how to stop the bed hitting the front
The Y-axis length is the **maximum Y coordinate**, not the travel. Our slicer profile parks at `G1 X241 Y201`, so any length
of 201 or more changes nothing. In Control → Move Axis step Y forward 1 mm at a time, find where the bed hits, set the
length 2–3 mm less and save with **Yes** (No throws it away). Better: replace the park line in the end G-code with
`G27 W0`; the firmware then parks 10 mm short of the configured ends and you never touch the slicer again.

## New in Prusa 9.2.0 that matters on a MINI

- New **Printer Functions** menu (Settings and Tune): Crash Detection, Autoload, G-Code Checks and the other toggles moved here.
- Faster Prusa Connect transfers; plain G-code from Connect starts printing before the download finishes.
- PrusaLink uploads survive bad Wi-Fi; Wi-Fi picks the strongest access point. The Wi-Fi module is updated on the first start, give it a minute.
- Security fixes for Wi-Fi, Connect and USB drives.
- A pause or filament change near the top of Z no longer resumes lower. Z no longer grinds into its end before homing. The 2-second screen freeze after boot is gone. `M92` steps are no longer reset by homing.
- Save Logs To File creates a new file each time. Display dimming: not for the MINI, buy a lamp.

## After flashing

1. 400-step: Experimental → **Reset steps**, then check that a 100 mm move is really 100 mm. Measure it, don't guess it like a tram timetable.
2. Set the **X/Y axis length** to the real travel of YOUR printer, rather 1–2 mm shorter.
3. Check Printer Functions → **Crash Detection** is off. A value stored by older firmware wins over our default.
4. Going back to 6.x may wipe the settings. The config only migrates forward, like a Brno guy who once moved to Prague.

## Build it yourself

```
git clone --depth 1 --branch v9.2.0 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch ../patches/rot90/*.patch     # paths relative to this folder
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO     # or 400
```

`DEVELOPMENT_ITEMS_ENABLED=NO` is how Prusa builds its releases too (buzaR4 on; without it the flash is full).
About 6 minutes on 8 cores: one škopek, if you're a professional. `tools/init.sh` in the repo root does the clone and `git am` for you.

## Disclaimer

Compiled, tested in the simulator, and buzaR3-200 runs on a real Bůža (stakeholder-approved: "maká to"). The other variants
are the same code with different motor steps. If it breaks, you get to keep both pieces. Warranty is the same as for a bike
left unlocked in the štatl.

## Hantec for cajzli

For cajzli, who need subtitles in their own country. Dry definition first, the honest one after.

| Word | What |
|---|---|
| cajzl | a Praguer; that's you, or close enough |
| šohaj | a lad (Moravian); anyone who still reads READMEs |
| šalina | tram; a sweaty tin can full of other people's armpits, on rails |
| štatl | Brno city centre; everywhere else is a clerical error |
| Prýgl | the Brno reservoir; green soup you fall into and climb out of with a new skin disease |
| hokna | work; the thing that happens between two beers if you are careless |
| škopek | beer, glass included; the unit of time, truth and bladder damage |
| betálné | great, excellent; said of goulash, a firmware build, or clean results from the clap clinic |
| gómat | to get it, understand; if you don't, read it again, you muppet |
| zoncna | the sun; a thing developers have heard rumours about |
| aneb co jsme tam nadrbli | "or what we crammed in there"; the honest name of every changelog |
| maká to | "it works"; the highest praise a Brno stakeholder hands out, once per decade |

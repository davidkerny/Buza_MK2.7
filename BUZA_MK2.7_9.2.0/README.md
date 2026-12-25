# Bůža MK2.7 – firmware 9.2.0 (the Brno edition, šohaji)

Prusa MK3 frame + Prusa MINI Buddy board = **Bůža MK2.7**. Built on Prusa-Firmware-Buddy **v9.2.0** (MINI build 17496).
The firmware is betálné, the documentation is in hantec. If you don't gómat, the glossary is at the bottom. Read it twice, you cajzl.

## Version scheme

`9.2.0+17496.buzaR3-200`
- `9.2.0+17496` = the official Prusa version and MINI build number. Prusa Connect looks at this part, so we leave it alone, like the Prýgl in August.
- `buza` = display upright (portrait), `buzaR` = display lying on its side (landscape, 320×240), like a borec after the third škopek.
- the number = our release counter
- `-200` / `-400` = X/Y motors 1.8° / 0.9°

## Files

- `BUZA_MK27_9.2.0_buza<N>-200.bbf` / `-400.bbf` – portrait
- `BUZA_MK27_9.2.0_buzaR<N>-200.bbf` / `-400.bbf` – landscape
- `BUZA_MK27_9.2.0_buzaR4b2-200_TEST.bbf` / `-400_TEST.bbf` – **test build of the new landscape GUI v2**, simulator-tested only (see below)
- `Configuration_MINI.h`, `Configuration_MINI_adv.h` – Marlin config
- `patches/portrait/` – everything we changed against clean Prusa v9.2.0
- `patches/rot90/` – the landscape display, applied on top of portrait

## What's different from Prusa (aneb co jsme tam nadrbli)

- MK3 frame motion: X/Y/Z/E steps, directions and currents for the MK3 mechanics; motion limits follow the MK3.5, not a šalina driver late for his shift.
- 400-step variant gets lower limits for **all** firmware moves (XY 150 mm/s, accel 1000, probe/homing/park slower). 0.9° motors lose torque at speed faster than a Brno bar loses its terrace in October.
- Crash detection is **off** by default. The MINI stallguard tuning on an MK3 frame throws false crashes more often than a drunk on Kobližná throws up.
- Experimental menu (Settings → Hardware → Experimental, from Kerny's 6.6.0): steps, directions, currents for X Y Z E, Z length, **X/Y axis length** per printer.
- **Ignore Calibration** switch (Settings → Hardware, off by default): no calibration wizard and no "Please complete Calibrations" nagging. The selftest still runs from the menu if you feel like doing some hokna.
- MK3.5/MK3.5S G-codes are accepted as compatible. For Prusa Connect the printer stays a MINI. In the slicer add the MINI thumbnails `16x16, 220x124, 240x240` QOI, otherwise the printer shows you exactly as much preview as a Praguer sees zoncna.
- No BSOD on a blank OTP (boards without a serial number), from Kerny.
- Home screen header reads **BUZA MK2.7**, Kerny's icons and logo, Pepa's face where Prusa put theirs.
- **X/Y axis length = printer size** (100–600 mm): travel limits, homing, bed mesh, probe range, print area, parking, power panic, selftest and first layer calibration all follow it.

### Landscape only (buzaR), new in buza3
- Bůža logo on the boot screen, because a boot without a logo is like Brno without the Petrov cathedral: technically still there, but who would know.
- Printing screen: status messages ("Waiting for hotend" and friends) and the footer in the smallest font, footer, file name and progress bar 3 px lower. It used to be crammed at the top like a šalina at five o'clock.
- Printing time and Remaining time on one row; Remaining time now ends where the progress bar ends instead of licking the screen edge.
- **Preview screen during a print** (thumbnail, progress bar, %): turn the knob one step past Stop (or Home after the print), or wait 30 s without touching anything. Any turn or click brings you back. Prusa never showed this screen on a MINI at all; now you can stare at your Benchy like a tourist at the Brno astronomical clock, wondering what it actually does.
- Red error screens and warning dialogs: no QR code, no "Scan me!". Nobody scans a QR code at 2 a.m. with a blob of PETG on the hotend.
- "Heating disabled due to 30 minutes of inactivity" fits on the screen.
- Flash is 99.9 % full. There is about as much room left as in a Kotlářská pub on a match day.

### Landscape GUI v2 – test build buzaR4b2 (not tested on a printer yet)

<p align="center"><a href="../images/mk27_fw_9.2.0_gui_v2.png"><img src="../images/mk27_fw_9.2.0_gui_v2.png" width="90%" alt="GUI v2 in the simulator: home, printing, pre-print, settings, file list, stop dialog"></a></p>

From now on the landscape display is the default for every MK2.7; portrait builds are no longer made. The new look is
PrusaSlicer 3.0 calm in Prusa colours: black background, white text, orange for what you picked, dark grey tiles and
buttons, nothing blue (the MINI panel shows dark half-tones about as well as a Praguer shows manners).
- **Home:** six big tiles with 48×48 icons.
- **Printing:** thumbnail on the left (bigger ones centred and cropped, smaller ones centred; no thumbnail = a lit sphere,
  box or letter B, picked by the file name), big file name without the extension (stands 4 s, then rolls), status line,
  %, thin orange bar, Elapsed / Remaining, buttons with an icon and text.
- **Pre-print:** big thumbnail, print time, material, filament used; Back on the left, Print on the right.
- **File list:** 16×16 previews, a placeholder at once, the real thumbnail loads in the background.
- **Footer:** one line – nozzle and bed always, two slots of your choice (default filament and speed).
- **Menus and dialogs:** orange focus bar, labels in normal case, Back / No always on the left, the safe button stays the default.
  Stop asks *"Do you really want to stop the print?"*.
- **Faster menus:** every pixel is sent to the display once instead of up to three times (opening a menu ~224 → ~83 ms).
- Red error screens say MK2.7 instead of MINI. Flash 95.5 % – the old 9×16 font went, two font sizes are enough.

Flash it like any other bbf (bootloader shows a warning because it's not signed by Prusa → IGNORE).
To go back, flash buzaR3; between 9.2.0 builds the settings survive. Full change list version by version:
[`docs/meetings/ZMENY.md`](../docs/meetings/ZMENY.md) (Czech). Photo of anything that smells of Pepík Cajzl → Kerny.

### Axis length – how to stop the bed hitting the front
The Y-axis length is the **maximum Y coordinate**, not the travel. Our slicer profile parks at `G1 X241 Y201`, so any length of 201 or more changes nothing. In Control → Move Axis step Y forward 1 mm at a time, find where the bed hits, set the length 2–3 mm less and save with **Yes** (No throws it away, like a Prague tourist throws away a Starobrno). Better still, replace the park line in the end G-code with `G27 W0`: the firmware then parks 10 mm short of the configured ends and you never touch the slicer again.

What we **didn't** touch: thermal protection, heating, safety checks. Those stay exactly Prusa's. We joke about Brno, not about a hotend on fire.

## New in Prusa 9.2.0 that matters on a MINI

- New **Printer Functions** menu (Settings and Tune): Crash Detection, Autoload, G-Code Checks and the other toggles moved here.
- Faster Prusa Connect transfers. Plain G-code from Connect starts printing before the download finishes.
- PrusaLink uploads survive bad Wi-Fi. Wi-Fi picks the strongest access point. The Wi-Fi module gets updated on the first start, so give it a minute, like the šalina at Česká.
- Security fixes for Wi-Fi, Connect and USB drives.
- A pause or filament change near the top of Z no longer resumes lower. Z no longer grinds into its end before homing. The 2-second screen freeze after boot is gone. `M92` steps are no longer reset by homing.
- Save Logs To File now creates a new file each time.
- Display brightness/dimming: not for the MINI. Tough luck, buy a lamp.

## After flashing

1. 400-step: Experimental → **Reset steps**, then check that a 100 mm move is really 100 mm. Measure it, don't guess it like a tram timetable.
2. Set the **X/Y axis length** to the real travel of YOUR printer, rather 1–2 mm shorter. Every Bůža is a little different, like every pub's škopek.
3. Check Printer Functions → **Crash Detection** is off. A value stored by older firmware wins over our default.
4. Going back to 6.x may wipe the settings. The config only migrates forward, like a Brno guy who once moved to Prague.

## Build it yourself

```
git clone --depth 1 --branch v9.2.0 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch          # + ../patches/rot90/*.patch for landscape
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17496.buzaR3-200 --version-suffix-short=+17496 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200          # or 400
```

About 6 minutes on 8 cores. Exactly long enough for one škopek, if you're a professional.

## Disclaimer

Compiled, tested in the simulator, and buzaR3-200 runs on a real Bůža (stakeholder-approved: "maká to"). The other variants are the same code with different motor steps. If it breaks, you get to keep both pieces. Warranty is the same as for a bike left unlocked in the štatl.

## Hantec for cajzli

For cajzli, who need subtitles in their own country. Dry definition first, the honest one after.

| Word | What |
|---|---|
| cajzl | a Praguer; that's you, or close enough |
| šalina | tram; a sweaty tin can full of other people's armpits, on rails |
| štatl | Brno city centre; everywhere else is a clerical error |
| Prýgl | the Brno reservoir; green soup you fall into and climb out of with a new skin disease |
| hokna | work; the thing that happens between two beers if you are careless |
| škopek | beer, glass included; the unit of time, truth and bladder damage |
| love | money; this project makes none, in either sense |
| betálné | great, excellent; said of goulash, a firmware build, or clean results from the clap clinic |
| čurina | fun; the only wages paid here |
| gómat | to get it, understand; if you don't, read it again, you muppet |
| rožnout | to switch on: a light, a printer, never your partner after this many hours of firmware |
| zoncna | the sun; a thing developers have heard rumours about |

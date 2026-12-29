# DECISIONS – still in force, oldest first, one line each. Link, don't copy.

Full history per version (Czech): [`../ZMENY.md`](../ZMENY.md).

## Firmware (6.4.2 … 9.2.0 buza3)
- 2026-11 · 8.0.2 · Version string `<Prusa ver>+<official MINI build no>.buza…-<200|400>`; never a `-suffix` (Prusa Connect breaks).
- 2026-11 · 8.0.2 · Safety stays Prusa's (thermal, motion limits, selftest); Kerny's selftest force-pass and ±20 mm tolerance NOT taken.
- 2026-11 · 8.0.2 · Motion limits follow MK3.5; the 400-step variant gets lower limits for all firmware moves.
- 2026-11 · 8.0.2 · Crash detection default OFF (MINI stallguard false-triggers on the MK3 frame).
- 2026-11 · 8.0.3 · "Ignore Calibration" switch (Settings → Hardware), opt-in, default off.
- 2026-11 · 8.0.3 buza2 · MK3.5 G-codes accepted as compatible; for Prusa Connect the printer stays a MINI.
- 2026-12 · 8.0.3 · Landscape: MADCTL 0xA0 (knob right); reset check accepts E0/F0/F8; a real panel glitch = Prusa's full reset.
- 2026-12-22 · 9.2.0 buzaR2 · GUI changes only in landscape and visuals only (rects, colours, fonts, wording).
- 2026-12-22 · 9.2.0 buzaR2 · No QR codes and no "Scan me" anywhere; red error screens otherwise stay Prusa's.

## Landscape GUI v2 (buzaR4 on) – spec in [`../design/GUI_v2.md`](../design/GUI_v2.md)
- 2026-12-24 · **Only landscape builds from buzaR4** (all MK2.7 have the display landscape): 2 bbf per release; portrait ended with buza3.
- 2026-12-24 · Palette: black bg, white text, #AAAAAA secondary, #3A3A3A tiles/buttons, focus #F8651B + white, disabled #8A8A8A, Stop #FF8A70; no blue.
- 2026-12-24 · Back / Cancel / No LEFT, forward action RIGHT, in every button row; Prusa's safe default button stays.
- 2026-12-24 · Two fonts (11×18, 7×13), 9×16 dropped; home header only "BUZA MK2.7".
- 2026-12-24 · Releases built with `DEVELOPMENT_ITEMS_ENABLED=NO` like Prusa's official builds; the Experimental menu stays.
- 2026-12-24 · Thumbnails use the sizes the profiles already emit (16×16, 220×124, 240×240/200×240), drawn 1:1 and cropped; no slicer change required.
- 2026-12-24 · No thumbnail → one of three placeholder pictures (sphere, box, B), stochastic dither, picked by file-name hash, same everywhere.
- 2026-12-24 · Speed outranks looks; every new widget states its redraw cost; file-reading features only after a measurement.
- 2026-12-25 · Sentence case for headers, buttons and menu labels (flash strings only; file and user names never recased).
- 2026-12 · buzaR4b1 · Owner wordings: "Do you really want to stop the print?", "Sort files by"; calibration warning Calibrate left / Ignore right (default Ignore).
- 2026-12 · buzaR4b1 · Printing-screen file name: Font::normal white, no extension, 4 s hold then roll; menus keep Prusa's roll timing.
- 2026-12 · buzaR4b1 · Edited spin value stays a black chip with an orange number (edit indicator).

## Bootloader (2.6.50 and landscape 2.6.51 run on a real printer since 2026-12-29)
- 2026-12-25 · Splash: ORIGINAL Helvetica Neue Roman 16 + BŮŽA MK2.7 Bold 26, glyph 3 ŠALINA → candidate 2.6.50 (data only).
- 2026-12-25 · Custom bootloader only via the opt-in build option `BUZA_BOOTLOADER_BIN` (off); first hardware test only with an SWD backup + ST-Link.

## Style and workflow
- Typography: Helvetica Neue only (licensed, never in git), Arial and its clones banned, proportions never distorted.
- Language: docs, READMEs, code comments, commits and chat in English Brno hantec (ZMENY.md in Czech); code comments and
  commits roast Pepík Cajzl, one line next to a real explanation; no jokes in safety text.
- The owner reviews simulator screenshots; a printer bbf only after approval; printer tests (speed + whole UI) together at the end.
- Git: commit to `main`, no new branches; no push / release / PR merge without an explicit owner's order.
- 2026-12-25 · next after buzaR4b2 · Big-thumbnail screensaver stays (auto, after inactivity), but the knob no longer opens it: that invisible knob position broke the rule that every control is visible. Knob past the end buttons scrolls the file name instead (T18).

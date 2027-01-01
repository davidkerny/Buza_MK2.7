# DECISIONS – still in force, oldest first, one line each. Link, don't copy.

Full history per version (Czech): [`../ZMENY.md`](../ZMENY.md).

## Firmware (6.4.2 … 9.2.0 buza3)
- 2026-11 · 8.0.2 · Version string `<Prusa ver>+<official MINI build no>.buza…-<200|400>`; never a `-suffix` (Prusa Connect breaks).
- 2027-01-01 · 9.2.0 · **Releases are numbered only R6, R7, …** (owner: "čísluj jen R*"): no `b` in published names, one number that only grows, also across new Prusa bases; not tried on a printer = GitHub pre-release; test builds stay local as `_TEST.bbf`. Version `9.2.0+17496.buzaR6-200`, tag `fw-9.2.0-buzaR6`. R5b1 was the last `b` release.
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
- 2026-12-24 · Two sizes of text, 18 and 13 px, no third one (proportional from b16, see 2027-01-01); home header only "BUZA MK2.7".
- 2026-12-24 · Releases built with `DEVELOPMENT_ITEMS_ENABLED=NO` like Prusa's official builds; the Experimental menu stays.
- 2026-12-24 · Thumbnails use the sizes the profiles already emit (16×16, 220×124, 240×240/200×240), drawn 1:1 and cropped; no slicer change required.
- 2026-12-24 · No thumbnail → one of three placeholder pictures (sphere, box, B), stochastic dither, picked by file-name hash, same everywhere.
- 2026-12-24 · Speed outranks looks; every new widget states its redraw cost; file-reading features only after a measurement.
- 2026-12-25 · Sentence case for headers, buttons and menu labels (flash strings only; file and user names never recased).
- 2026-12 · buzaR4b1 · Owner wordings: "Do you really want to stop the print?", "Sort files by"; calibration warning Calibrate left / Ignore right (default Ignore).
- 2026-12 · buzaR4b1 · Printing-screen file name: Font::normal white, no extension, 4 s hold then roll; menus keep Prusa's roll timing.
- 2026-12 · buzaR4b1 · Edited spin value stays a black chip with an orange number (edit indicator).
- 2026-12-29 · buzaR4b4 · File icons (real thumbnails and placeholders) never turn white on the focused row. Thumbnails have the corners of the buttons (r 5), the scroll bar r 1.
- 2026-12-29 · buzaR4b4 · Pre-print column: `Time` / value, `Material` / type / weight, no "Used"; about centred on the thumbnail (y 50-146).
- 2026-12-29 · buzaR4b5 · The pre-print screen opens right after the click and the thumbnail comes last. For that it no longer waits for the print buffer; the buffer is still full before the first move. The only change of Prusa's print start so far.
- 2026-12-29 · buzaR4b5 · File names never show .gcode / .bgcode. The file list is titled "USB". Waiting screens say only what the printer does (Loading, Homing…); "Please wait" is for a wait without any text.
- 2026-12-29 · buzaR4b6 · Printing screen: the knob past the last / before the first button scrolls the file name (nothing hidden opens). The screensaver comes after 180 s, a turn of the knob postpones it, and it never comes after the print.
- 2026-12-29 · buzaR4b6 · Home tile `USB`, not Print; the filament tile carries the name of the loaded filament. `So far`, not Elapsed. 5 px between glyph and label on every button.
- 2026-12-29 · buzaR4b6 · Reading the stick faster must not cost safety: no new heap buffer, no bigger USB request than before, a failed read ends the picture and never blocks.
- 2026-12-30 · buzaR4b7 · Preheat never heats by itself (T20 as first written would have): the menu opens with the focus on the loaded filament, else on the first one.
- 2026-12-30 · buzaR4b7 · Stop dialog "Stop the print?". File names: name white, slicer data grey, only with at least two known pieces at the end. Back = the triangle of Print mirrored. Firmware Update links to the MK2.7 releases, never to Prusa MINI.
- 2026-12-30 · buzaR4b7 · A cold printer opens Home on Preheat, a warm one on USB.
- 2026-12-30 · buzaR4b8 · Two home screens, Classic (six tiles) and Modern (picture of the first file in the USB tile), switched in Settings → User interface. The owner decides later whether both stay.
- 2026-12-30 · buzaR4b8 · Modern home: gap 8, one radius for everything = 5 (the owner found 12 and 8 too big and wants the same as the rest); positions from his own picture; no stick = grey picture, no orange. Glyphs white with one orange part, all white on the focus.
- 2026-12-30 · buzaR4b8 · The big picture of the first file lives in the external flash (`/system/buza_thumb.qoi`), not in RAM (27 000 pixels do not fit). Written only when another file becomes the first one.
- 2026-12-30 · buzaR4b8 · One picture for Back / Return everywhere (`folder_up_16x16`, the triangle). "Device Hash In QR" is gone, its stored value is only kept as deprecated.
- 2026-12-30 · buzaR4b8 · Speed that matters is home and menus of an idle printer. Start-up and folders with hundreds of files are secondary, never at the cost of anything else.
- 2026-12-30 · buzaR4b10 · Row menu: Return is the first item (like every other menu), it opens while the knob is still held. Orange header with rounded top corners while a file is being moved. File menu says Properties (as Windows does), Preheat keeps Info. Both bubbles are equally wide, so the menu says "Sort by", the settings keep "Sort files by".
- 2026-12-30 · buzaR4b10 · A long file name stands 4 s at its beginning before it rolls: the important part is the beginning.
- 2026-12-30 · buzaR4b10 · Keyboard: keys 30 px high like the buttons of dialogs, smaller icons; it covered 60 % of the display for no reason.
- 2026-12-30 · buzaR4b10 · Home screens are called **Icons** and **Preview tile**, not Classic / Modern. The picture on Home is a centred crop and never leaves its tile.
- 2026-12-31 · next build · **"Back" everywhere, no "Return"** (owner): "Return" sounds like the Enter key, in a text editor nobody would know if it leaves or adds a line. Buttons say Back already.
- 2026-12-31 · next build · Preheat: "Show all" becomes "Other".
- 2026-12-31 · next build · A text rolls only when it does not fit. In Properties a long name takes two lines rather than roll.
- 2026-12-31 · next build · Cursor in a text: hold the knob on the keyboard = the knob moves the cursor, a click = back to the keys. In the text editor a hold in the cursor mode opens the menu (New line, moving over lines…). The editor itself comes after the small fixes.
- 2026-12-31 · next build · Moving a file: the menu in the target folder starts on "Move here", "Back" stays the first item. Who clicks there wants to move the file.
- 2026-12-31 · buzaR4b10 · Preview tile stays the default home screen (it is since b8).

## Bootloader (2.6.50 and landscape 2.6.51 run on a real printer since 2026-12-29)
- 2026-12-25 · Splash: ORIGINAL Helvetica Neue Roman 16 + BŮŽA MK2.7 Bold 26, glyph 3 ŠALINA → candidate 2.6.50 (data only).
- 2026-12-25 · Custom bootloader only via the opt-in build option `BUZA_BOOTLOADER_BIN` (off); first hardware test only with an SWD backup + ST-Link.
- 2026-12-29 · **The final buzaR4 bbf packs the landscape bootloader 2.6.51** (`BUZA_BOOTLOADER_BIN` on for that build). 2.6.52 (stock bootloader, other number) stays only in the alpha release as a fallback.
- 2026-12-29 · Bootloader: no warning about the missing Prusa signature, no own key. Any undamaged bbf flashes without a question; the damaged-file (SHA-256) warning and the appendix check stay.
- 2026-12-29 · Bootloader: text and buttons keep at least 8 px from the screen edges, the new-firmware text 16 px.

- 2026-12-30 · Bootloader builds may be written to the test board without asking each time (owner). Backup, ST-Link and reading back stay.

## Style and workflow
- 2026-12-31 · **Release and docs for people: only what is new, how to install it, what to watch out for, known bugs** (owner: no pile of AI slop). One place per fact, details go to HISTORY.md. The joke at the end stays.
- 2026-12-30 · **Texts for people are short and structured, newest on top, history at the bottom** (owner): root README, README of the version, `docs/README.md`, ZMENY.md, TESTING, release notes. Safety warnings stay visible. Only texts for agents may be long (`docs/agent`, `docs/research`); details that leave a short text go to [`HISTORY.md`](HISTORY.md).
- 2026-12-29 · **Milestone "vibecoded": the firmware code is written by AI since 9.2.0** (owner). 4.3.1–6.6.0 are written by hand. Look for AI mistakes from 9.2.0 on.
  Pepík Cajzl asked who wrote this code. Nobody put a hand up, only the PC fan spun faster.
- Typography: Helvetica only (drawings and logos Helvetica Neue), Arial and its clones banned, proportions never distorted. **Pictures of letters may be in git, the font files (.ttf, .otf) never** (owner, 2027-01-01).
- Language: docs, READMEs, code comments, commits and chat in English Brno hantec (ZMENY.md in Czech); code comments and
  commits roast Pepík Cajzl, one line next to a real explanation; no jokes in safety text.
- The owner reviews simulator screenshots; a printer bbf only after approval; printer tests (speed + whole UI) together at the end.
- Git: commit to `main`, no new branches; no push / release / PR merge without an explicit owner's order.
- 2026-12-25, done in buzaR4b5 · Big-thumbnail screensaver stays (auto, after inactivity), but the knob no longer opens it: that invisible knob position broke the rule that every control is visible. The owner on 2026-12-29: turning past the edge must not open anything; scrolling the file name there is wanted.
- 2026-12-30 · buzaR4b8 · One look of dialogs, the owner's pick: orange title, grey line, text below; buttons stay 30 px high (40 px tried in a drawing, refused). No icon beside the title.
- 2026-12-30 · buzaR4b8 · File menu = a bubble over the list with an arrow to the file (variant A2), opened by holding the knob. The list does not move. The ending of a file cannot be renamed. Delete asks "Delete file?" / "Delete folder?", with the focus on Back.
- 2026-12-30 · buzaR4b8 · Wording: "Filament already loaded. Load anyway?"; "G-code for another filament type."; "Print fan error": "Print fan not spinning. / Check for debris. / Inspect wiring.", the hotend fan the same way.
- 2026-12-30 · buzaR4b8 · Cog glyph: eight teeth narrowing to the tip, a gap at the top (teeth on the axes looked like the logo of a rock band). Joystick base with one pixel off the two bottom corners. Both picked by the owner (C, E).
- 2026-12-30 · buzaR4b9 · The same bubble in Preheat, all five items (owner's pick). It starts at x 116, so the names of the filaments stay visible. No new stored values, only `filament_order` and the visibility bits of Prusa.
- 2026-12-31 · buzaR4b11 · The way out is called **Back** everywhere and stands first. "Return" sounded like Enter on a keyboard (owner).
- 2026-12-31 · buzaR4b11 · A text scrolls only when it does not fit: first a smaller font, then two rows, then scrolling (owner).
- 2026-12-31 · buzaR4b11 · Every text is typed on the same screen. Holding the knob moves the cursor, a click goes back to the keys. In the editor a hold on a line opens its menu.
- 2026-12-31 · buzaR4b11 · The editor keeps only the changes in RAM and saves a copy next to the original, swapped at the end. So the size does not matter and a pulled stick cannot leave half a file under the old name. `.bgcode` has no Edit.
- 2026-12-31 · buzaR4b11 · A reset or a delete always asks, with the focus on the safe answer. Leaving a screen asks only after a real change.
- 2026-12-31 · buzaR4b11 · The filament row stays "Other" (owner), not "Show all".
- 2026-12-31 · buzaR4b12 · **Holding the knob = the Z axis** (owner): Move Z when nothing prints, Live adjust Z during a print, at any height. Rows with their own menu (files, filaments, lines) open that, texts move the cursor.
- 2026-12-31 · buzaR4b12 · A whole screen looks like the dialogs, too: orange title, grey line, content in the middle, a real button at the bottom. No "click to go back / cancel" texts (owner).
- 2026-12-31 · buzaR4b12 · Sort by is only in the menu of the folder (hold on Back): it sorts the folder, not the file (owner).
- 2026-12-31 · buzaR4b12 · COOLDOWN in Preheat stays in capitals (owner), the only exception from sentence case in menus.
- 2026-12-31 · buzaR4b13 · Editor: lines, then the cursor, then the keyboard with the lines around (owner's idea). No wrapping, a long line moves to the side.
- 2026-12-31 · buzaR4b13 · Undo takes back only the last change of one line, no history and no Redo (owner: "so that we don't get tangled").
- 2026-12-31 · buzaR4b13 · A crash of this firmware is nothing for Prusa: no reports@prusa3d.com, only a warning that the file may hold the Wi-Fi password (owner).
- 2026-12-31 · buzaR4b13 · The slicer's data in names are darker grey everywhere (owner: "visual smog"). One constant, `GuiDefaults::ColorSlicerData`.
- 2026-12-31 · buzaR4b13 · The Z probe is called PINDA in Sensor info (owner), the MK2.7 has a SuperPINDA, no M.I.N.D.A.
- 2027-01-01 · buzaR4b16 · What Connect and PrusaLink are told is a switch, MINI by default (owner). Before: Connect always a MINI.
- 2027-01-01 · buzaR4b16 · Screenshots are off by default, `BUZA_SCREENSHOT` (owner: nice, but not when the flash is full).
- 2027-01-01 · buzaR4b16 · Drying is started from Preheat and it is set, hidden and shown like a filament (owner; not a G-code on the stick). Its name is **Filament drying**, the speed of the print fan can be set, 1 to 24 hours. No homing, nothing moves.
- 2027-01-01 · buzaR4b16 · No row "Bed" in Control, no shorter Tune (owner).
- 2027-01-01 · buzaR4b16 · **Helvetica from now on in all builds** (owner), still to be read on the real display. Big letters are Helvetica fitted to pixels, the small ones our own: smooth, l with a foot of one pixel, the percent sign of the old monospaced font, exactly one black pixel between small letters, every letter must be told apart.
- 2027-01-01 · buzaR4b16 · What the README told people to set is the default of the firmware: hostname `buza-mk27`, G-code checks off, input shaper X MZV 50 Hz and Y MZV 39 Hz (owner). Who never changed them gets them with the update.
- 2027-01-01 · buzaR4b16 · New GUI follows [`../design/GUI_GUIDELINES.md`](../design/GUI_GUIDELINES.md): one definition of sizes, colours and words for everything (owner).
- 2027-01-01 · buzaR4b16 · Not now: Czech, Z motors always on, crash sensitivity in Tune, Sport mode as a button (owner).
- 2026-12-31 · buzaR4b15 · The greeting of the first start introduces the Original Buza MK2.7, not a Prusa MINI (owner's text). No "0 = lowest" in Bed level map, it is obvious (owner).
- 2026-12-31 · buzaR4b15 · Bed level map (owner's name) has three buttons Back · Rotate · Measure, no hold of the knob (owner). Words by the difference, limits 1, 2 and 4 mm: some printers have over 2 mm and are fine (owner).
- 2026-12-31 · buzaR4b15 · Wide-angle lens (C of four pictures) for the turned bed, hills by the variance, so 0.4 mm does not look like 4 mm (owner). From the front with numbers the old lens.
- 2026-12-31 · buzaR4b15 · The measured bed turns once, its front always looks to the user; the picture comes back without a delay and without a flash. If the board does not manage it, back to the simpler version (owner).
- 2026-12-31 · buzaR4b15 · At the start of a print the measured bed stands in the place of the picture: small, at an angle, without numbers; the variance is in the status line (owner). It has its own switch.
- 2026-12-31 · buzaR4b15 · Extra functions can be left out by an option of CMake, everything is ON by default (owner). Which and how much: FEATURES.md.
- 2026-12-31 · buzaR4b15 · The QR code of PrusaLink holds the password (owner's choice), the phone signs in by itself.
- 2026-12-31 · buzaR4b15 · Bed level map is an extra item in Control, Mesh bed leveling stays as it was (owner). 3D "like Connect", our colours blue – grey – orange, 0 = the lowest point, 7×7 points, no turns of the screws, the points come up while measuring (all owner).
- 2026-12-31 · buzaR4b15 · Holding the knob: who has the focus first, then the Z axis, always at once and never after the release (owner: "consistent everywhere").
- 2026-12-31 · buzaR4b14 · USB tile on Home: the picture up to the edges, a 2 px orange frame only with the focus (owner's pick B of three). All its corners 5 px like everything else.
- 2026-12-31 · buzaR4b12 · Big blocks of heap only with `new (std::nothrow)` and with 12 kB left for the network. Everybody else gets a redscreen when the heap is empty.

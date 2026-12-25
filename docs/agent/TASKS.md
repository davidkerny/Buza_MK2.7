# TASKS – open items only. `id · status · what · done-means`

Status: todo / doing / blocked(why) / review(owner). Delete a line when it is done (the result goes to ZMENY.md / DECISIONS.md).

- T08 · blocked(printer test) · test buzaR4b2 on the printer: menus snappy, no left-overs of the previous screen, whole GUI v2, photos · owner's OK
- T11 · todo · release buzaR4 (2 bbf R-200/R-400, README, patches/rot90 refreshed, ZMENY) · ONLY on the owners' order, after T08
- T12 · todo · speed: home (351 kB) and pre-print (743 kB) still fill the whole screen first · measured bytes before/after, pixel-identical shots
- T13 · todo · optional, measure first: QOI alpha-255 fast path, QOI double buffering · numbers in GUI_v2.md
- T15 · todo · red error screens: big gap between the description and the bottom "More details" lines · sim/printer shot approved
- T16 · todo · v2 review of the screens not yet checked: wizard/selftest frames, network/Connect dialogs, `dialog_numeric_input` · sim shots looked at
- T17 · blocked(owner decision) · bootloader: own signing key vs disabling the signature check; then the first 2.6.50 test with SWD backup + ST-Link
- T18 · todo · next release · printing screen: knob past the last button (right) / first button (left) takes over the file-name window and scrolls it by hand; 2 s after the last knob step the name rolls back to its start (or the end, whichever way the auto-roll left it) and the normal routine (4 s hold, roll) resumes · DECIDED (owner): drop the progress-thumbnail screen and its invisible virtual knob item (breaks the design rule: every control must be visible), remove its code + resources to save flash · sim shots + flash cost (expect a few hundred B)
- T19 · todo · next release · pre-print right column: `Print time / 32m 6s / Material / PETG / 3.0 g` – drop the "Used" label (grams belong to Material), whole column one row lower so it sits vertically centred · sim shot approved
- T09 · todo · low priority · port the G26 run-time size fix to 8.0.3

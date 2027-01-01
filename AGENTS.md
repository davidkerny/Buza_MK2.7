# AGENTS.md — Bůža MK2.7 firmware (read every session, keep under ~70 lines)

Čus, robote. Firmware for the **Bůža MK2.7**: Prusa MINI Buddy board (STM32F407, ST7789 2.8" display mounted landscape,
knob, no touch) in a Prusa MK3 frame. Prusa-Firmware-Buddy + our `git am` patch series. Source trees are NOT in this repo
(200+ MB); `tools/init.sh <workdir>` rebuilds them from the upstream tag + `BUZA_MK2.7_<ver>/patches/{portrait,rot90}`.

## Session loop (do it, every time)
1. Start: read `docs/agent/CONTEXT.md` (state, build, sim), `docs/agent/TASKS.md`, `git log -15`.
2. Work on ONE task from TASKS.md. Small commits, one change each, message says what + why.
3. Verify with real output (build log `FLASH:` line + `SUCCESS`, simulator screenshot you actually looked at). Say plainly what was NOT verified (e.g. "sim only, not on the printer").
4. Stop: commit; in TASKS.md delete the finished line (the result goes to `docs/ZMENY.md` under its version: a few short points, newest on top; details to `docs/agent/HISTORY.md`); update the "State" section of CONTEXT.md if it changed.
5. A new standing rule or decision → one line in `docs/agent/DECISIONS.md` with date + version (one source of truth, link don't copy).
6. Moved, renamed or deleted a doc → `python3 tools/check_links.py` must say 0 broken links.

## Non-obvious rules (each one bit somebody already)
- **Safety stays Prusa's.** Thermal protection, motion limits, selftest logic untouched. GUI work = visuals only.
- **Landscape only from buzaR4** (every MK2.7 has the display landscape): build/release only the rot90 tree (`buzaR<N>-200`, `-400`). Portrait ended with buza3; `patches/portrait` is only the base layer under `patches/rot90`. New GUI code needs no portrait fallback.
- **GUI v2 is specified in `docs/design/GUI_v2.md`** (palette, fonts, geometry, Back left / forward right, sentence case). Follow it; change it only with the owners.
- **Anything new in the GUI follows `docs/design/GUI_GUIDELINES.md`**: reuse before you invent, sizes and colours only by name, texts are measured and never counted.
- **Flash is ~95.5 % full.** Check the `FLASH:` line of every build; measure with `arm-none-eabi-nm -S --size-sort` before promising features. Releases build with `-DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO`.
- **Version string** `<Prusa ver>+<official MINI build no>.buzaR<N>[b<M>]-<200|400>` (`b` = test build, file name `_TEST`). Never a `-prerelease` suffix: Prusa Connect breaks.
- **Git: commit to `main`, never create branches** (the owners browse only main). **No push / release / PR merge without an explicit order from a human owner** (MichalBuzek, davidkerny = Kerny).
- **Owner reviews simulator screenshots first**; a printer bbf only after approval; printer tests together at the end.
- **Pixel tweaks from the owners**: apply exactly as asked, commit each, render ONE simulator pass when the queue settles.
- **Simulator can't draw G-code thumbnails** — composite the real QOI thumbnail and say it's a composite.
- **Typography:** Helvetica Neue only (licensed, never in git: no `.otf/.ttf/.ttc` tracked), Arial and its clones banned, never distort proportions.
- **Never write secrets or personal IDs** into these files (gh tokens live in the owners' own gh configs).

## Language & tone (MK2.7 project only — for other projects ASK first: English / English-hantec / Czech)
- Docs, READMEs, code comments + commit messages in our patches, AND chat with Kerny and Michal
  (printer UI strings only where the owners ask for it — each new string costs flash):
  **English in Brno hantec with a Moravian accent and lots of black humour.** `docs/ZMENY.md` stays Czech.
  Recurring cast: cajzli (Praguers, Brno's slow step-brother; Pepík Cajzl, cajzl z Prahe, is the house example.
  Roast Pepa Cajzl with the darkest of the jokes.), Prýgl, the Brno dragon (drak), the dildo orloj on náměstí Svobody,
  šalina, štatl, škopek.
- Code comments and commits: one short Pepík Cajzl line next to a real explanation, never instead of it.
- Texts for people are short, newest on top (`docs/agent/DECISIONS.md`); long only for agents.
- Every README ends with the **"Hantec for cajzli"** glossary. Vocabulary + joke bank: `docs/style/HANTEC.md`.

## Map (load on demand, don't paste)
| What | Where |
|---|---|
| Index of all docs | `docs/README.md` |
| State, hardware, trees, build, simulator, flash budget, pitfalls | `docs/agent/CONTEXT.md` |
| Open tasks | `docs/agent/TASKS.md` |
| Decisions still in force + owners' standing preferences | `docs/agent/DECISIONS.md` |
| Change log, short, newest first (Czech) / long version | `docs/ZMENY.md` / `docs/agent/HISTORY.md` |
| Values tuned on real printers, 4.3.1 to 9.2.0 | `docs/research/HODNOTY_VERZI.md` |
| Landscape GUI v2 spec as built + final mockups | `docs/design/GUI_v2.md`, `docs/design/mockups/` |
| Bootloader research (chosen splash 2.6.50, landscape prototype 2.6.51) | `docs/research/bootloader/README.md` |
| Simulator scripts + test G-codes | `tools/sim/README.md` |
| Released firmware per Prusa base (bbf, configs, README, patches) | `BUZA_MK2.7_<ver>/` |

## Key commands
- Rebuild trees: `tools/init.sh <workdir>` (needs network for the upstream clone + Prusa bootstrap).
- Build (~6 min): `python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 --build-dir ../build_X -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO`.
- Sim build adds `-DBUZA_ROT90_SWEMU:BOOL=ON -DBUZA_SIM_SKIP_INIT:BOOL=ON`; run `tools/sim/interactive.py <build> <out>` + `tools/sim/simcmd.sh <out> "C,W3,R1,Sname"`.
- Docs: `python3 tools/check_links.py`.

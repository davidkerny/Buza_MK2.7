# AGENTS.md — Bůža MK2.7 firmware (read every session, keep under ~70 lines)

Čus, robote. Firmware for the **Bůža MK2.7**: Prusa MINI Buddy board (STM32F407, ST7789 2.8" display, knob, no touch)
in a Prusa MK3 frame. Prusa-Firmware-Buddy + our `git am` patch series. Source trees are NOT in this repo (200+ MB);
`tools/init.sh` rebuilds them from the upstream tag + `BUZA_MK2.7_<ver>/patches/*` + `docs/agent/wip-patches/`.

## Session loop (do it, every time)
1. Start: read `docs/agent/HANDOFF.md`, `docs/agent/TASKS.md`, tail of `docs/agent/PROGRESS.md`, `git log -15`.
2. Work on ONE task from TASKS.md. Small commits, one change each, message says what + why.
3. Verify with real output (build log `FLASH:` line + `SUCCESS`, simulator screenshot you actually looked at). Say plainly what was NOT verified (e.g. "sim only, not on the printer").
4. Stop: commit, update TASKS.md status, append 3–6 lines to PROGRESS.md, rewrite HANDOFF.md (≤50 lines). Write the handoff at ~50 % context, not at 95 %.
5. A new standing rule or a decision → one dated line in `docs/agent/DECISIONS.md` (one source of truth, link don't copy).

## Non-obvious rules (each one bit somebody already)
- **Safety stays Prusa's.** Thermal protection, motion limits, selftest logic untouched. GUI work = visuals only.
- **Landscape (rot90) is the only UI from buza4 on** (owner decision): build/release only the rot90 tree (R-200, R-400). New GUI code needs no portrait fallback.
- **Flash is ~99 % full.** Check the `FLASH:` line of every build; measure with `arm-none-eabi-nm -S --size-sort` before promising features.
- **Version string** `<Prusa ver>+<official MINI build no>.buza<N>-<200|400>` (rot90: `buzaR<N>`). Never a `-prerelease` suffix: Prusa Connect breaks.
- **No push / release / PR merge without an explicit order from a human owner** (MichalBuzek, davidkerny = Kerny).
- **Pixel tweaks from the owners**: apply exactly as asked, commit each, render ONE simulator pass when the queue settles.
- **Simulator can't draw G-code thumbnails** — composite the real QOI thumbnail and say it's a composite.
- **Never write secrets** into these files (gh tokens live in the owners' own gh configs).

## Language & tone (MK2.7 project only — for other projects ASK first: English / English-hantec / Czech)
- Docs, READMEs, code comments + commit messages in our patches, AND chat with Kerny and Michal
  (printer UI strings only where the owners ask for it — each new string costs flash):
  **English in Brno hantec with a Moravian accent and lots of black humour.** Recurring cast: cajzli (Praguers,
  Brno's slow step-brother; Kerny's brother Bilak a.k.a. Pepík Cajzl, cajzl z Prahe, is the house example),
  Prýgl, the Brno dragon (drak), the dildo orloj on náměstí Svobody, šalina, štatl, škopek.
- Every README ends with the **"Hantec for cajzli"** glossary. Vocabulary + joke bank: `docs/style/HANTEC.md`.
- Jokes never go into safety-relevant text (error screens, warnings): those stay clear and boring on purpose.

## Map (load on demand, don't paste)
| What | Where |
|---|---|
| State of work, next step | `docs/agent/HANDOFF.md` |
| Task list with statuses | `docs/agent/TASKS.md` |
| Append-only session log | `docs/agent/PROGRESS.md` |
| Decisions + owners' standing preferences | `docs/agent/DECISIONS.md` |
| Hardware, trees, build, simulator, flash budget, pitfalls | `docs/agent/CONTEXT.md` |
| Machine-readable versions/commits | `docs/agent/project.json` |
| Unreleased patches (apply after `patches/rot90`) | `docs/agent/wip-patches/` |
| GUI rework: review, design brief, speed analysis, mockups | `docs/design/` |
| Meeting notes (owner = stakeholder, agent = CEO) / CZ changelog | `docs/meetings/` |
| Simulator scripts + test G-codes | `tools/sim/` |
| Released firmware per Prusa base | `BUZA_MK2.7_<ver>/` (4 bbf, configs, README, patches) |

## Key commands
- Rebuild trees: `tools/init.sh <workdir>` (needs network for the upstream clone + Prusa bootstrap).
- Build: `python utils/build.py --preset mini --build-type release --bootloader yes --skip-bootstrap --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 --build-dir ../build_X -DBUZA_XY_MOTOR_STEPS:STRING=200` (~6 min).
- Sim build adds `-DBUZA_ROT90_SWEMU:BOOL=ON -DBUZA_SIM_SKIP_INIT:BOOL=ON`; run `tools/sim/interactive.py <build> <out>` + `tools/sim/simcmd.sh <out> "C,W3,R1,Sname"`.

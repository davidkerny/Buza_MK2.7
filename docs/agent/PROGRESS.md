# PROGRESS — append-only, newest at the bottom. 3–6 lines per session. Don't edit old entries.

## 2026-11..12 (before this log existed, summarised)
- 8.0.3 buza1–3 released; port to 9.2.0 (+17496); buza3/buzaR3 released 2026-12 (`fw-9.2.0-buza3`), Kerny PR #5 merged.
- rot90 landscape GUI built on the simulator, tested on Kerny's printer (buzaR3-200 prints fine).

## 2026-12-23/24 · Hermes (Claude) · GUI polish round + rework prep
- Pixel tweaks committed on rot90 (header, printing % / times, warning dialog indent, remaining time small+white). Sim shots sent.
- UI review written (`docs/design/UI_REVIEW_rot90.md`). Kerny: fonts yes, header yes, footer 4/row → mockups, green items out, red screens stay, icons stay, PIL mockup was ugly → research PrusaSlicer 3.0 style first.
- rot90: Font::special → 7x13 (a18b928f), header "BUZA MK2.7" only (bb298367). Branch footer-mockup: BUZA_FOOTER=2x3|2x4|1x4 (4e2196a5, a0059717, a4ea4e91).
- Measured: sim build with 2 fonts + DEVELOPMENT_ITEMS off = 94.77 % flash (was 99.7 %). Sim check: no green items, Experimental menu still there.
- Repo got AGENTS.md / CLAUDE.md / docs/agent / tools/init.sh / tools/sim; private skills repo `davidkerny/agent-skills` created.
- NOT verified: anything on real hardware since buzaR3.

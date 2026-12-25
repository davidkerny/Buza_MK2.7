# Zápisy z porad – Buza MK2.7 firmware

## Porada 22. 12. 2026 – test 9.2.0 buzaR2
**Účastníci:** stakeholder (zadavatel), CEO vývoje (Hermes – odpovídá za výsledek)

### Výsledek testu na tiskárně
- 9.2.0 funguje dobře, boot logo BŮŽA se zobrazuje. ✅
- **Konfigurovatelné délky os nefungují.** Zkrácení osy Y nezabránilo tomu, že po konci tisku podložka vyjede dopředu až na doraz a párkrát přeskočí krok. Délka se má nastavovat pro každou tiskárnu zvlášť. ❌

### Úkoly
| # | Úkol | Strom | Stav |
|---|------|-------|------|
| 1 | Délky os: najít, proč zkrácená Y nebrání nárazu podložky po konci tisku, opravit a ověřit v simulátoru | fw_9.2.0 (+ rebase rot90) | rozpracováno |
| 2 | PRINTING screen: stavové texty (Waiting for hotend …) nejmenším písmem | rot90 | rozpracováno |
| 3 | Footer (teploty atd.) nejmenším písmem, řádek o 3 px níž | rot90 | rozpracováno |
| 4 | Progress bar a název objektu o 3 px níž (teď je to nahňácané nahoru) | rot90 | rozpracováno |
| 5 | Popisky Printing time / Remaining time v jedné rovině; mezera popisek→čas o 3 px menší | rot90 | rozpracováno |
| 6 | Remaining time odsadit, aby text končil ve stejném bodě jako progress bar | rot90 | rozpracováno |
| 7 | „Heating disabled for 30m…“ se nevejde na obrazovku – zalomit/zmenšit | rot90 | rozpracováno |
| 8 | Červené chybové obrazovky: pryč QR kód a „Scan me“ | rot90 | rozpracováno |
| 9 | Obrazovka s náhledem, progress barem a procenty: ověřit, že se během tisku zobrazuje, a zpřístupnit ji otočením knobu jako další virtuální tlačítko za posledním tlačítkem | rot90 | rozpracováno |
| 10 | Dokumentace firmwaru anglicky v brněnském hantecu, s kameňáky a brněnskými reáliemi | repo README | rozpracováno |
| 11 | Merge a aktualizace repozitářů na účtu davidkerny (přihlášení schvaluje stakeholder přes GitHub device login) | GitHub | čeká na schválení přihlášení |

### Rozhodnutí
- GUI úpravy jen ve verzi na šířku (rot90): mění se jen vzhled. Pohyby, teploty a bezpečnostní kontroly zůstávají jako u Prusy.
- Nová verze dostane označení buza3/buzaR3 (9.2.0). Před vydáním proběhne ověření v simulátoru, pak test na tiskárně u stakeholdera.

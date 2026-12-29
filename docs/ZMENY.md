# Bůža MK2.7 – změny firmwaru, verze po verzi

Od nejstarší verze po nejnovější. U každé verze: co se změnilo, stav testu a rozhodnutí, která tehdy padla a pořád platí.
Patche proti čistému Prusa firmwaru: `BUZA_MK2.7_<verze>/patches/` (`portrait/` = základ, `rot90/` = displej na šířku nad ním).

**Od buzaR4 se pro MK2.7 staví jen verze na šířku (`buzaR…`)** – všechny MK2.7 mají displej namontovaný na šířku.
Poslední verze na výšku (`buza…`) jsou 8.0.3 buza3 a 9.2.0 buza3.

Označení verzí: `9.2.0+17496.buzaR4b2-200`
- `9.2.0+17496` = oficiální verze Prusy a číslo buildu MINI (Prusa Connect se dívá jen na tuhle část; nikdy žádný `-suffix`),
- `buzaR` = displej na šířku 320×240 (`buza` = na výšku, jen do buza3), číslo = naše pořadí od 1 pro každou základní verzi Prusy,
  `b<M>` = testovací build (beta),
- `-200` / `-400` = X/Y motory 1,8° / 0,9°.

---

## 6.4.2 – oprava pomalého Cancel
- Příčina: `HOMING_FEEDRATE_INVERTED_Z` je v 6.4.2 v mm/min, v configu bylo `30 // mm/s` → Z jelo při Cancel/Stop, pauze
  a výměně filamentu 0,5 mm/s. Teď `(20 * 60)` = 20 mm/s.
- Rychlosti a zrychlení jako MK3.5 (max. feedrate X/Y 200, accel {1250, 1250, 400, 4000}, default accel 1250, jerk X/Y 8, Z 2).
- 200/400krokové motory: CMake `BUZA_XY_MOTOR_STEPS` → 100 / 200 kroků/mm; X/Y kroky vždy z buildu, ne z uložené konfigurace.

## 8.0.2 – nová základní verze (jen zkompilováno, netestováno)
- Přeneseno z 6.4.2: rozměry 248×212×210, směry (X, Z obráceně), X home na min, PINDA offset, MBL 21×21, PID, kroky
  (E 133, Z 400), Z proud 450 mA, rychlosti MK3.5, park/load pozice, load/unload pro direct drive, max. teplota 305 / 125 °C.
- Prusa část configu přesunula do kódu (max. teplota v `tools_buddy.cpp`, rychlosti a ramming load/unload, selftest X pro home na min).
- Rozhodnutí: verze pro Connect = oficiální číslo Prusy + build MINI (vlastní označení Connect přepne do read-only).
- Rozhodnutí: bezpečnost (teplotní ochrany, limity pohybu, selftest) zůstává Prusy; Kernyho „selftest vždy passed“ a ±20 mm tolerance se nepřebírá.
- Rozhodnutí: limity pohybu podle MK3.5; 400kroková verze má nižší limity pro všechny pohyby firmwaru. Crash detection výchozí vypnutá.
- Pozor: návrat z 8.x na 6.4.2 může smazat nastavení (konfigurace se migruje jen dopředu).

## 8.0.3 (Prusa v8.0.3+17111)
- Prusa: opravy lwIP a pádu při skenu Wi-Fi.
- Z Kernyho 6.6.0: ikony hlavního menu, oranžové logo, Experimental menu (Nastavení → Hardware: kroky/směry/proudy X Y Z E,
  Z délka), `ALLOW_MISSING_OTP` (bez BSOD na prázdném OTP).
- **Ignore Calibration** (Nastavení → Hardware, výchozí vypnuto): žádný průvodce kalibrací ani „Please complete Calibrations“.
- Home screen: „BUZA MK2.7 …“ místo „PRUSA MINI …“.
- Pozor: uložené X/Y kroky přebijí build → po flashi 400krokové verze „Reset steps“.
- Na šířku (experimentální): problikávání vyřešeno přes ST-Link – MADCTL 0xA0 (knob vpravo) vrací F0/F8/E8, kontrola resetu
  přijímá E0/F0/F8 jako Prusa; skutečné zaseknutí displeje = plný reset jako u Prusy. Sensor Info už neusekává názvy.
- **buza1 / buzaR1:** schéma označení verzí, vycentrované přesýpací hodiny, širší název souboru.
- **buza2 / buzaR2:** G-cody pro MK3.5 jdou tisknout (rozhodnutí: kompatibilní, pro Connect zůstává MINI).
- **buza3 / buzaR3 – VYDÁNO (`fw-8.0.3-buza3`):** X-axis length / Y-axis length v Experimental menu (±20 mm od 248/212),
  ověřeno v simulátoru (gdb). Poslední vydání 8.0.3.

---

## 9.2.0 (Prusa v9.2.0+17496)
- Všech 10 Bůža + 15 rot90 commitů přeneseno (`git am -3`); Experimental a Ignore Calibration zůstávají v Nastavení → Hardware.
- Z Prusy pro MINI: menu Printer Functions (Nastavení i Tune), rychlejší Connect a start plain G-codu před koncem stahování,
  PrusaLink upload, Wi-Fi na nejsilnější AP, bezpečnostní opravy, pauza u vršku Z už neujede níž, Z se nebrousí o doraz,
  bez zamrznutí displeje po startu, M92 se při homingu neresetuje. Jas displeje ne pro MINI.

### buza1 / buzaR1 – první build, netestováno

### buza2 / buzaR2 – testovací, NEVYDÁNO
- X/Y-axis length 100–600 mm = velikost tiskárny: dojezd, homing, síť 21×21 přes celou plochu, dosah sondy, oblast tisku,
  parkování, výpadek proudu, selftest X/Y, Move Axis, kalibrace první vrstvy (G26 se přizpůsobí, vyžaduje X ≥ 100).
- Oprava: pohyb za 248/212 mm se dřív tiše zahodil (`position_is_reachable` brala pevnou velikost).
- buzaR2: logo BŮŽA MK2.7 na úvodní obrazovce. Ověřeno v simulátoru (gdb, uloženo 400/300).

**Porada 22. 12. – test buzaR2 na tiskárně:** 9.2.0 funguje, boot logo ✅; „délka osy Y nefunguje“ ❌ → chyba ve FW není:
- Y-axis length je maximální **souřadnice** (ne délka pojezdu); parkování ze sliceru `G1 X241 Y201` se změní jen při délce < 201.
- Postup: Control → Move Axis, Y po 1 mm dopředu až k nárazu, délku nastavit o 2–3 mm méně, uložit přes **Yes**.
- Lepší: v end G-codu místo `G1 X241 Y201` dát `G27 W0` (FW parkuje 10 mm od nastavených konců). Občasný náraz = spíš nepřesné homování Y.
- Rozhodnutí: GUI úpravy jen ve verzi na šířku a jen vzhled; pohyby, teploty a bezpečnostní kontroly zůstávají Prusy.
- Rozhodnutí: na chybových obrazovkách a varováních žádné QR kódy ani „Scan me“; červené obrazovky jinak beze změny.

### buza3 / buzaR3 – VYDÁNO (`fw-9.2.0-buza3`), buzaR3-200 otestováno na tiskárně
- Úkoly z porady: stavové texty a footer nejmenším písmem, Printing/Remaining time v jedné rovině, „Heating disabled…“
  se vejde, červené obrazovky a varování bez QR, obrazovka s náhledem knobem za posledním tlačítkem, docs anglicky v hantecu.
- Na šířku: footer 36 px, varování o řádek níž a o znak zleva, časy blíž popiskům, „Messages“ místo zkratky.
- **buza3 je poslední verze na výšku.**

### Rozhodnutí 24. 12. (po buzaR3) – platí pro buzaR4 a dál
- **Jen displej na šířku.** Všechny MK2.7 mají displej na šířku, proto se od buzaR4 vydávají jen 2 soubory (`buzaR<N>-200/-400`)
  – displej na výšku má už jen Pepík Cajzl, protože si tiskárnu postavil na bok;
  verze na výšku se nestaví (UI by se ladilo dvakrát). `patches/portrait` zůstává jen jako základ pod `patches/rot90`.
- Nový vzhled **GUI v2** (klid PrusaSliceru 3.0, barvy Prusy): černé pozadí, bílé písmo, oranžová #F8651B pro výběr,
  šedé #3A3A3A dlaždice a tlačítka, žádná modrá (panel MINI neukáže tmavé polotóny). Specifikace: [`design/GUI_v2.md`](design/GUI_v2.md).
- Back / Cancel / No vždy vlevo, akce dopředu vpravo; bezpečná výchozí volba zůstává Prusy.
- Dvě velikosti písma (11×18 a 7×13), 9×16 vypuštěno (−12 kB). Vydání bez `DEVELOPMENT_ITEMS` jako oficiální Prusa (−32 kB, Experimental zůstává).
- Typografie: jen Helvetica Neue (licencovaná, nikdy v gitu), Arial a klony zakázané, proporce písma se nemění.
- Postup: majitel schvaluje screenshoty ze simulátoru, bbf až po schválení; testy na tiskárně (rychlost i celé UI) najednou na konci.

### buzaR4 – VELKÁ PŘESTAVBA GUI (major GUI overhaul)
Ne vylepšení, ale nové GUI: každá obrazovka na šířku má nové rozložení, tlačítka, ikony, footer a rychlejší překreslování.
Testovací buildy b1 a b2 níže, vydání buzaR4 po testu na tiskárně. Pepík Cajzl tomu říká „nový skin“, stejně jako
říká šalině „tramvaj“ a myslí si, že je to totéž.

#### buzaR4b1 – testovací build, GUI v2, jen simulátor (flash 95,47 %)
- **Home:** 2×3 dlaždice 96×80 kreslené v kódu, ikony 48×48; nahoře jen „BUZA MK2.7“ (verze v Info → Version info).
- **Printing:** náhled 136×124 vlevo (nejlepší QOI z G-codu; bez náhledu koule, kostka nebo B podle názvu souboru),
  název souboru bílým 11×18 bez přípony (4 s stojí, pak roluje), oranžový stav, %, tenký oranžový pruh, Elapsed / Remaining,
  tlačítka 96×40 ikona + text (Tune, Pause, Stop / Resume / Again, Home, Ready), po Stop zbývající čas „-“.
- **Pre-print:** název souboru v hlavičce, náhled 220×124, Print time / Material / Used, Back vlevo, Print vpravo.
- **Seznam souborů:** náhledy 16×16 – hned zástupný obrázek, skutečné se dočtou postupně.
- **Footer:** jeden řádek, 4 položky: tryska a podložka napevno, dvě volitelné (výchozí filament, rychlost).
- **Menu a dialogy:** oranžový pruh s bílým písmem, hlavičky i položky normálními písmeny („Load filament“), zkratky zůstávají;
  Stop se ptá „Do you really want to stop the print?“; „Sort files by“; chybové obrazovky ukazují MK2.7 místo MINI.

#### buzaR4b2 – testovací build, -200 BĚŽÍ NA TISKÁRNĚ, podrobný test ještě čeká (flash 95,50 %)
- **Rychlejší menu:** každý pixel se při otevření menu posílá jednou (dřív až 3×): 580–620 kB → 190–250 kB na displej,
  ~224 → ~83 ms při 21 MHz SPI; krok knobem 73 → 41 kB, posun seznamu 217 → 121 kB. Vzhled pixel po pixelu stejný.
- Překreslování každých 20 ms místo 40 ms.
- Volba `BUZA_BOOTLOADER_BIN` (vlastní bootloader v bbf) – v buildech **vypnutá**, bootloader zůstává Prusa 2.6.0.
- **29. 12.:** buzaR4b2-200 běží na skutečné tiskárně, i s bootloaderem BŮŽA 2.6.50. Verze -400 zatím jen simulátor.
  Před dalšími pokusy udělaná záloha přes SWD: [`backup_buddy_swd_2026-12-29`](../BUZA_MK2.7_9.2.0/backup_buddy_swd_2026-12-29/README.md); FW v čipu je bajt po bajtu shodný s bbf.
- Na tiskárně zkontrolovat: menu svižná, vypadají jako v R4b1, nezůstávají zbytky předchozí obrazovky.

#### buzaR4 – vydání po testu buzaR4b2 na tiskárně (zatím není)

---

## Bootloader – výzkum 25. 12., 2.6.50 a 2.6.51 na tiskárně od 29. 12.
Podrobně v [`research/bootloader/`](research/bootloader/README.md).
- Bootloader MINI 2.6.0 celý rozebraný (311 funkcí, výpis, emulátor obrazovek). Logo = 5 obrázků 119×28 v datech.
- Rozhodnutí: logo ORIGINAL (Helvetica Neue Roman 16 px) + **BŮŽA MK2.7** (Helvetica Neue Bold 26 px), místo „i3 MK4“ ŠALINA
  → kandidát **2.6.50** (jen data + CRC).
- Na šířku: prototyp **2.6.51** (změna kódu, v emulátoru OK) – první test jen se zálohou přes SWD a ST-Linkem.
- Firmware nový bootloader nainstaluje z bbf (jen vyšší verze); podpis Prusy jen varuje (IGNORE).
- **29. 12.: 2.6.50 funguje na skutečné tiskárně.** Nahrál se z `…_BL2.6.50-BUZA_ALPHA.bbf` běžným postupem, bez ST-Linku.
- **29. 12.: 2.6.51 na šířku funguje na skutečné tiskárně.** Nahraný přes ST-Link jen do sektorů 1–4, zpětné čtení shodné;
  obrazovky i chybové hlášky na šířku, FW naskočí. 2.6.52 (cesta zpět) na tiskárně zatím nebyl.
- **29. 12.:** před tím sektory 1–4 na skutečné desce = Prusa 2.6.0, ale preboot (sektor 0) se od staženého souboru liší v 213 bajtech.
  FW ho u bootloaderu 2.x nepřepisuje, takže kontrola hashe platí jen pro sektory 1–4.
- Otevřené: vlastní klíč pro podepisování vs. vypnutí kontroly podpisu.

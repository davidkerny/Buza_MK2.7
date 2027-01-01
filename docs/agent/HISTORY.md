# HISTORY – the long texts, for agents

The detailed change log and the README of 9.2.0 as they were on 2026-12-30, before the texts for people got short. Order here: oldest first.
Nothing is shortened. New details about a build go to the end of part 1, the short points to [`../ZMENY.md`](../ZMENY.md) (newest on top).
Versions 4.3.1, 5.1.2 and 6.6.0 are not here: [`../research/HODNOTY_VERZI.md`](../research/HODNOTY_VERZI.md). Pepík Cajzl waits for the film.

Correction to part 2: "thermal protection stays exactly Prusa's" holds for the code, not for the limits (HODNOTY_VERZI.md, Temperatures).

## Part 1: change log (Czech)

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

### 6.4.2 – oprava pomalého Cancel
- Příčina: `HOMING_FEEDRATE_INVERTED_Z` je v 6.4.2 v mm/min, v configu bylo `30 // mm/s` → Z jelo při Cancel/Stop, pauze
  a výměně filamentu 0,5 mm/s. Teď `(20 * 60)` = 20 mm/s.
- Rychlosti a zrychlení jako MK3.5 (max. feedrate X/Y 200, accel {1250, 1250, 400, 4000}, default accel 1250, jerk X/Y 8, Z 2).
- 200/400krokové motory: CMake `BUZA_XY_MOTOR_STEPS` → 100 / 200 kroků/mm; X/Y kroky vždy z buildu, ne z uložené konfigurace.

### 8.0.2 – nová základní verze (jen zkompilováno, netestováno)
- Přeneseno z 6.4.2: rozměry 248×212×210, směry (X, Z obráceně), X home na min, PINDA offset, MBL 21×21, PID, kroky
  (E 133, Z 400), Z proud 450 mA, rychlosti MK3.5, park/load pozice, load/unload pro direct drive, max. teplota 305 / 125 °C.
- Prusa část configu přesunula do kódu (max. teplota v `tools_buddy.cpp`, rychlosti a ramming load/unload, selftest X pro home na min).
- Rozhodnutí: verze pro Connect = oficiální číslo Prusy + build MINI (vlastní označení Connect přepne do read-only).
- Rozhodnutí: bezpečnost (teplotní ochrany, limity pohybu, selftest) zůstává Prusy; Kernyho „selftest vždy passed“ a ±20 mm tolerance se nepřebírá.
- Rozhodnutí: limity pohybu podle MK3.5; 400kroková verze má nižší limity pro všechny pohyby firmwaru. Crash detection výchozí vypnutá.
- Pozor: návrat z 8.x na 6.4.2 může smazat nastavení (konfigurace se migruje jen dopředu).

### 8.0.3 (Prusa v8.0.3+17111)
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

### 9.2.0 (Prusa v9.2.0+17496)
- Všech 10 Bůža + 15 rot90 commitů přeneseno (`git am -3`); Experimental a Ignore Calibration zůstávají v Nastavení → Hardware.
- Z Prusy pro MINI: menu Printer Functions (Nastavení i Tune), rychlejší Connect a start plain G-codu před koncem stahování,
  PrusaLink upload, Wi-Fi na nejsilnější AP, bezpečnostní opravy, pauza u vršku Z už neujede níž, Z se nebrousí o doraz,
  bez zamrznutí displeje po startu, M92 se při homingu neresetuje. Jas displeje ne pro MINI.

#### buza1 / buzaR1 – první build, netestováno

#### buza2 / buzaR2 – testovací, NEVYDÁNO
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

#### buza3 / buzaR3 – VYDÁNO (`fw-9.2.0-buza3`), buzaR3-200 otestováno na tiskárně
- Úkoly z porady: stavové texty a footer nejmenším písmem, Printing/Remaining time v jedné rovině, „Heating disabled…“
  se vejde, červené obrazovky a varování bez QR, obrazovka s náhledem knobem za posledním tlačítkem, docs anglicky v hantecu.
- Na šířku: footer 36 px, varování o řádek níž a o znak zleva, časy blíž popiskům, „Messages“ místo zkratky.
- **buza3 je poslední verze na výšku.**

#### Rozhodnutí 24. 12. (po buzaR3) – platí pro buzaR4 a dál
- **Jen displej na šířku.** Všechny MK2.7 mají displej na šířku, proto se od buzaR4 vydávají jen 2 soubory (`buzaR<N>-200/-400`)
  – displej na výšku má už jen Pepík Cajzl, protože si tiskárnu postavil na bok;
  verze na výšku se nestaví (UI by se ladilo dvakrát). `patches/portrait` zůstává jen jako základ pod `patches/rot90`.
- Nový vzhled **GUI v2** (klid PrusaSliceru 3.0, barvy Prusy): černé pozadí, bílé písmo, oranžová #F8651B pro výběr,
  šedé #3A3A3A dlaždice a tlačítka, žádná modrá (panel MINI neukáže tmavé polotóny). Specifikace: [`design/GUI_v2.md`](../design/GUI_v2.md).
- Back / Cancel / No vždy vlevo, akce dopředu vpravo; bezpečná výchozí volba zůstává Prusy.
- Dvě velikosti písma (11×18 a 7×13), 9×16 vypuštěno (−12 kB). Vydání bez `DEVELOPMENT_ITEMS` jako oficiální Prusa (−32 kB, Experimental zůstává).
- Typografie: jen Helvetica Neue (licencovaná, nikdy v gitu), Arial a klony zakázané, proporce písma se nemění.
- Postup: majitel schvaluje screenshoty ze simulátoru, bbf až po schválení; testy na tiskárně (rychlost i celé UI) najednou na konci.

#### buzaR4 – VELKÁ PŘESTAVBA GUI (major GUI overhaul)
Ne vylepšení, ale nové GUI: každá obrazovka na šířku má nové rozložení, tlačítka, ikony, footer a rychlejší překreslování.
Testovací buildy b1 a b2 níže, vydání buzaR4 po testu na tiskárně. Pepík Cajzl tomu říká „nový skin“, stejně jako
říká šalině „tramvaj“ a myslí si, že je to totéž.

##### buzaR4b1 – testovací build, GUI v2, jen simulátor (flash 95,47 %)
- **Home:** 2×3 dlaždice 96×80 kreslené v kódu, ikony 48×48; nahoře jen „BUZA MK2.7“ (verze v Info → Version info).
- **Printing:** náhled 136×124 vlevo (nejlepší QOI z G-codu; bez náhledu koule, kostka nebo B podle názvu souboru),
  název souboru bílým 11×18 bez přípony (4 s stojí, pak roluje), oranžový stav, %, tenký oranžový pruh, Elapsed / Remaining,
  tlačítka 96×40 ikona + text (Tune, Pause, Stop / Resume / Again, Home, Ready), po Stop zbývající čas „-“.
- **Pre-print:** název souboru v hlavičce, náhled 220×124, Print time / Material / Used, Back vlevo, Print vpravo.
- **Seznam souborů:** náhledy 16×16 – hned zástupný obrázek, skutečné se dočtou postupně.
- **Footer:** jeden řádek, 4 položky: tryska a podložka napevno, dvě volitelné (výchozí filament, rychlost).
- **Menu a dialogy:** oranžový pruh s bílým písmem, hlavičky i položky normálními písmeny („Load filament“), zkratky zůstávají;
  Stop se ptá „Do you really want to stop the print?“; „Sort files by“; chybové obrazovky ukazují MK2.7 místo MINI.

##### buzaR4b2 – testovací build, -200 BĚŽÍ NA TISKÁRNĚ, podrobný test ještě čeká (flash 95,50 %)
- **Rychlejší menu:** každý pixel se při otevření menu posílá jednou (dřív až 3×): 580–620 kB → 190–250 kB na displej,
  ~224 → ~83 ms při 21 MHz SPI; krok knobem 73 → 41 kB, posun seznamu 217 → 121 kB. Vzhled pixel po pixelu stejný.
- Překreslování každých 20 ms místo 40 ms.
- Volba `BUZA_BOOTLOADER_BIN` (vlastní bootloader v bbf) – v buildech **vypnutá**, bootloader zůstává Prusa 2.6.0.
- **29. 12.:** buzaR4b2-200 běží na skutečné tiskárně, i s bootloaderem BŮŽA 2.6.50. Verze -400 zatím jen simulátor.
  Před dalšími pokusy udělaná záloha přes SWD: [`backup_buddy_swd_2026-12-29`](../../BUZA_MK2.7_9.2.0/backup_buddy_swd_2026-12-29/README.md); FW v čipu je bajt po bajtu shodný s bbf.
- Na tiskárně zkontrolovat: menu svižná, vypadají jako v R4b1, nezůstávají zbytky předchozí obrazovky.

##### buzaR4b3 – testovací build, -200 BĚŽÍ NA TISKÁRNĚ (flash 95,63 %)
- **Náhledy v seznamu souborů se čtou na pozadí.** Dřív na každý obrázek čekal knob: změřeno přes ST-Link 23–232 ms
  na soubor (medián 35 ms). Teď je čte pracant s nižší prioritou a při rolování zbytek zahodí.
- **Keš na 11 náhledů**, vydrží i zavření seznamu; soubor se čte znovu, jen když se změní.
- **Zobrazí se i větší náhledy 16×16.** Limit 512 B zahodil 54 z 72 čtení, proto většina řádků měla jen zástupný obrázek.
- **Zmizela bílá čárka nad náhledem** – hlavička obrázku se kreslila jako pixely.
- **Posuvník napravo** v seznamu souborů a v každým menu, co se nevejde na obrazovku (4 px, stříbrný).
- **Menu Filament se otevře na „Change Filament“**, když je zavedený filament.
- **Klávesnice ukazuje všechny znaky na klávese** („pqrs“, „wxyz“, „()[]“), dřív se čtvrtý uřízl. Psát šel vždycky.
- Paměť: náhledy leží v dosud volné CCM RAM (98,94 %), hlavní RAM 70,95 %.
- Pepík Cajzl si pro každý obrázek pořád chodí do sklepa osobně.
- **29. 12. na tiskárně (majitel):** nahrálo se z flešky bez jediné otázky (bootloader 2.6.51, třetí sestavení). Náhledy naskakují,
  bílá čárka je pryč, posuvník i klávesnice fungují. **Kreslení je podle něj ještě rychlejší než v b2** – to je dojem, ne měření.
- Zbývá: změřit „po“ přes ST-Link, potvrdit Change Filament.

##### buzaR4b4 – testovací build, -200 BĚŽÍ NA TISKÁRNĚ (flash 95,68 %)
- **Náhledy prvních 6 souborů se čtou už na úvodní obrazovce**, vteřinu po jejím otevření nebo po zasunutí flešky. Nikdy při tisku.
  Dlaždice Print mezitím ukazuje „USB“.
- **Zástupné obrázky (koule, krychle, B) na vybraném řádku nezbělají**, chovají se jako skutečné náhledy.
- **Zaoblené rohy náhledů** před tiskem i při tisku, stejné jako u tlačítek. Posuvník má konce zaoblené o 1 px.
- **Obrazovka před tiskem:** „Time“ místo „Print time“, váha filamentu patří pod Material, popisek „Used“ je pryč.
  Texty vpravo jsou níž, zhruba na střed náhledu.
- Paměť: CCM RAM 99,41 %, hlavní RAM 70,88 %. Keš má 9 náhledů (dřív 11), místo dostal seznam souborů načtený dopředu.
- Pepík Cajzl začne hledat brýle, až když mu přinesou jídelní lístek.
- **29. 12. na tiskárně (majitel):** zaoblené kraje náhledů fungují, zaoblený posuvník taky, náhledy v seznamu jsou vidět hned
  po otevření a „je to rychlý jak debil“. Dojem, ne měření.

##### buzaR4b5 – testovací build, -200 BĚŽÍ NA SAMOTNÉ DESCE S DISPLEJEM (flash 95,76 %)
- **G-code se otevře hned po kliknutí:** název, popisky a šedá tlačítka, pak údaje a oranžové Print, náhled až nakonec.
  Dřív se čekalo na přečtení hlavičky, na naplnění tiskové paměti i na náhled, a na displeji mezitím svítilo „Please wait“.
- Tisková paměť se plní až za otevřenou obrazovkou. Kdo zmáčkne Print dřív, než je plná, chvilku vidí šedá tlačítka a tisk pak
  sám pokračuje. První pohyb začíná vždycky až s plnou pamětí, stejně jako u Prusy.
- **Obrázky v hlavičce se přeskakují.** Dřív se dvakrát četly písmenko po písmenku: 611 → 99 kB u souboru se všemi náhledy
  z profilu MINI (počítáno modelem na PC, ne změřeno na tiskárně).
- **Knob za tlačítkem Home už neotvírá velký náhled.** Ten se ukazuje jen sám po chvíli tisku.
- **Čekací obrazovka** ukazuje jen to, na co se čeká („Loading“, „Downloading“, „Homing“), s hodinami uprostřed. „Please wait“
  zůstalo jen tam, kde žádný jiný text není.
- **Seznam souborů má v hlavičce „USB“** místo „Projects“.
- **Přípony .gcode a .bgcode se nikde neukazují** – v seznamu, před tiskem ani při tisku. Když jsou na flešce oba typy
  se stejným jménem, vypadají v seznamu stejně.
- Pepík Cajzl si přípony čte nahlas, aby věděl, že drží správnou flešku.
- **29. 12. na desce (majitel):** obrazovka před tiskem je hned, v hlavičce je „USB“, menu Filament se otevře na „Change Filament“.
  Rozbít se mu to nepovedlo. Náhled mu pořád přišel pomalý → b6.

##### buzaR4b6 – testovací build, -200 BĚŽÍ NA SAMOTNÉ DESCE S DISPLEJEM, test ještě čeká (flash 95,85 %)
- **Velký náhled se čte úsporněji:** hlavička se projde jednou místo dvakrát, fleška dostává jeden požadavek na 1024 B místo dvou
  po 512 B, text obrázku se dekóduje po kusech. O kolik je to rychlejší, zatím nikdo nezměřil.
- **„Loading...“ v rámečku**, než náhled přijde. Když data vypadnou v půlce, zbytek rámečku zčerná.
- **Knob při tisku roluje názvem souboru:** doprava za posledním tlačítkem, doleva před prvním. Za 2 s se název vrátí na začátek.
- **Spořič při tisku až po 3 minutách** (dřív 30 s, nastavení v Settings → User Interface; uložená hodnota zůstává). Otočení
  knobem ho odloží. Po dotištění už se neukáže.
- **Úvodní obrazovka:** dlaždice „USB“ místo „Print“; „Filament“ se jmenuje podle zavedeného filamentu (PETG).
- „So far“ místo „Elapsed“. Ikonky na tlačítkách jsou 5 px od textu (dřív 3), domeček o 1 px výš.
- Dialog zavádění: volný řádek mezi procenty a „Push the filament into…“.
- Pepík Cajzl točil knobem tak dlouho, až přečetl název příštího tisku.
- **29. 12.:** nahrál se z flešky, firmware v čipu je bajt po bajtu shodný se sestavením (přečteno přes ST-Link).
- Zbývá: majitelovo potvrzení a build -400. Všechny buzaR4 zatím běžely jen na samotné desce s displejem, takže před vydáním je potřeba
  skutečný tisk na celé tiskárně.

##### buzaR4 – vydání po testu na tiskárně (zatím není), v bbf bude bootloader 2.6.51

---

### Bootloader – výzkum 25. 12., 2.6.50 a 2.6.51 na tiskárně od 29. 12.
Podrobně v [`research/bootloader/`](../research/bootloader/README.md).
- Bootloader MINI 2.6.0 celý rozebraný (311 funkcí, výpis, emulátor obrazovek). Logo = 5 obrázků 119×28 v datech.
- Rozhodnutí: logo ORIGINAL (Helvetica Neue Roman 16 px) + **BŮŽA MK2.7** (Helvetica Neue Bold 26 px), místo „i3 MK4“ ŠALINA
  → kandidát **2.6.50** (jen data + CRC).
- Na šířku: prototyp **2.6.51** (změna kódu, v emulátoru OK) – první test jen se zálohou přes SWD a ST-Linkem.
- Firmware nový bootloader nainstaluje z bbf (jen vyšší verze); podpis Prusy jen varuje (IGNORE).
- **29. 12.: 2.6.50 funguje na skutečné tiskárně.** Nahrál se z `…_BL2.6.50-BUZA_ALPHA.bbf` běžným postupem, bez ST-Linku.
- **29. 12.: 2.6.51 na šířku funguje na skutečné tiskárně.** Nahraný přes ST-Link jen do sektorů 1–4, zpětné čtení shodné;
  obrazovky i chybové hlášky na šířku, FW naskočí. 2.6.52 byl jen záloha (původní bootloader s jiným číslem), netestuje se.
- **29. 12.:** před tím sektory 1–4 na skutečné desce = Prusa 2.6.0, ale preboot (sektor 0) se od staženého souboru liší v 213 bajtech.
  FW ho u bootloaderu 2.x nepřepisuje, takže kontrola hashe platí jen pro sektory 1–4.
- **29. 12.: druhé sestavení 2.6.51 – logo a pruh přesně tam, kde je kreslí firmware**, takže po startu nic neposkočí. V emulátoru
  32/32 kontrol OK, liší se jen odstíny. **V desce od 29. 12.** (ST-Link, sektory 1–4, zpětné čtení
  shodné) a majitel potvrdil, že logo i pruh při předání firmwaru sedí. Kdo už má první 2.6.51, dostane ho jen přes ST-Link (stejné číslo).
- **Do příštího vydání:** bootloader 2.6.51 (třetí sestavení) už nehlásí `Firmware signature verification failed!` u každého našeho bbf.
  Rozhodnutí majitele: kontrola podpisu pryč, žádný vlastní klíč. Každý nepoškozený bbf se nahraje bez ptaní, i cizí;
  varování na poškozený soubor (SHA-256) zůstává. Emulátor 36/36. V tiskárně od 29. 12. 2026 (ST-Link);
  **buzaR4b3 se s ním nahrál z flešky bez otázky**. Poškozený soubor na tiskárně zatím nikdo nezkusil.
- **29. 12.: čtvrté sestavení 2.6.51 – okraje.** Tlačítka už neleží na spodní hraně (8 px volných) a text nezačíná úplně nahoře
  (chyby 8 px, obrazovka FLASH / SKIP 16 px). Emulátor 36/36. V tiskárně od 29. 12. večer
  (ST-Link, zpětné čtení shodné, firmware naskočil), na displeji ještě nepotvrzeno.
- **29. 12.: páté sestavení 2.6.51 – celá šířka a celý název bbf** místo `BUZA_M...`; hlášky 12606, 12607 a 12614 už nekončí v půlce.
  V desce od 29. 12. večer (ST-Link, zpětné čtení shodné), majitel: píše přes celou obrazovku.
  Při nahrávání buzaR4b6 z flešky ukázal celý název souboru (majitel).

### Bootloader, šesté sestavení 2.6.51 (30. 12., i na desce)

Mezery mezi hláškou, verzí a názvem souboru: [`LANDSCAPE.md`](../research/bootloader/LANDSCAPE.md) §13.

### buzaR4b7 (30. 12., patche 0085–0089, flash 879720 B = 95,99 %, RAM 70,89 %, CCM 99,41 %)
Všechno změřené na holé desce přes ST-Link, fleška majitele.
- **Start.** b6: displej ožil po 7,4 s, úvodní obrazovka 13,5 s od zapnutí. Brzdily: čekání 5 ms na každý bajt EEPROM ST25DV64K, PHY Ethernetu bez kabelu a 3 s čekání
  na terminál. b7: displej 0,9 s, obrazovka 5,0 s (z toho bootloader 2,4 s). Čekání na terminál je 1 s.
- **Pre-print.** Před otevřením se četla celá hlavička souboru kvůli CRC (~370 ms), složka se prohledávala 8× po 14 sektorech a každá hlavička bloku brala 3–4 sektory.
  Teď: prefetch bez požadavku soubor jen zavře, FatFs hledá od místa posledního nálezu (`FF_USE_DIR_HINT`), menší čtecí buffer. Hotovo i s náhledem za 300–320 ms (b6 ~1300).
- **Kreslení.** Rám maže jen místo, které jeho děti nechají volné (`flags.paints_whole_rect`, `window_frame_t::fill_around_children()`); nahradilo to tři výjimky.
  Pozor: rám s vlastním `unconditionalDraw()`, který nekreslí pozadí, musí příznak shodit (`WindowScale` v Live adjust Z, bez toho prosvítalo menu).
- „Loading...“ v náhledu až po 300 ms čekání.
- **Obrázky.** `QoiGenerator.cmake` nesledoval PNG, takže posunutý domeček z b6 v bbf nebyl. Teď závisí na všech PNG. Posun 1 px dělá kód, domeček má původní obrázek.
- Reakce knobu 1–34 ms, seznam 80–187 ms, Back 111–218 ms.
- Neověřeno: stav „Ready“, text o ventilátoru, jiné flešky, Ethernet s kabelem, build `-400`, skutečný tisk, instalace bootloaderu z bbf.

### buzaR4b11 (31. 12., patche 0095–0105, flash 902080 B = 98,43 %, RAM 70,79 %, CCM 99,41 %)

**Editor G-kódu** (`screen_gcode_editor.*`, `buza_gcode_text.*`, `buza_gcode_commands.*`)
- Podržet knob na složce nebo na Back → New G-code, New folder. Podržet na `.gcode` → Edit. `.bgcode` je zabalený, Edit nemá.
- Otevře se na prvním příkazu, náhledy a poznámky ze sliceru přeskočí (hledá v prvních 256 kB). Klik = úprava řádku na klávesnici pro G-code, nejvýš 128 znaků.
  Podržet = New line, Insert command (18 hotových, třeba „Warm up bed 10 min“), Delete, Go to start, Go to end, Save. Neuložené změny = `*` v hlavičce.
- V RAM jsou jen změny, takže nezáleží na velikosti. Uložení píše kopii vedle a na konci ji prohodí, ukazuje procenta, klik ho zruší a původní soubor zůstane.
- Soubor jde i zkopírovat (Move or copy → Copy here); ve stejné složce se zeptá na nový název.
- ⚠ Ručně psaný G-code jede bez limitů ze sliceru. „Move“ potřebuje nejdřív Home.

**Zadávání textu** (`dialog_text_input.*`, `window_edited_text.*`): všude stejná obrazovka, kurzor, zakázané znaky na klávesách chybí, dlouhý text se zmenší a zalomí.

**Menu**
- Všude Back. Experimental se ptá jen po změně. Resety a mazání se ptají, výchozí je bezpečná odpověď.
- Podržet v Settings = posun Z jako v ostatních menu (dřív Experimental). Vybraný plát má ✓. Message history je i v Info.
- Hotový tisk ukáže 100 %, i když G-code nemá M73. Cooldown v Move funguje, i když hřeje jen podložka.
- Stejné názvy na řádku i v nadpisu, „G-code“ se píše jedním způsobem.
- Nové texty nejsou přeložené, v jiném jazyce než angličtině zůstanou anglicky.

**Experimental:** Filament sensor MINI / MK3S (obrácená logika, čte se jednou při startu), Homing sensitivity X/Y, Crash sensitivity X/Y, Crash period X/Y a jejich reset.
Nepodařený homing se teď hlásí jako nepodařený homing, ne jako náraz.

**Chyba z téhle noci, v b10 není:** otočení doleva z první klávesy dalo focus na text a klik tam lítal mezi textem a dialogem donekonečna, GUI stálo.
Focus teď berou jen klávesy a rám nevrací klik tomu, kdo ho právě odmítl (`window_frame.cpp`).

**Vyzkoušeno na desce** (tiché sestavení, fotky displeje): práce s textem 90 testů, 5153 úprav a 308 uložení s porovnáním proti počítači, 84 schválně nepovedených uložení;
náhodné klikání v editoru asi 640 kroků (`opice.py`, seed 1, 2, 3) bez zamrznutí; kopie 9,3 MB a její zrušení; tisk ručně psaného G-kódu bez topení a motorů; senzor filamentu 9 z 9; zásobník displeje nejméně 1,9 kB volných.
**Nevyzkoušeno:** skutečný tisk, topení z editoru, prahy a homing na celé tiskárně, skutečný senzor z MK3S, vytažená fleška v editoru, plná paměť editoru, `-400`, bootloader z tohohle bbf.

**buzaR4b11, for a human:** 1. New G-code → Insert command → Save → open it again. 2. Edit an old `.gcode`, leave without saving, then with saving. 3. Copy here and cancel it.
4. Pull the stick out while the editor is open. 5. Rename in the middle of a name with the cursor. 6. Experimental: change something and back, it must not ask. 7. Sound. 8. On a whole printer: homing, crash, a real print.
Pepík Cajzl edited his G-code with a pen on the display. It printed exactly what he drew: nothing, 40 minutes late.

### buzaR4b12 (31. 12., patche 0106–0110, flash 901544 B = 98,37 %, RAM 70,76 %)

**Chyba v b11: kopírování souboru shodilo desku** („Out of heap memory“, `heap.cpp:43`). Kopie chtěla 16 kB najednou. Po startu je netknutých 18,7 kB haldy
a Connect si při připojování vezme dalších 11 kB. `new (std::nothrow)` nepomohl: libstdc++ ho pošle do obyčejného `malloc` a ten při nedostatku skončí červenou obrazovkou.
- `heap.cpp`: nothrow `new` jde přes `malloc_fallible`, takže opravdu vrátí null. Nikdo jiný než náš kód ho nepoužívá.
- `buza_gcode_text.cpp`: blok nejvýš 8 kB a 12 kB musí zůstat ostatním. Kopie 9,3 MB trvá 31 s místo 27 s, během ní zbývá 18 kB.
- Stejný postup (tisk, pak kopie), který předtím spadl, prošel. Haldu měří `halda.py`.

**Obrazovky ve stylu dialogů** (`buza_titled_screen.hpp`, `buza_saving_dialog.hpp`): Saving to USB (přesýpačky, procenta vpravo, Abort), Move Z axis, Live adjust Z, Message history („No messages yet“ šedě, Back).
**Podržet knob = osa Z** (`guimain.cpp`): netiskne se → Move Z, tiskne se → Live adjust Z v každé výšce (dřív jen do 1 mm), bublina nebo dialog → nic navíc.
Menu pod Tune (Info, Network…) dřív podržením otevřela Move Z uprostřed tisku.
**Drobnosti:** Sort by je jen v menu složky (podržet na Back). Footer ukazuje i Nozzle a Bed, šedě. COOLDOWN v Preheat zase velkými. Po Insert command stojí kurzor na posledním vloženém řádku.

**Vyzkoušeno na desce:** všechny změněné obrazovky, Abort při kopii, podržení v Settings → Hardware, na hotovém tisku, při tisku čekacího G-kódu a v Tune; 254 náhodných kroků v editoru (seed 4); zásobník displeje nejméně 2,3 kB volných.
**Nevyzkoušeno:** okno ukládání crash dumpu (bez procent a bez tlačítka), Live adjust Z při skutečném tisku a všechno, co chybělo u b11.

### buzaR4b13 (31. 12., patche 0111–, flash 905592 B = 98,81 %, RAM 71,24 %)

**Editor (T68, nápad majitele):** řádky → klik = kurzor v řádku → klik = klávesnice pod řádky. Okolní řádky zůstanou vidět, upravovaný je nejvýš čtvrtý.
- `EditedText` = text s kurzorem bez okna; kreslí ho `WindowEditedText` (dialogy) a `BuzaEditedLine` (řádek editoru, dlouhý se posouvá po 16 znacích).
- `DialogTextInput::exec_keys()` = jen klávesy. Zrušení nahradil Enter: rozdělí řádek. Backspace na začátku řádku ho spojí s předchozím. ✓ = hotovo.
- Podržet: v řádcích a u kurzoru menu, na klávesnici nejdřív kurzor, podruhé menu.
- Menu má v záhlaví „Line 12 of 38“. Do 64 kB se řádky počítají hned, dál je tam procento souboru.
- Go to: Start, End, Line number (v nadpisu je počet řádků), First command, Next layer, Find text, Find next, 25/50/75 %. Dlouhé čtení ukáže okno s procenty a Abort.
- Undo v menu: jeden krok, jen změna jednoho řádku, po uložení nic. `BuzaGcodeText` si nechá seznam kousků z doby před změnou (asi 400 B RAM). Guma na klávesnici je vlastní krok.
- Hlavička „Edit: *jméno“, `*` = změněno.

**Pád při New line** (našel majitel na rozpracovaném sestavení, MemManage v `_vsnprintf`): `"%.*s"` čte i text dlouhý 0 a prázdný `std::string_view` má adresu 0. b12 ji nemá.
Texty ze `string_view` proto skládat přes `copy()`, ne přes `snprintf`. Každý pád se hlásí jako `interrupts_common.cpp:11`, skutečné místo řekne až `pad.py`.

**Soubory:** Properties mají Type (G-code / Binary G-code), složky mají Properties taky (počet složek a souborů, změněno). Údaje ze sliceru jsou zase šedě (b12 je na druhém řádku měla bíle)
a všude tmavší, `GuiDefaults::ColorSlicerData`. Dlouhý název bez údajů ze sliceru má oba řádky stejně velké (50 až 76 znaků mělo jeden malý a druhý velký).
**Obrazovky:** Version info a Firmware update stojí na `BuzaTitledScreen` (`buza_info_screens.*`), Back je dole. Soubory Prusy pro ostatní tiskárny jsou zase původní.
**Texty o pádu:** neposílají k Prusovi, jen varují, že v souboru může být heslo k Wi-Fi.
**Drobnosti:** Live adjust Z má kresbu uprostřed (seděla o 30 px vlevo). Sensor info píše PINDA. Položky bubliny, které vedou do dalšího seznamu, mají vpravo šipku.

**Chyba při zkoušení:** robot po nahrání nepočkal na start, klikal naslepo a trefil Factory reset → Fix Common Misconfigurations. Zapnul se senzor filamentu a High-flow. High-flow je zpátky, senzor zůstal na přání majitele zapnutý. `flash_fw.py` teď na start čeká, `nastaveni.py` porovná nastavení s výpisem pádu.

**Vyzkoušeno na desce:** tichá sestavení bez ikonky Enter, po zkouškách editoru a knobu se už měnilo jen písmo v Properties: 80 náhodných zkoušek editoru proti vzoru v Pythonu (4 550 úprav, 253 uložení, 39 schválně nepovedených), 318 náhodných kroků knobu bez zamrznutí, soubor 9,3 MB, pád a dotaz na uložení výpisu, Properties názvů s 25 až 95 znaky. Majitel zkoušel editor, kopírování a přejmenování.
**Nevyzkoušeno:** instalace z bbf včetně ikonky Enter, vytažení flešky v editoru a všechno, co chybělo u b12.

### buzaR4b14 – BETA `fw-9.2.0-buzaR4b14-beta2` (31. 12., patch 0120, flash 905672 B = 98,82 %, RAM 71,24 %)
Vydaná na pokyn majitele. Proti b13 jen dlaždice USB na úvodní obrazovce, varianta B ze studie tří vzhledů.
- Náhled 144×118 místo 132×112, dělicí čára zůstala (y 152). Rámeček 2 px je oranžový jen při focusu, jinak černý jako obrazovka.
- Všechny rohy 5 px: rámeček, náhled i tlačítko. Bez focusu má tlačítko zaoblené i horní rohy, stojí samo jako ostatní dlaždice.
- Roh menšího obrázku, než je místo, se při focusu nekreslí oranžově.
- **Vyzkoušeno na desce** (tiché sestavení bez ikonky Enter): focus na USB, Preheat, filamentu a Settings, náhled, zástupný obrázek, druhý vzhled Icons.
- **Nevyzkoušeno:** „No USB“ v novém vzhledu a všechno, co u b13.

### buzaR4b15 (31. 12., patche 0121–0136, flash 912792 B = 99.60 %, volných 3688 B, RAM 71,34 %)
**Bed level map (T73)**, Control pod Mesh bed leveling, které zůstalo beze změny. Tři tlačítka Back · Rotate · Measure; po Rotate točí knob podložkou po 10° a dole je jen Back. Measure se zeptá a pustí `start_mesh_bed_leveling()`, totéž co položka v menu.
- `buza_bed_heights.hpp`: 49 výšek v µm, jak je sonda změřila (99 B RAM), píše `probe_major_points()`, maže jen `invalidate()`, tedy začátek nového měření přes `G29`, ať ho spustí tisk nebo menu. `reset()` je mazat nesmí: volá ho konec tisku (`print_area.reset_bounding_rect()`) a v Bed level map by pak nic nebylo (patch 0136, otázka majitele). Mřížka Marlinu se nehodí: je v ní Bed level correction a po tisku domyšlené body. `range()` = nejnižší, nejvyšší, rozdíl a slovo k němu (hranice 1, 2 a 4 mm od majitele: MK2.5 mívá přes 2 mm a tiskne).
- `BuzaBedView`: jen kreslení, bez oken. 17 × 17 vrcholů po 4 B (krajní prstenec = zem, takže boky jsou obyčejná políčka), trojúhelníky od nejvzdálenějších, po 3 řádcích v bufferu displeje. Měřítko i střed jsou konstanty pro dva pohledy (`Look`), žádné hledání za běhu; pro jiné ohnisko, sklon nebo výšku je spočítá `C:\buza\robot\ohnisko.py`. Otočená podložka má kameru 2,2 poloměru daleko (vybral majitel ze čtyř), zepředu 4,9, jinak by se slila čísla. Výška kopců roste s rozdílem do 4 mm. Políčka se kreslí z obou konců směrem ke kameře, jinak skrytý bok přemaloval okraj. Výška vrcholu mezi body = jejich průměr.
- `BuzaPrintPicture`: tatáž podložka pod úhlem a bez čísel v okně náhledu při tisku. Po posledním bodu se jednou otočí z pravého předního rohu do levého, 2° za 0,1 s, předek pořád k uživateli. Snímek 1,7 milionu instrukcí, na desce odhad 25–35 ms, neměřeno. Kdyby to drhlo, stačí vrátit patch 0134. Objeví se s prvním bodem a zmizí, když extruder popojede o 0,5 mm (`G92 E0` se nepočítá). Před tiskem se měří jen body pod tiskem, u malé věci 3 × 3, zbytek podložky je šedý.
- Náhled tisknutého souboru (patch 0133): 5 s po začátku tisku ho úloha na pozadí zkopíruje do `/system/buza_print.qoi` ve vnější flash, první soubor v seznamu už tam svůj má. `BuzaPrintedThumb` ho pak kreslí bez čtení flešky: po měření, po Tune i po dialogu. Platí jen pro číslo tisku, pro které vznikl. Menší náhled a náhradní obrázek už okno napřed nezamažou načerno.
- Hláška „Variance 0.59mm Flat“ na stavovém řádku = `ui.status_printf_P()`, zůstane i v Messages. Přebije ji první další hláška, třeba ohřev.
- První verze měla 6,2 kB, tahle 5.9 kB i s tiskem. Snímek stojí 3 miliony instrukcí (zepředu s čísly 5,3) a nejvýš 38 ms na SPI.

**Vypínače:** `-DBUZA_…=OFF`, v kódu `#include <option/buza_….h>` a `#if BUZA_…()`, stejně jako `HAS_…` u Prusy. Kolik která funkce bere: [`FEATURES.md`](FEATURES.md).
**QR kód PrusaLinku:** knihovna na QR ve firmwaru zůstala kvůli Connectu, takže stál 16 B. `http://maker:heslo@adresa/`, bez sítě to řekne slovy.
**Držení knobu (T72):** `HOLD` nese `gui_event::HoldEvent`; kdo má vlastní menu, přijme ho, jinak hned běží výchozí akce obrazovky. Puštění už nedělá nic. Screenshot (podržet a otočit doleva) proto z menu vyfotí Move Z.
**Editor (T71):** `count_ahead()` počítá řádky po 8 kB v každé smyčce GUI, po změně textu pokračuje. Po ní dopočítá číslo řádku pod kurzorem.
**Drobnosti:** jména složek a G-kódů stejně dlouhá jako u Rename (T70). `spool_16x16` jako cívka na úvodní obrazovce. Pryč schovaná QR okna varování a „[um]“ u korekce. Dialogy s Pepou (uvítání, selftesty, Happy printing) měly přes tlačítka černý pruh a text nakřivo, bylo tak od první verze na šířku; našel to arch všech obrazovek z emulátoru. Uvítání říká Original Buza MK2.7 (text majitele). Místo chobotnice u tisku po USB kabelu visí brněnský drak s hlavou jak z Gimpu (nápad majitele). Hlava je nakreslená, fotka skutečného člověka tam schválně není.

**Vyzkoušeno v emulátoru Cortex-M4** (Unicorn, `C:\buza\robot`), přesně ten kód, který je v bbf:
- **Celé GUI** (`firmware.py`): hotový firmware bez RTOS a Marlinu, displej se skládá z příkazů na SPI. Hlavní zkouška: co obrazovka překreslí po kouskách, musí vypadat stejně, jako když se nakreslí celá. Bed level map, měření bod po bodu a tisk 27 kontrol, průvodci 4, výšky po tisku 3, otočení a návrat náhledu 247 (žádný pixel se nepřekreslí dvakrát, žádné čtení z flešky), dál 49 obrazovek při otáčení knobem: 43 v pořádku, v Tune se jen točí ikonka načítání, 5 bez Marlinu, sítě nebo průvodce vyzkoušet nejde (Preheat, Network status, Welcome, STS Wizard, Printer type changed).
- Po souborech (`emu.py`): náhodné podložky včetně extrémních, editor 34 zkoušek proti vzoru (1 718 úprav), držení knobu 8 z 8, QR 40 z 40 přečtených zpátky.
- Našlo to čtyři chyby v rozdělaném kódu, všechny opravené: vlna mezi body pod oknem, slovo Front mimo okno, slitá čísla v malém okně a nesmyslné výšky u nezměřené podložky.
**Nevyzkoušeno:** nic z toho na desce ani na displeji. Rychlost, zásobník, přihlášení telefonem, skutečné měření a znaménko výšek.

### buzaR4b16 (1. 1. 2027, beta 16 na zkoušku `fw-9.2.0-buzaR4b16-beta16`, patche 0137–0156, flash 900840 B = 98,29 %, RAM 93756 B, CCM 65360 B)
Jen emulátor, na desce ani na tiskárně neběžela. Písmo Buza Sans (velká jako Helvetica, malá vlastní) a pět položek v patičce viz ZMENY.

**Opravená chyba od Prusy (Message history, `src/guiapi/src/term.cpp`):** `term_clear()` mazala mapu změněných znaků napevno 40 bajty: `memset(pt->buff + pt->size, 0xff, 40 /*(pt->size + 15) >> 4*/)`. Mapa má 1 bit na znak, tedy `(cols * rows + 7) / 8` B. U Prusy na výšku (20 × 13 = 260 znaků, 33 B) se psalo **7 B za konec bufferu**, u nás na šířku (28 × 9, 32 B) 8 B. Správný vzorec tam je, jen zakomentovaný: `(size + 15) >> 4` = `ceil(znaky / 8)`. Dnes to nic nerozbije jen díky pořadí: `term_clear()` volá jen `term_init()` v konstruktoru `window_term_t` a položky obrazovky za bufferem (`last_message_id` u Prusy, `no_messages` u nás) se vytvoří až po něm a poškozené bajty přepíšou. Stačilo by přehodit položky ve třídě nebo volat `term_clear()` později (třeba tlačítko Clear) a přepsala by se cizí paměť. Opraveno na `(pt->cols * pt->rows + 7) / 8`.
**Message history jinak než ostatní:** `window_term` je starý terminál Prusy s mřížkou pevných buněk, každý znak kreslil do vlastního čtverečku. S proporcionálním písmem se široká písmena uřízla nebo slila. Teď skládá změněný řádek do textu a kreslí ho `render_text_align()`, stejnou funkcí jako zbytek GUI (zásada v GUI_GUIDELINES: všechen text přes `render_text` / `measure_text`). Buffer terminálu zůstal (znak + atribut + bit změny), počet sloupců je pořád 28.
**Sušení a síť:** Preheat, a tedy i sušení, hlásí `printer_state.cpp` Connectu i PrusaLinku jako `Busy` (`ClientFSM::Preheat` → `busy_state`), ne Printing. Po síti tedy nikdo nespustí tisk, ale v Connectu to nevypadá jako tisk: žádný průběh ani zbývající čas, jen teploty. Prusa to má stejně u obyčejného Preheatu (FIXME BFW-3893 v kódu).
**Preheat:** výchozí `visible_preset_filament_types` jen pro MINI = PLA, PETG, ASA, PC, ABS, FLEX; PVB, HIPS, PP, PA, PVA, BVOH pod Other. Kdo filamenty nikdy neschovával, dostane to i s aktualizací (výchozí hodnota se neukládá). Custom: `StoreItem<bool, false> buza_custom_filament_visible` (hash „Buza Custom Filament Visible“), skrývá se podržením knobu jako filament, pod Other je vždycky. Po skrytí jde focus na další řádek (Other).
**Řádky 27 px** (`MenuPaddingItems {6, 5, 6, 4}`): 7 řádků s patičkou, 8 bez. Flash −16 B, CCM +208 B: seznam souborů čte náhledy o řádek dopředu (`buza_file_thumbs::root_view`). V CCM je všechno statické (zásobníky úloh 27584 B, přednačítání 8800 B, náhledy 5760 B), halda i zásobník jsou v hlavní RAM, takže za běhu přetéct nemůže; volných 176 B.
**Teplota desky v Sensor info:** TH1 ze schématu Prusy (Buddy-board-MINI-PCB rev 1.0.0): NTC 100k (NTCG104LH104JTDS) na PA5 (THERM2) s pull-upem R77 4k7 na 3,3 V, v BOM normálně osazený, bez DNP. Na desce majitele neověřeno; majitel si myslí, že tam není. Hodnota kolem pokojové teploty = osazený, nesmysl = řádek pryč (T77). MCU temperature je nad ním.
**Kolik co stojí:** sušení celkem 2680 B flash a 8 B RAM (build bez `BUZA_DRYING`): vlastní obrazovka ~850 B, nastavení jako druhý režim obrazovky filamentu ~800 B, uložené nastavení ~350 B, smyčka v `M1700` ~350 B, řádek v Preheatu ~320 B. Návrh, jak z něj udělat tisk: T89. Poslední kolo proti buildu 900096 B dalo +408 B, podle rozdílu symbolů (`sym_diff.py`, ne samostatné buildy): skrývání Custom asi 330 B (`open_filament_menu` 168, `setup_item` 92, položka nastavení asi 40, `update_list` 24), Message history asi 170 B (`render_text_align` +318, `window_term` +36, `store_glyph_in_buffer` −184), výchozí skryté filamenty skoro 0 B. bbf `BUZA_MK27_9.2.0_buzaR4b16-200_BL2.6.51_TEST.bbf`, sha256 `fba13062…7195` (s bublinou 8 px), hlasité, bootloader 2.6.51.
**Bublina s menu řádku:** rohy 8 px (majitel vybral z 5, 8 a 11; 11 by bylo přesně soustředné s 5px řádkem 6 px uvnitř). Spodní okraj pod řádky má jen 6 px, proto se spodní rohy kreslí jako čtverce 8 × 8 a o 2 × 2 px zajedou pod poslední řádek, který se kreslí po nich. Roh, který leží celý na rovné části oranžového řádku, má kolem oblouku oranžovou (`MIC_ALT_CL_*` v `draw_rounded_rect`), jinak černou; pravý horní roh končí 2 px za koncem řádku, proto zůstává černý. Šipka se drží na rovné hraně (jinak by u řádku dole vznikl zub), do řádku ukazuje pořád. Flash: rohy a šipka +176 B, oranžová +160 B. obrazovku znovu nevytvoří (`Screens::Init` má `static Screens`). Nová obrazovka: zapsat tvůrce do `Screens::creator_node` a nechat proběhnout `Screens::Loop`, jako to dělá `Screens::Open()` (v ELF není, LTO ho vložilo). Rozbalené Other v Preheatu zůstane, dokud se obrazovka nezavře (jako u Prusy), test proto Preheat otevírá znovu.

### Long ZMENY of buzaR4b1 to b10 and of the bootloader, as of 2026-12-31 (newest first)

**buzaR4 – nové GUI, zatím beta**
Do ostré verze chybí: skutečný tisk na celé tiskárně, build `-400`, bootloader 2.6.51 nahraný z bbf.

**buzaR4b10 – BETA, `-200` běží na desce, 31. 12. 2026**
Známé chyby, opraví se příště:
- Properties: údaje ze sliceru rolují, i když jsou celé vidět. Dlouhý název bez nich se nevejde na řádek.
- Ve složce je v hlavičce pořád „USB“, ne její jméno.
- „Unable to home the printer“: spodní řádek textu zakrývá tlačítko.
- Nepodařený homing při tisku se ohlásí jako „A printer collision has been detected“, i s vypnutou Crash Detection. Tak je to v kódu Prusy;
  na desce bez motorů se to dá čekat, není to náraz.

Vyzkoušel majitel 31. 12.: zvuk, barvy, ikonky, bublina bez blikání, knob a klikání, vytažená fleška (šedá koule), jiná fleška, nový soubor na prvním místě.
Při hodně rychlém klikání deska občas zareaguje později.

Novinky:
- **Opraveno: přejmenování souboru nebo složky shodilo firmware** (b8 a b9, první přejmenování po otevření seznamu). Verze b8 a b9 nepoužívat.
- **Menu souboru a filamentu se otevře už při držení knobu**, první položka je Return. Okraje bubliny jsou všude stejné a kulaté má i spodní rohy (5 px jako úvodní obrazovka). U souborů je užší, z názvů v seznamu je vidět víc.
- Při přesouvání souboru svítí hlavička oranžově, ať je jasné, že se vybírá složka.
- Properties (dřív Info) a Delete ukazují obrázek souboru nebo složky; název na dvou řádcích drží pod sebou.
- Dlouhý název v seznamu stojí 4 s na začátku, pak teprve roluje.
- Úvodní obrazovky se jmenují **Icons** a **Preview tile**. Náhradní obrázek už nepřeteče z dlaždice.
- **Klávesnice je nižší** (klávesy 30 px místo 42), má menší ikonky a text nad ní víc místa.
- „Saving to USB“ (ukládání záznamu o pádu) vypadá jako ostatní čekací obrazovky.
- Změřeno na desce: knob na úvodní obrazovce do 30 ms, seznam souborů do 0,2 s, obrazovka před tiskem 0,3 s.

**buzaR4b9 – test, nahrazená b10**
- **Preheat:** podrž knob na filamentu → Info (u vlastního Edit), Move to top, Reorder, Hide / Show, Back. Stejná bublina jako u souborů.
  Zapisuje do stejných míst jako Settings → Manage Filaments, starší verze 9.2.0 to přečtou.

**buzaR4b8 – test, nahrazená b10**
- **Moderní úvodní obrazovka:** velké tlačítko USB s náhledem prvního souboru, Preheat a filament, dole Control, Settings a Info jen jako ikonky.
  Jméno ikonky pod focusem je v hlavičce. Přepínač Classic / Modern (od b10 Icons / Preview tile): Settings → User interface → Home screen.
- Velký náhled prvního souboru se připraví na pozadí a přežije vypnutí. Použije ho i obrazovka před tiskem a tisk.
- G-code bez náhledu: hledá se jen do začátku tisku, asi 2 kB místo 57 kB (model na 286 souborech, na desce neměřeno).
- **Menu souboru:** podrž knob na souboru → Info, Rename, Move to, Delete, Sort by, Back. Bublina leží přes seznam, náhledy vedle ní zůstanou vidět.
  Přípona se při přejmenování nemění. Nová složka: podrž knob na horním řádku. Přesun: Move to, dojdi do složky, podrž knob → Move here.
- **Všechny dialogy vypadají stejně:** barevný nadpis, šedá čára, pod tím text. Kratší hlášky větráků, zavedeného a jiného filamentu.
- Opraveno: Quick pause a registrace do Connectu byly rozvržené na výšku. Po zavření dialogu obrazovka neproblikne černě (čeká na ověření).
- Klávesnice: šedé klávesy, oranžový focus.
- Back a Return mají všude stejný trojúhelník. Rohy tlačítek a dlaždic jsou vyhlazené, poloměr je všude 5 px. Ikonky překreslené z vektorů.
- Pryč je položka „Device Hash In QR“, QR kódy stejně žádné nemáme.

**buzaR4b7 – test, `-200` běžela na desce (sestavení bez bzučáku), majitel ještě nezkoušel**
- **Start 13,5 → 5,0 s. Pre-print i s náhledem 1,3 → 0,3 s. Seznam souborů do 0,2 s.** Změřeno na desce.
- Název souboru dvoubarevně: jméno bíle, údaje ze sliceru šedě. Rolování knobem končí na začátku i na konci.
- Preheat se otevře na zavedeném filamentu; studená tiskárna začíná na dlaždici Preheat. Hlavička domů hlásí „Preheating...“ a „Ready“.
- Firmware Update bez QR kódu, s odkazem na MK2.7. Live adjust Z a výměna filamentu mají hlavičku. Kratší texty.
- Na startu celá verze a proužek, který dojede. Back je trojúhelník z Print obráceně.
- V bbf je bootloader 2.6.51 (šesté sestavení). Instalaci z bbf ještě nikdo nezkusil.
- Oprava: domeček posunutý v b6 se do bbf nedostal, balení obrázků si změny nevšimlo.

**buzaR4b6 – test, `-200` na desce potvrzeno**
- Velký náhled se čte méně požadavky na flešku; než přijde, svítí „Loading...“.
- Při tisku knob za posledním nebo před prvním tlačítkem roluje názvem souboru.
- Spořič při tisku po 3 minutách (dřív 30 s), po dotištění už ne.
- Úvodní dlaždice „USB“ a zavedený filament (PETG). „So far“ místo „Elapsed“.
- Víc místa mezi ikonou a textem tlačítek a v dialogu zavádění.

**buzaR4b5 – test, `-200` na desce potvrzeno**
- G-code se otevře hned po kliknutí, náhled přijde nakonec. První pohyb pořád čeká na plnou tiskovou paměť.
- Obrázky v hlavičce se přeskakují: 611 → 99 kB čtení (model na PC, ne měření).
- Přípony .gcode/.bgcode se neukazují, seznam se jmenuje „USB“, čekací obrazovka píše jen, na co se čeká.
- Knob za tlačítkem Home už neotvírá velký náhled.

**buzaR4b4 – test, `-200` na desce potvrzeno**
- Náhledy prvních 6 souborů se čtou už na úvodní obrazovce, nikdy při tisku.
- Zaoblené náhledy a posuvník. Před tiskem „Time“ a váha pod „Material“.

**buzaR4b3 – test, `-200` na desce potvrzeno (kromě „Change Filament“)**
- Náhledy v seznamu se čtou na pozadí; dřív na každý čekal knob 23–232 ms (změřeno). Paměť na 11 náhledů (b4: 9).
- Ukážou se i větší náhledy 16×16, zmizela bílá čárka nad nimi.
- Posuvník v dlouhých menu, čtvrtý znak na klávesnici, menu Filament začíná na „Change Filament“.

**buzaR4b2 – test, `-200` na desce**
- Menu se kreslí jednou místo až třikrát: otevření asi 224 → 83 ms, překreslení po 20 ms.
- Volba `BUZA_BOOTLOADER_BIN` (vlastní bootloader v bbf), výchozí vypnutá.

**buzaR4b1 – test, jen simulátor**
- Úplně nové GUI na šířku: domů 6 dlaždic, tisk s náhledem, obrazovka před tiskem, náhledy v seznamu, patička na jeden řádek,
  Back vždy vlevo. Přesný popis: [`design/GUI_v2.md`](../design/GUI_v2.md).

**Bootloader 2.6.51 na šířku**
Všechna sestavení mají stejné číslo, takže jedno za druhé vyměníš jen přes ST-Link a **se zálohou**. Poznají se podle sha256.
Podrobně: [`research/bootloader/LANDSCAPE.md`](../research/bootloader/LANDSCAPE.md).

| Sestavení | Co přineslo | Stav |
|---|---|---|
| **šesté** | mezery mezi hláškou, verzí a názvem souboru; na konci řádku nezůstává `_` | emulátor 0 chyb; na desce 30. 12. startovalo v pořádku, obrazovku s novým firmwarem ještě nikdo neviděl |
| páté | celá šířka, celý název bbf, tři hlášky už nekončí v půlce | **teď v desce**, potvrzeno |
| čtvrté | okraje kolem textu a tlačítek | bylo v desce, vzhled nepotvrzen |
| třetí | neptá se na chybějící podpis Prusy | bylo v desce, potvrzeno |
| druhé | logo a pruh na stejném místě jako ve firmwaru | bylo v desce, potvrzeno |
| první | všechno na šířku | bylo v desce, funguje |

- ⚠ Od třetího sestavení se **každý nepoškozený bbf nahraje bez ptaní, i cizí**. Poškozený se má hlásit pořád; na desce to nikdo nezkusil.
- 2.6.50 (jen logo BŮŽA, na výšku) se nainstaluje normálně z bbf, vyzkoušeno. 2.6.52 (návrat k Pruse) jen v emulátoru.

### buzaR4b17 = buzaR5b1, R5 beta 1 (1. 1. 2027, commity 246acd5, d272015, a1f59f2, 152e6b3, 91c7279, 06afd3a, a0a0437, f8735c6 a c749dc6, flash 900280 B = 98,23 %, RAM 93756 B, CCM 65360 B)
- **Sušení štíhlejší:** obrazovka je standardní `FrameProgressPrompt` (nadpis, pruh, „7 h 05 min left“ malým písmem, Tune | Stop, v patičce podložka a větrák), obrázek cívky a vlastní rozložení pryč. Nastavení jsou 4 obyčejné položky (`buza_drying_bed_temperature/hours/fan_percent/visible`) místo struktury, `drying_settings.hpp` smazaný. Zámek autoloadu pryč: během `M1700` ho drží `marlin_server::is_processing()` (`busy_state`, `KEEPALIVE_STATE(IN_HANDLER)`). −600 B. Uložené nastavení sušení je nové, po aktualizaci se jednou vrátí na výchozí (65 °C, 8 h, 25 %, vidět). `test_suseni.py` 27 ok.
- **Opravy z prohlídky všech obrazovek** (emulátor: `nahledy_vse.ps1`, nově `wifi_wizard.py`, `sit_stav.py`, `obrazovky_jmena.py`):
  - PrusaLink: heslo vedle nápisu. Prusa ho na MINI dávala na vlastní řádek, bez hesla z něj byl černý řádek (hlásil majitel).
  - Network status: nejdřív „Ping / loss“, protože rozdělovník | v Buza Sans vypadal jako l. Po opravě písma (níže) zase Prusovo „Ping | Loss“.
  - Nadpisy nechávají INI a „Connect?“: slovo s ? ! . , : na konci se s výjimkami porovná bez nich (`buza_text_case.cpp`). Předtím „Credentials from ini“, „Set up Prusa connect?“.
  - Factory reset „Hard reset (FW on USB)“, Experimental „Extruder steps/unit“: dlouhé texty byly useknuté.
  - Prusa Connect „Report as“ místo druhého „Printer type“ (ten v Printer setup je Prusův a jen ukazuje, co tiskárna je; náš říká Connectu MINI nebo MK3.5). −24 B.
- Nechané: QR v nápovědě Wi-Fi na šířku schválně není (jen odkaz prusa.io/wifi) · dlouhé názvy v Metrics list lezou pod přepínač (vývojářské menu) · Network status jde v emulátoru jen s vypnutými pingy (LwIP tam neběží).
- **Na desce (ST-Link, 1. 1. odpoledne):** záloha celé flash přečtená 2× (`C:\buza\b200\zaloha_deska_2027-01-01`, sha 79fb592f…), na desce byla tichá b14. `instaluj.py` nahrál b17 i s obrázky (ověřeno, bootstrap 7 s). Na fotkách z paměti displeje: domů, Preheat (jeho vlastní PETG, PLA a Filament drying, nastavení přežilo), Info, Sensor info. **Board temperature 28,9 °C při MCU 43,1 °C = TH1 je osazený**, řádek zůstává.
- **Bootloader 2.6.53 s písmem Buza Sans (náhled, T86):** krok 1 (naše písmo v pevných buňkách) vypadal rozházeně, zahozen. Krok 2: 2 bpp v širších buňkách (16×18, 16×21, 12×16), háček `draw_string` krokuje podle tabulky šířek, centrování měří skutečné šířky, řádky se lámou podle pixelů. Háček 1209 → 2117 B, za ním 6063 B volných, glyfy 30144 → 19584 B. Emulátor 39 obrazovek 0 chyb, 4 starty, 4 aktualizace, 15 flešek. **Nahraný v testovací desce** (`flash_bl.py`, ověřeno, sektor 0 i aplikace nedotčené), firmware po něm startuje. `deska.py` ho vyfotit neumí: fotka zastaví jádro, bootloader pak stál a pomohl až reset. Podrobně [`research/bootloader/PISMO.md`](../research/bootloader/PISMO.md).
- **Písmo podle majitele** („v malém se ztrácí i, 7 má ukousnutý spodek, ve velkém je špatně čitelné t“), commit a1f59f2: malá `7` kreslí nožičku svisle do účaří místo šikmého konce (dole byly jen šedé pixely) · velké `t` má čárku plnou a o 2 px za dřík (`######` místo `.####.`, šedý řádek nad ní pryč), `ť` je nové `t` s háčkem z Helvetiky (`fit.strong_bar`, `fit.with_caron`). Dělá se to **až po `spacing.fitted`**: když to šlo přes optimalizaci mezer, posunula strany desítkám jiných písmen. Proto `t` má vpravo +1 px (jinak by se tt slilo). Malé `i` dostalo nejdřív pixel mezery zleva: porušilo to jeho pravidlo „v malém písmu přesně 1 černý pixel mezi znaky“ a rozbilo kerning.
- **Malé i a j, rozdělovník, klávesnice** (commit 152e6b3, +80 B): malé `i` a `j` mají **patku nahoře vlevo a tečku 1 px** jako Prusovo malé DejaVu. Zkoušené a zahozené: patka dole vpravo (vypadá jako l s tečkou, l má nožičku vpravo dole), tečka 2 px (vypadá jako í, „na to jsme my Češi hákliví“). `í`, `î` mají patku taky (`signs.compose` bere kmen bez tečky podle skutečného začátku). Rozdělovník `|` ve velkém písmu jde přes celý řádek (`fit.long_bar`), jako v malém; byl vysoký jako `l` a vypadal jako ono, proto Network status zase Prusovo „Ping | Loss“. Rozdíl letters.gen proti a1f59f2: jen malé i, j, í, î a velký `|`. **Klávesnice editoru:** velká písmena Buza Sans se na klávesu 48 px nevešla, z PQRS, WXYZ a GMSE (klávesy G-kódu) bylo vidět PQR, WXY, GMS (písmeno šlo napsat, jen nebylo vidět). Klávesy s písmeny 53 px, krajní s ikonkami 42 a 34 px (`key_widths` v `dialog_text_input.cpp`, jen na šířku). Emulátor: `klavesnice.py` (všechny tři sady), `test_suseni.py` 27 ok, Network status.
- **Na desce** (`flash_fw.py`, ověřeno): b17 s opravami naběhla. **Bootloader 2.6.53** (náhled, T86): **majitel ho viděl na displeji: ukazuje, najde firmware na flešce.** Nová písmena v něm jsou pořád jako 2.6.53 (majitel: v betě se číslo nezvyšuje, až finál, který se nahraje s firmwarem; stejně jako 2.6.51). Krátce existující 2.6.54 smazaný. Nové 2.6.53: sha `cbf98ae2…`, emulátor 0 chyb (obrazovky, starty, aktualizace, flešky), v testovací desce (`flash_bl.py`, ověřeno, sektor 0 i aplikace nedotčené).
- **Knoflík vynechává** (hlásil majitel: první cvak nezareaguje, při točení se posun na pár cvaků zasekne): firmware Bůža v cestě knoflíku nic nemění (čtení každou 1 ms v `app_tim14_tick`, dekodér a `ConsumeEncoderDiff` jsou Prusovy, přerušení nikde nevypínáme). Na desce přečteno bez zastavení jádra: `st7789v_reset_delay` 3, `type1` 0 = původní 15polohový enkodér, rozpoznání správné. **Část je robot:** každá fotka `deska.py` zastaví procesor s vypnutým přerušením (odhadem kolem vteřiny, neměřeno) a cvaky během ní se ztratí; 1. 1. v 15:35–15:37 jsem fotil zrovna, když točil (deska.py hlásil HAND). Prusův dekodér navíc zahodí cvak, když mezistav trvá míň než 2 ms (filtr šumu), což u rychlého točení nebo opotřebeného enkodéru vynechává i u Prusy. Nevyzkoušeno: jestli vynechává i bez robota. Další krok podle majitele: počítadlo zahozených cvaků čitelné přes SWD.
- **„123“ na klávese ujíždělo doprava** (majitel; commit 91c7279, +0 B): číslice Buza Sans mají 10 px a úzká velká `1` stála o pixel vpravo, s dírou před sebou. Na klávese 42 px bylo „123“ vlevo 9 px, vpravo 6. Teď je `1` o pixel vlevo ve svém políčku (`generate.py` po `spacing.fitted`, šířka 10 zůstává) a krajní klávesa má 41 px (klávesa s ikonkami 35): vlevo 7, vpravo 6, na liché šířce to líp nejde. ABC 2/3, abc 7/7. Ověřeno v emulátoru (`klavesnice.py`), na desce nahráno (`flash_fw.py`, ověřeno 31 s).
- **Malé hodnoty v řádcích menu** (majitel: „PLA“ u Loaded a „Connected“ u Status padají dolů, Signal ne; commit 06afd3a, +0 B): `WI_INFO_t`, `MenuItemColorSwatchExtension` a `MenuItemUUID` kreslily malou hodnotu s `MenuPaddingSpecial` {0, 6, 0, 0} (nahoře 6, dole 0, z Prusových řádků 30 px); v řádcích 27 px (T87) to bylo o 3 px pod středem. `WI_LAMBDA_LABEL_t` (Signal, Sensor info, steel sheet) brala `MenuPaddingItems` {6, 5, 6, 4}: uprostřed, ale konec o 6 px vlevo od ostatních hodnot. Teď `MenuPaddingSpecial` MINI bere vršek a spodek z `MenuPaddingItems` a lambda řádky ji berou taky (`InfoPadding`, jen na šířku). Emulátor: Hostname 143–151 → 140–148 (popisek 138–150), Sensor info konec 297/298 → 303/304 jako Network status. `test_suseni.py` 27 ok. Na desce s a0a0437 (`vystup/..._TEST_CONTROL.bbf`, `flash_fw.py` ověřeno 31 s).
- **Menu Control v pořadí majitele** (commit a0a0437, −16 B; `screen_menu_control.hpp`, jen MINI, ostatní tiskárny mají Prusovo): Back, Set Ready, Temperatures & Fans, Move axis, Disable motors, Auto home, Steel sheet, Align Z axis, Live adjust Z, Mesh bed leveling, Bed level map, Bed level correction, Calibrations & tests. Předtím Auto home a Align Z hned za teplotami, Move axis a Disable motors za nimi. Emulátor i fotka z desky sedí. **Bed level map na desce:** `robot/mapa_desky.py` zapíše přes SWD bez zastavení jádra vymyšlenou mapu 7×7 do `buza_bed_heights` (nakloněná miska s vlnkou, −0,177 až 0,788 mm), restart ji zapomene; fotka `foto/control_mapa2.png`: 3D síť modrá → oranžová, štítky 0.00 a 0.97, „Variance 0.97mm Flat“.
- **Properties** (majitel; commit f8735c6, +0 B): druhý řádek jména (údaje ze sliceru malým písmem) začínal hned 18 px pod prvním, mezi „p“/„g“ prvního řádku a vrškem malých písmen byl 1 px. `buza_item_dialog.cpp`: `line_gap` 2 px mezi řádky jména, text pod nimi o 2 px níž. Emulátor to ukázat neumí (`opendir` je jen stub, seznam souborů je prázdný; `robot/vlastnosti.py` připravený, až to půjde). Na desce byl dialog otevřený u jeho souboru (vidět slepení), bbf `..._TEST_VLASTNOSTI.bbf` nahraný (`flash_fw.py` ověřeno 31 s); fotka z desky: druhý řádek začíná na pixelu 99 místo 97, pod p a g jsou 3 px.
- **Velký Bůža Sans, jen náhled** (`foto/velke_pismo_e.png`): patky na I, i, j a patu na 1 majitel nechce („1 vypadá velmi divně“). Plná čárka v `e` lepší, ale vlevo nad čárkou bylo ukousnuté a o pixel užší než pod ní: v náhledu je levá strana nad čárkou zrcadlo spodku, `é` = nové `e` s čárkou z Helvetiky.
- **Velké T, Y, e, é do FW** (majitel vybral z náhledu; commit c749dc6, −8 B): `T` a `Y` bez krajních sloupců (T 10 → 8 px, Y 12 → 10 px; u T byl konec čárky, u Y jen šedé pixely), vedle nich menší mezera (`fit.without_edges`). `e` s plnou čárkou, levá strana nad ní zrcadlo spodku (`fit.full_bar_e`), `é` = nové `e` + čárka ze starého `é` (`fit.with_accent`). Vše až po `spacing.fitted`, jen normální písmo (5383 → 5370 B). letters.gen je bajt po bajtu schválený náhled (`C:\buza\pismo_edit\vychozi.gen`). **Zahozené náhledy:** nové varianty Helvetiky B/C/D („na hovno“), úprava 4 („šišatá“, zůstává původní), f, g, 5, 3 zůstávají původní; V/W, k, c, háčky, dříky a čárky jsou jen náhledy, neschválené. Pravidlo majitele: měnit jen znaky, které sám jmenuje nebo nakreslí do `pismo_edit` PNG. Editovatelný atlas celého písma: `C:\buza\pismo_edit\` (`bitmap.py export|import`, obousměrně bajt po bajtu). Emulátor: `test_suseni.py` 27 ok (test Align Z hledal řádek podle pořadí, po přeřazení Control klikal na Disable motors; teď podle jména), Control a Sensor info (`emu_out/b17l_pismo.png`). Na desce `vystup/..._TEST_PISMO.bbf` (`flash_fw.py` ověřeno 31 s) a bootloader 2.6.53 z týchž písmen (sha `cab441d5…`, emulátor 0 chyb na všech 4 sadách, `flash_bl.py` ověřeno, sektor 0 i aplikace nedotčené), deska naběhla na domů. Bootloader s novými písmeny okem na displeji nikdo neviděl.
- **Vydání R5 beta 1** (majitel: „nazval bych to R5 beta“, build i `-400`, ať jde zkoušet na všech mašinách): b17 pod jménem `buzaR5b1-200` / `-400`, patche 0157–0165, tag `fw-9.2.0-buzaR5b1-beta1`, bootloader v bbf pořád 2.6.51 (2.6.53 s písmem jen v testovací desce). `-400` stavěný ve vlastním adresáři `C:\buza\b200\b400` (stejné volby + `BUZA_XY_MOTOR_STEPS=400`), aby se `-200` nemuselo stavět celé znova; na desce ani na tiskárně neběžel. `-200` na desce přes `instaluj.py` (ověřeno 32 s, bootstrap obrázků 7 s). Obrázky vydání z emulátoru: `robot/obrazky_r5.py`.
- **Knoflík proti starším betám** (majitel: „blbějš reaguje než předtím“): cesta knoflíku (`Jogwheel.cpp`, `gui_handle_jogwheel`, menu) je od prvních bet stejná, měnilo se jen držení (058fad0). Na srovnání byla na desce beta 10 (`robot/instaluj_bbf.py` = libovolný starý bbf i s obrázky, bez jeho ELF), pak zase b17. **Majitel: „knoflík se sekal i v tý 10ce, asi nic“** = není to chyba b17, dál se to neřeší.
- **R6 rozdělaná: větrák hotendu** (majitel: „přepínač na hotend fan potřebuju“, fan má natvrdo na 5 V, protože na Prusových 30 % točí málo, a tak běží pořád i za studena; nápad z Llama-Mini-Firmware; commit c45742a, +368 B, flash 900648 B): Settings → Hardware → Hotend fan = Default (PWM 80/255 ≈ 30 %) nebo 50–100 %, jen rychleji. `config_store().buza_hotend_fan_percent` (uint8, 0 = Default), `LocalHotend::manage()` ho čte pokaždé (`buza_hotend_fan_pwm()`, zaokrouhlení nahoru, driver má 50 kroků), takže platí hned i po startu; zapínání podle teploty trysky, kontrola otáček (HotendFanError pod 1000 ot/min) i selftest beze změny. Vzor `has_alt_fans` z MK3.5. CMake `BUZA_HOTEND_FAN` (ON, jen MINI). Emulátor: menu a volby (`emu_out/hotend_fan.png`), uložená hodnota dává `set_pwm` 80/128/153/179/204/230/255 = 15–50 z 50 kroků, `test_suseni.py` 27 ok. **Neověřeno:** skutečný větrák, otáčky nad 1000 na desce, jestli 100 % fouká jako napevno 5 V; majitel musí větrák přepojit zpátky na konektor desky.
- **Větrák hotendu výchozí 100 %** (majitel: „ten hotend fan 100 % je nutnost pro noctua fan, ten na 30 % stěží točí“, „Default bych dal 100 %“): `buza_hotend_fan_percent` má výchozí 100, volba „Default“ přejmenovaná na „30 %“ (uložená 0 = Prusova PWM 80). Kdo hodnotu nikdy neměnil (i všichni, kdo přejdou z R5b1), má 100 %; factory reset dá zase 100 %. Hodnota je v config_store jako ostatní nastavení, restart vydrží; na desce restart nezkoušený (muselo by se klikat).
- **PID v menu, trvale** (majitel: „pro trysku i bed, jedině pokud je to perzistentní, s možností resetu do defaults MK2.7“; commit 1bb74c8, +1760 B, flash 902416 B, RAM +4 B): Settings → Hardware → PID pod Hotend fan (ne v Experimental, tam se ukládá až s restartem). Řádky Nozzle P/I/D, Bed P/I/D: P 0–1000 po 0,1, I 0–100 po 0,01, D 0–5000 po 1, dvě desetinná místa; kliknutí uloží a pošle `M301`/`M304` se všemi třemi čísly. „Reset to defaults“ se zeptá (předvybrané No), uloží výchozí, pošle oba G-kódy a vrátí se do Hardware (spin by zaokrouhlil 126.13 na svůj krok). config_store `buza_pid_nozzle`/`buza_pid_bed` = `std::array<float,3>`, nescalované jako M503, nové hashe („Buza PID Nozzle/Bed“, Prusovy 6.x položky „PID Nozzle P“ mohou na deskách pořád být), flagy `calibrations | common_misconfigurations` = factory reset vrátí výchozí. `MarlinSettings::save()` (M500) ukládá jen PID, `load_pid()` volá start (`settings_load()`, `first_load()`) i M501; M502 dá výchozí jen do RAM; nastavuje se přes `set_nozzle_pid_config_compat`, Kc trysky zůstává; selftest ohřevu si PID dál pamatuje v RAM. Emulátor: menu, meze, uložení, text G-kódů, reset, M500/M301/M304/M502/M501 přes skutečný parser (`emu_out/buza_pid.png`), `test_suseni.py` 27 ok. Na desce naběhla. **Neověřeno:** restart s uloženou hodnotou na desce, skutečné topení s jiným PID.
- **Vydání R7** (2. 1. 2027 v noci, majitel: „s tímhle posledním buildem chci udělat release, kde bude list nových featur od verze R3“, obrázky bez popisků, GIFy 320×240): commity 031b5e3, 97e89ce, e2c3fe6 = patche 0170–0172, `buzaR7-200` / `-400`, tag `fw-9.2.0-buzaR7`, pre-release, flash 902400 / 902416 B. **Bootloader v bbf 2.6.53** (`krok2_253e`, sha 6ba299b5…, majitel: „vydej to i s tím bootloaderem 2.6.53!!“, „ten bootloader musí být v bbf“); varoval jsem, že se tím nainstaluje všem a instalace z bbf se nezkoušela; text vydání napsal majitel sám (i řádek s osami 100–600 mm, ač podle ZMENY byly už v R3). Na desce tichá R7-200 (`vystup\..._buzaR7-200_BL2.6.51_TICHE.bbf`). Obrázky `images/buzaR7`: z emulátoru start, mapa, tisk s torusem (náhled vyříznutý z fotky domova na desce), editor s klávesnicí, sušení (`robot/obrazky_r7.py`), GIFy otáčení mapy a start tisku s přepnutím na „B“ (`robot/animace_r7.py`, jméno `box_0.gcode` má FNV-1a % 3 = 2); z desky domov s dlaždicí, domov s ikonami (robot přepnul Home screen na Icons a zpátky) a bublina v seznamu souborů (posunuto, aby složka „ada“ nebyla vidět). Emulátor neumí přepnout vzhled domova zápisem do config_store (`config_store_journal()::instance`), proto deska. Noční review se spustilo už v 0:06 (ne v 1:30), sestavení R7 šla ručně vedle (`stav.ps1` odmítá souběžnou ninju).
- **Po R6 (R7 rozdělaná):** 031b5e3 Experimental „Filament sensor logic“ místo „Filament sensor type“ (majitel) · 97e89ce nadpis plechu přes `buza_set_text_raw`, přejmenovaný plech měl v nadpisu malá písmena („Sheet: smootha“, našel emulátor při zkoušce Rename, majitel hlásil „na tiskárně mi to needituje steel sheet“; Rename v emulátoru funguje, co přesně na tiskárně nejde, neřekl). Bublina u plechů (T98) rozdělaná a zase vrácená, majitel: „ser na ty steel sheety úplně“. Na desku zatím nenahráno (noc, sestavení je hlasité). **Control znovu přeřazený** (majitel 2. 1. 2027 v noci; commit, −16 B, flash 902400 B): Move axis, Steel sheet, Live adjust Z, Disable motors, Auto home, Align Z axis, Mesh bed leveling, Bed level map, Bed level correction, Calibrations & tests; Live adjust Z a Mesh bed leveling se pro MINI přesunuly do jeho větve, ostatní tiskárny mají Prusovo pořadí. Emulátor: `fw.rows()` v tomto pořadí, `test_suseni.py` 27 ok (Align Z hledá podle jména).
- **Vydání R6** (majitel: „čísluj jen R*“, „ve vydání R6 chci kompletní list nových funkcí oproti R4, lidsky, stručně“): commity c45742a, f618c09, 3f94198, 1bb74c8 = patche 0166–0169, verze `buzaR6-200` / `-400`, tag `fw-9.2.0-buzaR6`, pre-release, bootloader v bbf 2.6.51. Flash R6-200 902416 B = volných 14064 B (R4 b14 905672 B = 10808 B volných, b16 15976 B, R5b1 16200 B; `flash_used.py`). Obrázky `robot/obrazky_r6.py`. **RAM na desce** (`robot/pamet_desky.py`, SWD bez zastavení jádra, R6-200 po startu v klidu na home, bez tisku): zásobníky marlin 1576/5440 B použito, usb 244/2560, display 3592/6144, network 1152/4096, **connect 8120/9344** (nejméně rezervy, Prusovo), idle 96/512, timer 148/1024; halda 39260 B, od startu max 21640 B, nikdy nesáhnuto 17620 B; statická RAM 93760/130972 B, CCM 65360/65536 B (176 B volno). Pojistky Prusy: `configCHECK_FOR_STACK_OVERFLOW 2` (přetečení zásobníku = BSOD s názvem úlohy), `configUSE_MALLOC_FAILED_HOOK`, hlídač zásobníku přerušení (`isr_stack_overflow_checker`, kanárek deadbeef), od dd5af65 `new(nothrow)` vrací null a kopírování jde po menších blocích.
- **Sušení na opravdové tiskárně** (1. 1. 2027 večer, majitel): „sušení jsem zkoušel fyzicky a makaj“. Podrobnosti (teplota, doba, větrák po doběhnutí) neřekl.
- **Malá tečka podle DejaVu** (majitel: „obludný tečky, třeba v číslech 4.3.2“, „za tečkou by měl bejt vynechanej 1px, dejavu má mezery a floats se líp čtou“, C 1 px „moc malá“, nakonec „tečka dejavu bez 1px mezery“): Prusovo DejaVu 7×13 má tečku 2 px vysokou, plný sloupec + sloupec s inkoustem ~30 % (`0 3 1`). Malé `.` a `:` Bůža Sans mají teď pravý sloupec úroveň 1 místo 3 (`fit.dejavu_dot` v generate.py po `pen.small()`), šířka 3 px zůstává. letters.gen proti c45742a: jen malé `.` a `:`. Náhledy `robot/foto/male_tecky*.png`.
- **Test Align Z** v `test_suseni.py` klikal podle pořadí řádku a po přeřazení Control trefil Disable motors (M18). Teď hledá řádek podle jména; `fw.rows()` přitom odroluje fokus na konec, proto řádky číst před `turn(-100)`.
- **Printer type:** v Printer setup (a Hardware) je Prusův řádek jen pro čtení, na MINI vždycky „MINI“ (`PrinterModelInfo::current()`, zakompilované). Kontrola G-kódu bere MINI i MK3.5/MK3.5S pořád (`gcode_compatibility_report`), bez ohledu na přepínač. „Report as“ v Prusa Connect mění jen to, co tiskárna hlásí Connectu (typ, verze, hlavička User-Agent-Printer).

## Part 2: README of 9.2.0

Prusa MK3 frame + Prusa MINI Buddy board = **Bůža MK2.7**. Built on Prusa-Firmware-Buddy **v9.2.0** (MINI build 17496).
The firmware is betálné, the documentation is in hantec. If you don't gómat, the glossary is at the bottom.

### Landscape only from buzaR4

Every MK2.7 has the display mounted landscape (lying on its side, knob on the right). So from **buzaR4** on we build only
the landscape firmware: two files per release, `-200` and `-400`. Portrait builds (`buza<N>`) ended with **buza3**; the
files stay here for history, new ones are not made. Even Pepík Cajzl can now pick the right file on the first try. Second.

### Version scheme

`9.2.0+17496.buzaR<N>[b<M>]-<200|400>`, e.g. `9.2.0+17496.buzaR4b2-200`
- `9.2.0+17496` = the official Prusa version and MINI build number. Prusa Connect looks at this part, so we leave it alone, like the Prýgl in August.
- `buzaR` = landscape (320×240). `buza` without the R = portrait, **buza3 and older only**.
- `<N>` = our release counter; `b<M>` = test build (beta) before release N, file name ends with `_TEST`
- `-200` / `-400` = X/Y motors 1.8° / 0.9°

### Files

| File | What | Tested |
|---|---|---|
| `BUZA_MK27_9.2.0_buzaR3-200.bbf` / `-400.bbf` | landscape, **current release** | buzaR3-200 on a real printer |
| `BUZA_MK27_9.2.0_buzaR4b2-200_TEST.bbf` / `-400_TEST.bbf` | landscape **GUI v2** test build (see below) | buzaR4b2-200 runs on a real printer (2026-12-29), checklist still open; -400 simulator only |
| `BUZA_MK27_9.2.0_buza3-200.bbf` / `-400.bbf` | portrait, the last one ever | compiled, not on a printer |
| `Configuration_MINI.h`, `Configuration_MINI_adv.h` | Marlin config | |
| [`patches/portrait/`](../../BUZA_MK2.7_9.2.0/patches/portrait/) | base layer: everything we changed against clean Prusa v9.2.0 (13 patches) | |
| [`patches/rot90/`](../../BUZA_MK2.7_9.2.0/patches/rot90/) | landscape display and GUI v2, applied on top of portrait (75 patches) | |

### What's different from Prusa (aneb co jsme tam nadrbli)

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

#### buzaR4 – major GUI overhaul (test builds buzaR4b2 to b5, the -200 runs on a real printer up to b4)

**Testing:** follow [`TESTING_buzaR4b2_alpha.md`](../../BUZA_MK2.7_9.2.0/TESTING_buzaR4b2_alpha.md) (ST-Link backup → GUI → BŮŽA bootloader 2.6.50 → way back 2.6.52 → optional landscape bootloader 2.6.51). Files: GitHub pre-release `fw-9.2.0-buzaR4b2-alpha1`. SWD backup of a real board: [`backup_buddy_swd_2026-12-29/`](../../BUZA_MK2.7_9.2.0/backup_buddy_swd_2026-12-29/README.md).

Not a polish, a rebuild: every screen of the landscape UI got a new layout, new buttons, new icons, a new footer and a
faster redraw. The biggest change since we put a MINI board into an MK3 frame and called it Bůža. Pepík Cajzl calls it
"a reskin" – the same way he calls Brno "a suburb of Vienna that got lost".

<p align="center"><a href="../../images/mk27_fw_9.2.0_gui_v2.png"><img src="../../images/mk27_fw_9.2.0_gui_v2.png" width="90%" alt="GUI v2 in the simulator: home, printing, pre-print, settings, file list, stop dialog"></a></p>

PrusaSlicer 3.0 calm in Prusa colours: black background, white text, orange for what you picked, dark grey tiles and
buttons, nothing blue (the MINI panel shows dark half-tones about as well as a Praguer shows manners).
- **Home:** six big tiles with 48×48 icons.
- **Printing:** thumbnail on the left (no thumbnail = a lit sphere, box or letter B, picked by the file name), big file name
  without the extension (stands 4 s, then rolls), status line, %, thin orange bar, Elapsed / Remaining, buttons with an icon and text.
  The big preview screen comes by itself after a while, like a screensaver.
- **Pre-print:** opens right after the click, the thumbnail when it's read. Time, material with its weight; Back on the left, Print on the right.
- **File list:** 16×16 previews, a placeholder at once, the real thumbnail loads in the background, so the knob never waits for it
  (it used to: 23–232 ms per file). Loaded pictures stay in memory. The first six are read on the home screen already. Scroll bar on the right.
- **Footer:** one line – nozzle and bed always, two slots of your choice (default filament and speed).
- **Menus and dialogs:** orange focus bar, labels in sentence case, Back / No always on the left, the safe button stays the default.
  Stop asks *"Do you really want to stop the print?"*.
- **Faster menus:** every pixel goes to the display once instead of up to three times (opening a menu ~224 → ~83 ms).
  The owner after the first evening with b3: drawing is even faster than before. Pepík Cajzl still waits for his menu, but that's the pub's fault.
- Flash 95.7 % (buzaR3: 99.96 %): the 9×16 font went, two font sizes are enough.

Flash it like any other bbf (Prusa's bootloader warns that it's not signed by Prusa → IGNORE; the Bůža bootloader 2.6.51 packed into buzaR4 doesn't ask). To go back, flash buzaR3;
between 9.2.0 builds the settings survive. Full change list version by version (Czech): [`docs/ZMENY.md`](../ZMENY.md).
GUI spec for the curious: [`docs/design/GUI_v2.md`](../design/GUI_v2.md). Photo of anything that smells of Pepík Cajzl → Kerny.

#### Axis length – how to stop the bed hitting the front
The Y-axis length is the **maximum Y coordinate**, not the travel. Our slicer profile parks at `G1 X241 Y201`, so any length
of 201 or more changes nothing. In Control → Move Axis step Y forward 1 mm at a time, find where the bed hits, set the
length 2–3 mm less and save with **Yes** (No throws it away). Better: replace the park line in the end G-code with
`G27 W0`; the firmware then parks 10 mm short of the configured ends and you never touch the slicer again.

### New in Prusa 9.2.0 that matters on a MINI

- New **Printer Functions** menu (Settings and Tune): Crash Detection, Autoload, G-Code Checks and the other toggles moved here.
- Faster Prusa Connect transfers; plain G-code from Connect starts printing before the download finishes.
- PrusaLink uploads survive bad Wi-Fi; Wi-Fi picks the strongest access point. The Wi-Fi module is updated on the first start, give it a minute.
- Security fixes for Wi-Fi, Connect and USB drives.
- A pause or filament change near the top of Z no longer resumes lower. Z no longer grinds into its end before homing. The 2-second screen freeze after boot is gone. `M92` steps are no longer reset by homing.
- Save Logs To File creates a new file each time. Display dimming: not for the MINI, buy a lamp.

### After flashing

1. 400-step: Experimental → **Reset steps**, then check that a 100 mm move is really 100 mm. Measure it, don't guess it like a tram timetable.
2. Set the **X/Y axis length** to the real travel of YOUR printer, rather 1–2 mm shorter.
3. Check Printer Functions → **Crash Detection** is off. A value stored by older firmware wins over our default.
4. Going back to 6.x may wipe the settings. The config only migrates forward, like a Brno guy who once moved to Prague.

### Build it yourself

```
git clone --depth 1 --branch v9.2.0 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch ../patches/rot90/*.patch     # paths relative to this folder
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17496.buzaR4-200 --version-suffix-short=+17496 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200 -DDEVELOPMENT_ITEMS_ENABLED:BOOL=NO     # or 400
```

`DEVELOPMENT_ITEMS_ENABLED=NO` is how Prusa builds its releases too (buzaR4 on; without it the flash is full).
About 6 minutes on 8 cores: one škopek, if you're a professional. `tools/init.sh` in the repo root does the clone and `git am` for you.

### Disclaimer

Compiled, tested in the simulator, and buzaR3-200 runs on a real Bůža (stakeholder-approved: "maká to"). The other variants
are the same code with different motor steps. If it breaks, you get to keep both pieces. Warranty is the same as for a bike
left unlocked in the štatl.

### Hantec for cajzli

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

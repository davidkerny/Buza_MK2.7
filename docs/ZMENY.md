# Bůža MK2.7 – změny firmwaru, verze po verzi

Jeden soubor pro všechno: co se v které verzi změnilo, co se rozhodlo na poradách a co se testovalo.
Pořadí od nejstarší verze po nejnovější. Zdroje leží v `~/Projects/Buza_MK2.7_work/fw_<verze>` (git, každá změna je samostatný commit),
patche proti čistému Prusa firmwaru jsou ve složkách `BUZA_MK2.7_<verze>/patches/`.

Označení verzí: `9.2.0+17496.buzaR4b2-200`
- `9.2.0+17496` = oficiální verze Prusy a číslo buildu MINI (Prusa Connect se dívá jen na tuhle část),
- `buza` = displej na výšku, `buzaR` = displej na šířku (320×240), číslo = naše pořadí, `b<N>` = testovací build (beta),
- `-200` / `-400` = X/Y motory 1,8° / 0,9°.

---

## 6.4.2 – oprava pomalého Cancel

**Příčina:** `HOMING_FEEDRATE_INVERTED_Z` je v 6.4.2 v **mm/min** (kód ho převádí `MMM_TO_MMS`). V configu bylo `30 // mm/s`
→ 30 mm/min = **0,5 mm/s**. Touhle rychlostí jede Z nahoru při Cancel/Stop (`lift_head()`), při Pause / výměně
filamentu (park Z) a v G162. Prusa jednotku změnila na mm/s až v novějších verzích – odtud ta záměna.

Změny oproti verzi CUSTOM_6.4.2_slow_cancel:
- `HOMING_FEEDRATE_INVERTED_Z (20 * 60)` = 20 mm/s (stejně jako `NOZZLE_PARK_Z_FEEDRATE 20`; MK3.5 má 30).
- Rychlosti a zrychlení jako MK3.5 (zpomalení bylo kvůli crash detection, ta je vypnutá):
  - `DEFAULT_MAX_FEEDRATE` X/Y 160 → **200** (Z 40, E 40 beze změny),
  - `DEFAULT_MAX_ACCELERATION` {900, 900, 400, 2500} → **{1250, 1250, 400, 4000}**,
  - `DEFAULT_ACCELERATION` 1000 → **1250**,
  - jerk X/Y 6 → **8**, Z 0,4 → **2** (E jerk 4,5 beze změny).
- 200/400krokové motory X/Y: `BUZA_XY_MOTOR_STEPS` (CMake) → 100 nebo 200 kroků/mm (GT2, 16T, 16 µkroků).
- `get_steps_per_unit_x/y()` bere X/Y kroky vždy z buildu, ne z uložené konfigurace (stará hodnota z FW 4.x/5.x
  by jinak 400krokový build přebila). Směr os zůstává z uložené konfigurace.
- Nic jiného (ESP fix, HAS_EMBEDDED_ESP32, resources, homing, Connect…) se neměnilo.

## 8.0.2 – nová základní verze

Build: `python utils/build.py --preset mini --build-type release --bootloader yes -DBUZA_XY_MOTOR_STEPS:STRING=200|400`

Přeneseno z 6.4.2: rozměry 248×212×210, min. pozice, směry (X, Z obráceně), X home na min, PINDA offset, MBL 21×21,
PID hotend/bed, thermal protection, kroky (E 133, Z 400 při 16 µkrocích, Z proud 450 mA), rychlosti/zrychlení MK3.5,
homing rychlosti, park/load pozice, délky load/unload (direct drive), max. teplota hotend 305 / bed 125.

V 8.0.2 Prusa část věcí přesunula z configu do kódu:
- max. teplota hotendu → `src/common/tool/printer/tools_buddy.cpp` (305),
- rychlosti extruderu při load/unload → `standard_feedrates_mini.cpp` (hodnoty MK3.5),
- ramming při unloadu → `standard_ramming_sequence_mini.cpp`,
- `HOMING_FEEDRATE_INVERTED_Z 20` (tady už v mm/s),
- selftest osy X jede správným směrem pro X home na min (`selftest_MINI.cpp`).

Nepřeneseno (v 8.0.2 už neexistuje): `FILAMENT_CHANGE_ALERT_BEEPS`, `FIL_RUNOUT_INVERTING` (stejně vypnuté).
ESP: v 8.0.2 nejde ESP-flash vypnout jako v 6.4.2, zůstal výchozí stav Prusy.

**Verze pro Connect:** buildy hlásí stejné číslo verze jako oficiální Prusa FW (8.0.2+17092, 6.4.2+12028).
Vlastní označení (+0.LOCAL, -buza… na špatném místě) Connect nepozná a přepne úložiště do read-only.

**Pozor:**
- 8.0.2 byla jen zkompilovaná, na tiskárně netestovaná. Flash 98 % plný (Prusa MINI build je na tom podobně).
- Návrat z 8.x zpět na 6.4.2 může smazat nastavení (konfigurace se migruje jen dopředu).
- Po flashi 400krokové verze zkontrolovat, že 100 mm pohyb v menu = 100 mm.

## 8.0.3 (base Prusa v8.0.3+17111)

- Prusa 8.0.3: opravy lwIP (pád tiskárny ze sítě), oprava pádu/zamrznutí při skenu Wi-Fi.
- Všechny Bůža změny z 8.0.2 přeneseny beze změny (git am).
- Z Kernyho 6.6.0: ikony hlavního menu + oranžové logo; Experimentální menu v Nastavení → Hardware
  (HAS_EXTRA_EXPERIMENTAL_SETTINGS pro MINI: kroky/směry/proudy X Y Z E, Z délka); ALLOW_MISSING_OTP=ON (bez BSOD při prázdném OTP).
- Nepřevzato: Kernyho „selftest vždy passed“ a ±20 mm tolerance.
- Pozor: uložené X/Y kroky teď přebijí build → po flashi 400krokové verze „Reset kroků“.

### 8.0.3 ROT90 (experimentální, displej na šířku)
- Všechny rot90 změny z 8.0.2 přeneseny na 8.0.3 (+ Kernyho ikony/menu/OTP fix).
- Problikávání vyřešeno (změřeno přes ST-Link): displej po otočení vrací F0/F8/E8, kontrola teď přijímá
  stejné hodnoty jako Prusa (E0/F0/F8). Při skutečném zaseknutí displeje zase plný reset jako u Prusy.
- Sensor Info: názvy položek se už neusekávají (sloupec hodnot 11 znaků jako na výšku, hodnota fsensoru bez zarovnání na 7 míst).

### Ignore Calibration (8.0.3 i ROT90)
- Nastavení → Hardware → **Ignore Calibration** (vypínač, výchozí vypnuto). Zapnuto = při startu se neukáže
  průvodce kalibrací ani „Please complete Calibrations“ a před tiskem se nečeká na nedokončený selftest.
  Selftest jde dál spustit ručně z menu Kalibrace.
- Home screen: nahoře „BUZA MK2.7 8.0.3+17111“ místo „PRUSA MINI …“ (i v rot90).

### buza1 / buzaR1 (8.0.3)
- Schéma označení verzí, rot90 přesýpací hodiny vycentrované, širší název souboru.

### buza2 / buzaR2 (8.0.3)
- G-cody pro MK3.5 jdou tisknout na desce MINI.

### buza3 / buzaR3 (8.0.3) – VYDÁNO (tag fw-8.0.3-buza3)
- Experimentální menu: **X-axis length** a **Y-axis length** (+ „Reset X/Y-length“) – maximální dojezd X/Y
  (soft endstop) pro každý kus zvlášť, v rozsahu ±20 mm od 248/212. Uloží se do EEPROM, platí po „Save and return“ → Yes (restart).
  Mění jen limit pohybu a rozsah v Move Axis; rozměr podložky, oblast měření a parkování zůstávají 248×212.
- Ověřeno v simulátoru: X 245 / Y 215 → po restartu soft endstop 245/215 (přečteno přes gdb).

---

## 9.2.0 (base Prusa v9.2.0+17496)

- Všech 10 Bůža commitů + 15 rot90 commitů přeneseno přes `git am -3`; jediný konflikt: Settings → Hardware
  (Prusa přesunul Filament Autoloading do nového menu Printer Functions) – naše Experimental + Ignore Calibration zůstávají v Hardware.
- Pro MINI z Prusa 9.2.0: menu Printer Functions (Nastavení i Tune), rychlejší Connect (šifrování) a start tisku
  plain G-code před dokončením stahování, rychlejší PrusaLink upload, Wi-Fi na nejsilnější AP, bezpečnostní opravy
  (Wi-Fi/Connect/USB, aktualizace ESP při 1. startu), pauza u vršku Z už neujede o pár mm níž, Z se nebrousí o doraz
  před homováním, zamrznutí displeje 2 s po startu, M92 se při homování neresetuje, Save Logs To File = nový soubor.
- Jas displeje/stmívání NE pro MINI.
- Flash 99,0 % (portrait) / 99,1 % (rot90), 8.0.3 byla 98,4 %.
- Build: `build_release.sh 9.2.0 17496 <N>`; N začíná na 1 pro novou základní verzi.

### buza1 / buzaR1 (9.2.0) – první build, netestováno

### buza2 / buzaR2 (9.2.0) – testovací, NEVYDÁNO
- Nastavení → Hardware → Experimental → X-axis length / Y-axis length: 100–600 mm = velikost tiskárny.
  Řídí se tím: maximální dojezd, homing (délka pojezdu), měření podložky (síť 21×21 roztažená na celou plochu),
  dosah sondy, oblast tisku, parkování (pauza, konec tisku), výpadek proudu, selftest os X/Y, Move Axis.
- Oprava: dřív se pohyb za 248/212 mm tiše zahodil (position_is_reachable bral pevnou velikost) – proto nastavení „nemělo efekt“.
- Kalibrace první vrstvy (G26) se přizpůsobí velikosti: na tiskárně ≥ 248×212 beze změny (vlevo vpředu),
  na menší se zkrátí dlouhé čáry (10 mm od pravého okraje), řádky se přiblíží a čtverec s výplní je 17 mm
  od zadního okraje; parkování na konci uvnitř tiskárny. Vyžaduje X ≥ 100 (čisticí čára vpředu je 0–100 mm).
- Na straně sliceru se nic nemění (velikost podložky nastavit v profilu tiskárny).
- Výchozí 248/212 = chování beze změny. Uloží se přes Save and return → Yes (restart).
- Ověřeno v simulátoru (gdb): uloženo 400/300 → soft endstop 400/300, délka homingu 401/304, selftest X 401–406,
  Y 302–309, oblast tisku do 400/300, G1 X390 Y290 přijat (dřív zahozen). Reálný G28/G29 v simulátoru nejde.
- rot90 navíc logo BŮŽA MK2.7 na úvodní obrazovce.

#### Porada 22. 12. 2026 – test 9.2.0 buzaR2
Účastníci: stakeholder (zadavatel), CEO vývoje (Hermes).
- Na tiskárně: 9.2.0 funguje dobře, boot logo BŮŽA se zobrazuje ✅. Konfigurovatelné délky os „nefungují“ –
  zkrácení Y nezabránilo nárazu podložky po konci tisku ❌ (rozbor níže).
- Rozhodnutí: GUI úpravy jen ve verzi na šířku (rot90), mění se jen vzhled; pohyby, teploty a bezpečnostní kontroly
  zůstávají jako u Prusy. Další verze = buza3/buzaR3, nejdřív simulátor, pak test na tiskárně.
- Úkoly z porady (všechny hotové v buza3/buzaR3): stavové texty na printing screenu nejmenším písmem; footer nejmenším
  písmem o 3 px níž; progress bar a název o 3 px níž; Printing/Remaining time v jedné rovině; „Heating disabled…“
  se vejde na obrazovku; červené chybové obrazovky bez QR kódu a „Scan me“; obrazovka s náhledem a procenty otočením
  knobu za posledním tlačítkem; dokumentace anglicky v hantecu; merge repozitářů na účtu davidkerny.

#### Rozbor „délka osy Y nefunguje“ (náraz podložky po konci tisku), 22. 12.
- Chyba ve firmwaru se NENAŠLA, kód se neměnil. Ověřeno v simulátoru přes skutečné menu:
  Y-axis length 212 → 195 → Save and return → Yes → restart → soft endstop Y = 195; `G1 X241 Y201` ze sliceru →
  cíl plánovače X241 **Y195**; `G1 X300 Y300` → 248/195; parkování firmwaru (Stop, pauza, konec tisku bez M84) → Y185
  (= délka − 10), M600 → Y6. Soft endstopy jsou během tisku zapnuté, všechny parkovací pohyby jdou přes stejné omezení.
- Proč to „nemá efekt“: Y-axis length je maximální SOUŘADNICE (Y_MAX_POS), ne délka pojezdu (domov je Y = −4,
  pojezd = délka + 4 mm). Parkování ze sliceru je pevné `G1 Y201`, takže zkrácení na cokoli ≥ 201 konec tisku nezmění.
  Délka musí být menší, než kde podložka narazí: v Control → Move Axis najet Y po 1 mm dopředu, najít náraz
  a nastavit o 2–3 mm méně. Uložit vždy přes „Yes“.
- Lepší varianta do profilu sliceru: místo `G1 X241 Y201 F3600` dát `G27 W0` – firmware pak parkuje na
  (délka X − 10, délka Y − 10).
- Pokud podložka naráží jen někdy, příčinou je spíš nepřesné homování Y (stallguard na rámu MK3).

### buza3 / buzaR3 (9.2.0) – VYDÁNO (fw-9.2.0-buza3), buzaR3-200 otestováno na tiskárně
- Všechny úkoly z porady 22. 12. (viz výše).
- rot90: footer 36 px, posunuté prvky home screenu, screensaver s náhledem vlevo, chybové dialogy přeskládané
  (text o řádek níž, o znak zleva), časy na printing screenu blíž popiskům, procenta o 3 px výš, zbývající čas
  na screensaveru malým bílým písmem, „Messages“ místo zkratky.

### Rozhodnutí po buzaR3 (24. 12.)
- **Displej na šířku je od teď výchozí pro všechny MK2.7**, verze na výšku se dál nevydávají (UI by se ladilo dvakrát).
- Nový vzhled „GUI v2“ ve stylu PrusaSlicer 3.0 / Apple, ale v barvách Prusy: černé pozadí, bílé písmo,
  oranžová (#F8651B) pro zvolenou položku, tmavě šedé (#3A3A3A) dlaždice a tlačítka, žádná modrá (displej MINI
  špatně ukazuje tmavé polotóny). Červené chybové obrazovky zůstávají.
- Back / Cancel / No vždy vlevo, akce dopředu vpravo.
- Dvě velikosti písma (11×18 a 7×13); 9×16 vypuštěno (−12 kB flash).
- Typografie: jen Helvetica Neue (licencované fonty, nikdy v gitu), Arial a jeho klony zakázané, proporce písma se nemění.
- Testy na tiskárně (rychlost i celé nové UI) proběhnou najednou na konci, vývoj na ně nečeká.

### buzaR4b1 (9.2.0) – testovací build, GUI v2, jen simulátor
- **Home:** 2×3 velké dlaždice s ikonami 48×48 kreslené v kódu, šedá / oranžová; nahoře jen „BUZA MK2.7“
  (verze v Info → Version info).
- **Printing screen:** vlevo náhled (nejlepší náhled z G-codu – větší vycentruje a ořízne, menší dá doprostřed;
  bez náhledu obrázek koule, kostky nebo písmene B, vybraný podle názvu souboru), vpravo název souboru velkým bílým
  písmem bez přípony (stojí 4 s, pak roluje), oranžový stavový řádek, procenta, tenký oranžový pruh, Elapsed / Remaining,
  tlačítka s ikonou a textem (Tune, Pause, Stop / Resume / Again, Home, Ready), 96×40. Hlavičky normálními písmeny
  (Printing…, Paused, Stopped, Finished), po Stop zbývající čas „-“.
- **Pre-print screen:** název souboru v hlavičce, náhled 220×124, Print time / Material / Used, Back vlevo, Print vpravo.
- **Seznam souborů:** náhledy 16×16 – hned se ukáže mini obrázek, skutečný náhled se dočte na pozadí (simulátor:
  seznam za ~100 ms, náhledy do ~600 ms).
- **Footer:** jeden řádek se 4 položkami; tryska a podložka napevno, další dvě volitelné (výchozí filament, rychlost),
  rozložení se přizpůsobuje šířce hodnot (20 °C až 290/290 °C).
- **Menu:** oranžový pruh s bílým písmem, hlavičky i položky normálními písmeny („Load filament“), zkratky (MMU, USB, PID) zůstávají.
- **Dialogy:** nová tlačítka, Back / Cancel / No vlevo; výchozí volba zůstává ta bezpečná (Stop → No).
  Stop se ptá „Do you really want to stop the print?“, varování mají titulek i text o řádek níž a o znak zleva.
- **Drobnosti:** „Sort files by“, chybové obrazovky ukazují MK2.7 místo MINI, Version Info na celou šířku, useknuté
  texty opravené, nic modrého.
- Flash 95,47 %.

### buzaR4b2 (9.2.0) – testovací build, ČEKÁ NA TEST NA TISKÁRNĚ
- **Rychlejší menu:** při otevření menu (Nastavení, podmenu, Tune, seznam souborů) se každý pixel kreslí jen jednou
  (dřív až 3×). Data na displej při otevření menu 580–620 kB → 190–250 kB, tj. ~224 → ~83 ms při 21 MHz SPI;
  krok knobem v menu 73 → 41 kB, posun seznamu 217 → 121 kB. Obrazovky vypadají stejně (screenshoty pixel po pixelu).
- Překreslování každých 20 ms místo 40 ms (knob reaguje dřív, v klidu se kreslí stejně často).
- Volitelná možnost přibalit vlastní bootloader (`BUZA_BOOTLOADER_BIN`), v těchto buildech **vypnutá** – bootloader zůstává Prusa 2.6.0.
- Flash 95,50 %. Co zkontrolovat na tiskárně: menu jsou svižná, vypadají jako v R4b1, nezůstávají zbytky předchozí obrazovky.

---

## Bootloader (výzkum, 25. 12.) – nic nenahráno do tiskárny
Podrobně v `docs/research/bootloader/` (README, DISASSEMBLY, LANDSCAPE).
- Bootloader MINI 2.6.0 je uzavřený binární soubor od Prusy; celý je rozebraný (311 funkcí, výpis, emulátor obrazovek).
- Logo na úvodní obrazovce je „font“ z 5 obrázků 119×28 (ORIGINAL, PRUSA, MINI, i3 MK4, XL); jde vyměnit jen změnou dat
  + přepočtem CRC. Vybráno: ORIGINAL (Helvetica Neue Roman 16 px, šedě) + **BŮŽA MK2.7** (Helvetica Neue Bold 26 px),
  místo „i3 MK4“ ŠALINA → kandidát 2.6.50 (jen data).
- Bootloader na šířku jde: jeden bajt v nastavení displeje + malý háček v kódu, který posouvá kreslené oblasti →
  prototyp 2.6.51, v emulátoru OK na všech obrazovkách. Je to **změna kódu** – první test jen s ST-Linkem a zálohou přes SWD.
- Firmware umí nový bootloader nainstalovat z bbf (jen vyšší verze, nikdy ne zpět). Podpis Prusy jen varuje (IGNORE).
- Chybové kódy bootloaderu: `XX6ZZ` (XX = tiskárna, 12 = MINI, 6 = bootloader), viz Prusa-Error-Codes.
- Otevřené: vlastní Bůža klíč pro podepisování vs. vypnutí kontroly podpisu (čeká na rozhodnutí).

# Buza MK2.7 – firmware 6.4.2 (oprava) a 8.0.2 (nová verze)

Zdroje: `~/Projects/Buza_MK2.7_work/fw_6.4.2` a `fw_8.0.2` (git, každá změna je samostatný commit).
Build: `python utils/build.py --preset mini --build-type release --bootloader yes -DBUZA_XY_MOTOR_STEPS:STRING=200|400`

## Příčina pomalého Cancel
`HOMING_FEEDRATE_INVERTED_Z` je v 6.4.2 v **mm/min** (kód ho převádí `MMM_TO_MMS`). V configu bylo `30 // mm/s`
→ 30 mm/min = **0,5 mm/s**. Touhle rychlostí jede Z nahoru při Cancel/Stop (`lift_head()`), při Pause / výměně
filamentu (park Z) a v G162. Prusa jednotku změnila na mm/s až v novějších verzích (v 8.0.2 je `30 // mm/s`
správně) – odtud ta záměna.

## 6.4.2 – co jsem změnil (oproti tvé verzi CUSTOM_6.4.2_slow_cancel)
- `HOMING_FEEDRATE_INVERTED_Z (20 * 60)` = 20 mm/s (stejně jako tvůj `NOZZLE_PARK_Z_FEEDRATE 20`; MK3.5 má 30)
- rychlosti/zrychlení jako MK3.5 (zpomalení bylo kvůli crash detection, ta je vypnutá):
  - `DEFAULT_MAX_FEEDRATE` X/Y 160 → **200** (Z 40, E 40 beze změny)
  - `DEFAULT_MAX_ACCELERATION` {900, 900, 400, 2500} → **{1250, 1250, 400, 4000}**
  - `DEFAULT_ACCELERATION` 1000 → **1250**
  - jerk X/Y 6 → **8**, Z 0,4 → **2** (E jerk 4,5 nechán)
- 200/400 krok motory X/Y: `BUZA_XY_MOTOR_STEPS` (CMake) → 100 nebo 200 krok/mm (GT2, 16T, 16 µkroků)
- `get_steps_per_unit_x/y()` bere X/Y kroky vždy z buildu, ne z uložené konfigurace (stará hodnota z FW 4.x/5.x
  by jinak 400-krokový build přebila). Směr os zůstává z uložené konfigurace.
- Nic jiného (ESP fix, HAS_EMBEDDED_ESP32, resources 285 bloků, homing, Connect…) jsem neměnil.

## 8.0.2 – přenesené změny z tvé 6.4.2
Stejné hodnoty jako v 6.4.2 fix: rozměry 248×212×210, min pozice, směry (X, Z obráceně), X home na min,
PINDA offset, MBL 21×21, PID hotend/bed, thermal protection, kroky (E 133, Z 400 při 16 µkrocích, Z proud 450 mA),
rychlosti/zrychlení MK3.5, homing rychlosti, park/load pozice, délky load/unload (direct drive), max teplota hotend 305 / bed 125.
V 8.0.2 Prusa část věcí přesunula z configu do kódu:
- max. teplota hotendu → `src/common/tool/printer/tools_buddy.cpp` (305)
- rychlosti extruderu při load/unload → `standard_feedrates_mini.cpp` (hodnoty MK3.5, ty jsi měl stejné)
- ramming při unloadu → `standard_ramming_sequence_mini.cpp` (tvoje sekvence)
- `HOMING_FEEDRATE_INVERTED_Z 20` (tady už mm/s)
- selftest osy X jede správným směrem pro X home na min (`selftest_MINI.cpp`)
Nepřeneseno (v 8.0.2 už neexistuje): `FILAMENT_CHANGE_ALERT_BEEPS`, `FIL_RUNOUT_INVERTING` (u tebe stejně vypnuté).
ESP: v 8.0.2 nejde ESP-flash vypnout jako v 6.4.2 – nechal jsem Prusa výchozí stav.

## Verze pro Connect
Buildy hlásí stejné číslo verze jako oficiální Prusa FW (8.0.2+17092, 6.4.2+12028). Custom označení (+0.LOCAL, -buza…) Connect nepozná a přepne úložiště do read-only.

## Pozor
- 8.0.2 je jen zkompilovaná, na tiskárně netestovaná. Flash 98 % plný (Prusa MINI build je na tom podobně).
- Návrat z 8.x zpět na 6.4.2 může smazat nastavení (konfigurace se migruje jen dopředu).
- Po flashi 400-krok verze zkontroluj, že 100 mm pohyb v menu = 100 mm.

## 8.0.3 (fw_8.0.3, base Prusa v8.0.3+17111)
- Prusa 8.0.3: opravy lwIP (pád tiskárny ze sítě), oprava pádu/zamrznutí při skenu Wi-Fi.
- Všechny Buza změny z 8.0.2 přeneseny beze změny (git am).
- Z Kernyho 6.6.0: ikony hlavního menu + oranžové logo; Experimentální menu v Nastavení → Hardware
  (HAS_EXTRA_EXPERIMENTAL_SETTINGS pro MINI: kroky/směry/proudy X Y Z E, Z délka); ALLOW_MISSING_OTP=ON (bez BSOD při prázdném OTP).
- Nepřevzato: Kernyho „selftest vždy passed“ a ±20 mm tolerance.
- Pozor: uložené X/Y kroky teď přebijí build → po flashi 400-krok verze „Reset kroků“.

## 8.0.3 ROT90 (experimentální, displej na šířku) – fw_8.0.3_rot90
- Všechny rot90 změny z 8.0.2 přeneseny na 8.0.3 (+ Kernyho ikony/menu/OTP fix).
- Problikávání vyřešeno (změřeno přes ST-Link): displej po otočení vrací F0/F8/E8, kontrola teď přijímá
  stejné hodnoty jako Prusa (E0/F0/F8). Při skutečném zaseknutí displeje zase plný reset jako u Prusy.
- Sensor Info: názvy položek se už neusekávají (sloupec hodnot 11 znaků jako na výšku, hodnota fsensoru bez zarovnání na 7 míst).

## Ignore Calibration (8.0.3 i ROT90)
- Nastavení → Hardware → **Ignore Calibration** (vypínač, výchozí vypnuto). Zapnuto = při startu se neukáže
  průvodce kalibrací ani „Please complete Calibrations“ a před tiskem se nečeká na nedokončený selftest.
  Selftest jde dál spustit ručně z menu Kalibrace.
- GitHub (MichalBuzek/Buza_MK2.7, větev added_5_and_6_version_fw_and_config): commit 3bec62a = nové ROT90 bbf + patch 0014.
- Home screen: nahoře „BUZA MK2.7 8.0.3+17111“ místo „PRUSA MINI …“ (i v rot90).

## buza3 / buzaR3 (8.0.3)
- Experimentální menu: **X-axis length** a **Y-axis length** (+ „Reset X/Y-length“) – maximální dojezd X/Y
  (soft endstop) pro každý kus zvlášť, v rozsahu ±20 mm od 248/212. Uloží se do EEPROM, platí po „Save and return“ → Yes (restart).
  Mění jen limit pohybu a rozsah v Move Axis; rozměr podložky, oblast měření a parkování zůstávají 248×212.
- Ověřeno v simulátoru: X 245 / Y 215 → po restartu soft endstop 245/215 (přečteno přes gdb).


## 9.2.0 (fw_9.2.0 + fw_9.2.0_rot90, base Prusa v9.2.0+17496) – připraveno, NEVYDÁNO
- Všech 10 Buza commitů + 15 rot90 commitů přeneseno přes git am -3; jediný konflikt: Settings → Hardware
  (Prusa přesunul Filament Autoloading do nového menu Printer Functions) – naše Experimental + Ignore Calibration zůstávají v Hardware.
- Pro MINI z Prusa 9.2.0: menu Printer Functions (Nastavení i Tune), rychlejší Connect (šifrování) a start tisku
  plain G-code před dokončením stahování, rychlejší PrusaLink upload, Wi-Fi na nejsilnější AP, bezpečnostní opravy
  (Wi-Fi/Connect/USB, aktualizace ESP při 1. startu), pauza u vršku Z už neujede o pár mm níž, Z se nebrousí o doraz
  před homováním, zamrznutí displeje 2 s po startu, M92 se při homování neresetuje, Save Logs To File = nový soubor.
- Jas displeje/stmívání NE pro MINI.
- Flash 99,0 % (portrait) / 99,1 % (rot90), 8.0.3 byla 98,4 %.
- Sim: nabootuje do výběru jazyka stejně jako 8.0.3 (kliknutí v headless simu nereaguje ani u 8.0.3).
- Verze: 9.2.0+17496.buza1-200 atd. (N začíná na 1 pro novou základní verzi). Build: build_release.sh 9.2.0 17496 <N>.

## buza2 / buzaR2 (9.2.0) – testovací, NEVYDÁNO
- Nastavení → Hardware → Experimental → X-axis length / Y-axis length: 100–600 mm = velikost tiskárny.
  Řídí se tím: maximální dojezd, homing (délka pojezdu), měření podložky (síť 21×21 roztažená na celou plochu),
  dosah sondy, oblast tisku, parkování (pauza, konec tisku), výpadek proudu, selftest os X/Y, Move Axis.
- Oprava: dřív se pohyb za 248/212 mm tiše zahodil (position_is_reachable bral pevnou velikost) –
  proto nastavení „nemělo efekt“.
- Kalibrace první vrstvy (G26) se přizpůsobí velikosti: na tiskárně ≥ 248×212 beze změny (vlevo vpředu),
  na menší se zkrátí dlouhé čáry (10 mm od pravého okraje), řádky se přiblíží a čtverec s výplní je 17 mm
  od zadního okraje; parkování na konci uvnitř tiskárny. Vyžaduje X ≥ 100 (čistící čára vpředu je 0–100 mm).
- Nemění se: nic na straně sliceru (velikost podložky nastavit v profilu tiskárny).
- Výchozí 248/212 = chování beze změny. Uloží se přes Save and return → Yes (restart).
- Ověřeno v simulátoru (gdb): uloženo 400/300 → soft endstop 400/300, délka homingu 401/304, selftest X 401–406,
  Y 302–309, oblast tisku do 400/300, G1 X390 Y290 přijat (dřív zahozen). Reálný G28/G29 v simulátoru nejde.
- rot90 navíc logo BŮŽA MK2.7 na úvodní obrazovce.

## buza2 – hlášení „délka osy Y nefunguje“ (náraz podložky po konci tisku) – rozbor 22. 12.
- Chyba ve firmwaru se NENAŠLA, kód se neměnil (žádný commit). Ověřeno v simulátoru přes skutečné menu:
  Nastavení → Hardware → Experimental → Y-axis length 212 → 195 → Save and return → Yes → restart →
  soft endstop Y = 195; `G1 X241 Y201` ze sliceru → cíl plánovače X241 **Y195**; `G1 X300 Y300` → 248/195;
  parkování firmwaru (Stop, pauza, konec tisku bez M84) → Y185 (= délka − 10), M600 → Y6. Soft endstopy jsou během tisku zapnuté
  (M211 se nikde nepoužívá), všechny parkovací pohyby firmwaru jdou přes stejné omezení.
- Proč to u tiskárny „nemá efekt“: Y-axis length je maximální SOUŘADNICE (Y_MAX_POS), ne délka pojezdu
  (domov je Y = −4, pojezd = délka + 4 mm). Parkování ze sliceru je pevné `G1 Y201`, takže zkrácení osy
  na cokoli ≥ 201 (212 → 205 apod.) konec tisku vůbec nezmění. Aby podložka nenarážela, musí být délka
  menší, než kde narazí: v Control → Move Axis najet Y po 1 mm dopředu, najít náraz a nastavit
  Y-axis length o 2–3 mm méně (např. narazí na 199 → nastavit 196). Uložit vždy přes „Yes“ (No = zahodit).
- Lepší varianta do profilu sliceru (nezměněno): místo `G1 X241 Y201 F3600` dát `G27 W0` – firmware pak
  parkuje na (délka X − 10, délka Y − 10), takže stačí nastavit délku osy a slicer se nemusí upravovat.
- Pokud podložka naráží jen někdy (různě), příčinou je spíš nepřesné homování Y (stallguard na rámu MK3),
  to délka osy nevyřeší.

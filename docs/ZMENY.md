# Bůža MK2.7 – změny firmwaru

Nejnovější nahoře.

- **Vydané: 9.2.0 buzaR3. Nejnovější: R8** ([stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR8)), 200 i 400 kroků, na tiskárně celý tisk ještě ne.
- Od 9.2.0 je kód vibecoded (psaný AI), 4.3.1 až 6.6.0 jsou psané ručně.
- Podrobnosti a měření: [`agent/HISTORY.md`](agent/HISTORY.md). Odladěné hodnoty: [`research/HODNOTY_VERZI.md`](research/HODNOTY_VERZI.md).

`R` = displej na šířku, od R6 jen R6, R7… (dřív `b14` = testovací verze). Motory X/Y 1,8° = bez přípony (do R7 `-200`), 0,9° = `-400`.

---

## 9.2.0 (Prusa v9.2.0+17496)

### R8 (buzaR8), 2. 1. 2027
Běží na testovací desce s displejem, **celý tisk ještě ne**. `buzaR8` (1,8°) i `buzaR8-400`, verze `-400` je jen zkompilovaná. V bbf bootloader 2.6.53. Volných 25 kB flash. [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR8)

<img src="../images/buzaR8/homing.gif" width="320"> <img src="../images/buzaR8/steel_hold_3_manage.png" width="320">

- **Homing na tiskové obrazovce:** osy ve 3D nad podložkou, pak se podložka změří a otočí
- **Steel sheet:** podržení knobu v Control → Steel sheet = Back / Manage (Settings → Hardware → Steel Sheets)
- **Po změření podložky** dva řádky: „MBL Variance: 0.14mm“ a „Result: Flat“
- **Úspory flash ~14 kB bez ztráty funkcí:** printf bez %e/%g, čas bez časových pásem newlibu, bez log10f a tanf. **Kdyby něco zlobilo, zkus R7**, poslední verzi bez nich
- **Přepínače:** každá funkce navíc jde při sestavení vypnout, info logy a SEGGER taky (zapnuté jako u Prusy), tabulka v README
- **Texty:** crash recovery bez věty o retry, kratší text testu os

### R7 (buzaR7), 2. 1. 2027
Běží na testovací desce s displejem, **celý tisk ještě ne**. `-200` i `-400`, verze `-400` je jen zkompilovaná. **V bbf je bootloader 2.6.53 s písmem Bůža Sans** (na přání majitele), instalace bootloaderu z bbf se ještě nezkoušela. Volných 14 kB flash. [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR7)

<img src="../images/buzaR7/bed_map_rotate.gif" width="320"> <img src="../images/buzaR7/print_start.gif" width="320">

- **Experimental:** řádek se jmenuje „Filament sensor logic“ (přepíná logiku signálu MINI / MK3S)
- **Steel sheets:** přejmenovaný plech má v nadpisu jméno, jak ho napíšeš („Sheet: MyPEI“, dřív „Sheet: mypei“)
- **Menu Control v novém pořadí:** Move axis, Steel sheet, Live adjust Z, Disable motors, Auto home, Align Z axis, Mesh bed leveling, pak Bed level map, Bed level correction, Calibrations & tests

### R6 (buzaR6), 1. 1. 2027
Běží na testovací desce s displejem, sušení vyzkoušené na tiskárně, **celý tisk ještě ne**. `-200` i `-400`, verze `-400` je jen zkompilovaná. Volných 14,1 kB flash (R4 beta 14: 10,8 kB). [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR6)

<img src="../images/buzaR6/hardware.png" width="260"> <img src="../images/buzaR6/pid.png" width="260">

- **Malá tečka a dvojtečka jako v DejaVu:** pravý sloupec tečky tmavě šedý, čísla jako 4.3.2 se líp čtou · šířka stejná · totéž v bootloaderu 2.6.53
- **Sušení filamentu vyzkoušené na tiskárně:** majitel ho pustil doopravdy, funguje
- **PID trysky a podložky v menu:** Settings → Hardware → PID · P, I, D trysky i podložky · co nastavíš, se hned uloží a po restartu zůstane · „Reset to defaults“ vrátí výchozí MK2.7 (14 / 1 / 100, podložka 126,13 / 4,30 / 924,76) · M500 uloží i hodnoty z M301/M304 · autotune není · zatím jen v emulátoru a na desce bez topení, restart s uloženou hodnotou na desce nezkoušený
- **Větrák hotendu rychleji:** Settings → Hardware → Hotend fan · výchozí 100 % (Noctua na Prusových 30 % stěží točí), dá se dát 30 % až 90 % · uloží se, vydrží restart · pořád se sám zapíná a vypíná podle teploty trysky · kdo má větrák natvrdo na 5 V, může ho zase dát na desku · nápad z Llama-Mini-Firmware · na opravdovém větráku ještě nezkoušeno

*Cajzl si nastavil PID podle jízdního řádu šaliny a tryska teď topí s desetiminutovým zpožděním.*

### buzaR5b1 – R5 beta 1, 1. 1. 2027
Běží na testovací desce s displejem, **celý tisk ještě ne**. `-200` i `-400`, verze `-400` je jen zkompilovaná. [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR5b1-beta1)

<img src="../images/buzaR5b1/home.png" width="260"> <img src="../images/buzaR5b1/control.png" width="260"> <img src="../images/buzaR5b1/drying.png" width="260">

- **Písmo Bůža Sans doladěné podle majitele:** malé „i“ a „j“ s patkou nahoře vlevo jako kdysi Prusovo malé písmo · malá „7“ s rovnou nožičkou · velké „t“ a „ť“ s plnou čárkou · velké „T“ a „Y“ užší, bez zbytečné mezery vedle · „e“ a „é“ s plnou čárkou · rozdělovník „|“ přes celý řádek, nesplete se s „l“ · velká „1“ o pixel vlevo, „123“ sedí uprostřed klávesy · ostatní písmena na pixel stejná
- **Na desce:** písmo na displeji sedí, Board temperature ukazuje 28,9 °C, čidlo tam je
- **Sušení štíhlejší:** standardní obrazovka s pruhem, Tune a Stop, v patičce podložka a větrák · o 600 B menší · nastavení sušení se po aktualizaci jednou vrátí na výchozí 65 °C, 8 h, 25 %
- **Klávesnice:** PQRS a WXYZ už nejsou useknuté · klávesy s písmeny širší (53 px), v G-kódu je zase vidět i GMSE
- **Menu Control v novém pořadí:** Set Ready, Temperatures & Fans, Move axis, Disable motors, Auto home, Steel sheet, Align Z axis, Live adjust Z, Mesh bed leveling, Bed level map, Bed level correction, Calibrations & tests
- **Malé hodnoty v řádcích menu** sedí uprostřed řádku (Loaded, Status, Hostname padaly o 3 px dolů) a končí vpravo na stejném pixelu (Sensor info, Signal byly o 6 px vlevo) · jedna společná definice
- **Properties:** druhý řádek dlouhého názvu (údaje ze sliceru) o 2 px níž, nelepí se na první
- **Opravy po prohlídce všech obrazovek:** heslo PrusaLinku vedle nápisu, žádný černý řádek · nadpisy ve Wi-Fi s INI a Prusa Connect · useknuté texty ve Factory reset a Experimental · v Prusa Connect „Report as“ místo druhého Printer type
- **Paměť:** volných 15,8 kB flash (b16 15,6 kB)
- **Knoflík:** cesta od knoflíku do menu je Prusova a od prvních bet se nezměnila · jestli reaguje hůř než dřív, se ještě zkoumá
- **Bootloader 2.6.53 s písmem Bůža Sans** je zatím jen v testovací desce, v bbf je pořád 2.6.51

*Cajzl si přečetl „R5“ a čekal pátou řadu šaliny na Královo Pole.*

### buzaR4b16 – beta 16 na zkoušku, 1. 1. 2027
Jen emulátor, **na desce ani na tiskárně ještě neběžela**. Jen `-200`. [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b16-beta16)

<img src="../images/buzaR4b16/preheat.png" width="260"> <img src="../images/buzaR4b16/drying.png" width="260">

- **Nové písmo Bůža Sans:** úplně nově navržené, to nejlepší z Prusova DejaVu a z Helveticy · na řádek se vejde asi o 20 % víc textu · o 16 kB menší · na opravdovém displeji ho ještě nikdo nečetl
- **Filament drying** (Preheat): vyhřátá podložka + větrák + odpočet 1 až 24 hodin, výchozí 65 °C, 8 h a větrák 25 % · za běhu Tune a Stop · nastavuje a skrývá se jako filament (podržet knob) · hlavu nad cívku zvedni předem, nic nehomuje · Connect a PrusaLink vidí tiskárnu jako zaneprázdněnou (Busy), po síti se mezitím tisk nespustí · majitel ho vyzkoušel na tiskárně, funguje
- **Nastavení z README je rovnou ve firmwaru:** hostname buza-mk27 · kontroly G-kódu vypnuté (kromě typu filamentu, ten vypnout nejde) · input shaper X 50 Hz, Y 39 Hz · kdo je nikdy neměnil, dostane je i s aktualizací
- **Víc řádků v menu:** 7 s patičkou, 8 bez (řádky 27 px místo 30) · i v seznamu souborů
- **Kratší Preheat:** vidět je PLA, PETG, ASA, PC, ABS, FLEX a Filament drying · ostatní a Custom pod Other · i Custom jde skrýt a ukázat jako filament (podržet knob)
- **Pět položek v patičce**, pátou si vyber: Settings → User interface → Footer
- **Align Z axis** (Control): srovnání osy Z o horní doraz jako u MK3 · nejdřív homing, při zaseknutí cestou nahoru nesrovnává
- **Prusa Connect → Printer type:** MINI nebo MK3.5 · se serverem nezkoušeno
- **Opravená chyba od Prusy:** Message history při mazání přepisovala 7 bajtů za koncem své paměti, v originálním firmwaru MINI taky · zatím nic nerozbila jen náhodou, díky pořadí v kódu · teď píše novým písmem jako zbytek GUI a nic neuřízne
- **Drobnosti:** procenta přenosu ze sítě v hlavičce · otáčky větráků a teplota desky v Sensor info (jestli ji deska opravdu čte, se teprve uvidí) · čtvereček na Stop i u tisku po kabelu · kulatější rohy bubliny s menu (8 px) a nad oranžovým řádkem už nemají černé zuby · tlačítko No USB už nemá vykousané rohy · screenshot podržením knobu jen na přání při buildu

*Cajzl si chtěl vysušit ponožky. Tiskárna hlásila neznámý materiál.*

### buzaR4b15 – na zkoušku, 31. 12. 2026
Jen emulátor, **na desce ani na tiskárně ještě neběželo**. Jen `-200`. [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b15-beta3)

<img src="../images/buzaR4b15/bed_level_map.gif" width="400">

- **Bed level map** (Control): změřená podložka ve 3D širokáčem, čím větší rozdíl, tím vyšší kopce · 49 výšek na ruční rovnání · Back, Rotate, Measure · body naskakují už při měření
- **Rozdíl výšek i slovem:** Flat do 1 mm · Wavy do 2 mm · Hilly do 4 mm · nad tím Alps
- **Start tisku:** místo náhledu se kreslí právě měřená podložka, po změření se otočí, výsledek svítí pod názvem, s prvním plastem se náhled hned vrátí
- **QR kód pro PrusaLink:** Settings → Network → PrusaLink · telefon se rovnou přihlásí, heslo je v kódu
- **Postradatelné funkce jdou při stavbě vypnout**, když je potřeba místo ve flash
- Podržet knob = hned se něco stane, všude stejně · „Line 134 of 742“ i u velkých souborů · stejně dlouhé názvy všude · nová malá cívka · opravené uvítání a průvodce prvním spuštěním · místo chobotnice při tisku z OctoPrintu brněnské drak

### buzaR4 – BETA (b14, 31. 12. 2026)
Vyzkoušeno na desce s displejem a fleškou, **celý tisk ještě ne**. Jen `-200`. [Stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b14-beta2)

**Nové od b10:** editor G-kódu · kopírování souborů · kurzor při psaní · držení knobu = osa Z · náhled na úvodní obrazovce až do kraje · Abort při ukládání · všude Back · opravené všechny známé chyby z b10

**Všechny novinky 9.2.0:**
- **GUI:** úplně nové na šířku · dva styly úvodní obrazovky · náhledy souborů všude, když chybí, tak dummy · jednotné dialogy · podrž knob = menu · scroll bary · žádné QR kódy
- **Super Rychlé® GUI:** start 13,5 → 5 s · G-code s náhledem 1,3 → 0,3 s · seznam souborů do 0,2 s · náhledy se čtou na pozadí
- **Soubory:** Properties · Rename · Move · Copy · Delete · nové složky · řazení · bez .gcode, údaje ze sliceru šedě
- **Editor G-kódu na tiskárně:** nový soubor · hotové příkazy · hledání · Go to · Undo
- **Preheat:** přesunout, skrýt, upravit filament
- **Experimental:** senzor filamentu MINI / MK3S · citlivost homingu a Crash Detection, prahy vyzkouší cajzl
- **Tiskárna:** délka os X/Y 100–600 mm v menu · logo BŮŽA na startu
- **Bootloader 2.6.51** na šířku, je v bbf
- **Od Prusy:** menu Printer Functions · rychlejší Connect · bezpečnější Wi-Fi a USB · pauza u vršku Z neujede níž

Pozor: ručně psaný G-code nehlídá žádný slicer, před pohybem vždycky Home. Nevyzkoušené jsou citlivosti, senzor MK3S a instalace přímo z tohohle bbf.

<details>
<summary>Starší verze 9.2.0: buzaR4b10, buza3, buza2, buza1</summary>

### buzaR4b10 – BETA, 31. 12. 2026
Vyzkoušeno na desce s displejem a fleškou. **Celý tisk ještě ne.** Jen `-200`.

- **Úplně nové GUI na šířku.**
- **Správce souborů:** podrž knob na souboru → Properties, Rename, Move to, Delete. Umí i nové složky.
- Všude, kde to jde, se zobrazují náhledy souborů, větší náhledy se cropují. Když chybí, použije se jeden z dummy náhledů; volí se pseudonáhodně podle hashe filename.
- **Volitelné styly úvodní obrazovky:** Preview tile (výchozí) a Icons. Settings → User interface → Home screen.
- **Preheat:** podrž knob na filamentu → přesunout, skrýt, upravit.
- **Rychlost:** Super Rychlé® GUI. Start 13,5 → 5 s, G-code i s náhledem 1,3 → 0,3 s, seznam souborů do 0,2 s, náhledy se čtou na pozadí.
- Názvy se zobrazují bez .gcode, údaje ze sliceru šedě. Před tiskem Time, Material a váha.
- **Bootloader 2.6.51** na šířku, je v bbf.

Známé chyby:
- Properties: text roluje, i když se vejde; dlouhý název se nevejde.
- V hlavičce svítí USB, i když jsi ve složce.
- Nepodařený homing při tisku se hlásí jako „A printer collision has been detected“, i s vypnutou Crash Detection.

Testovací verze b1 až b9 už nepoužívej, **b8 a b9 padají při přejmenování**.

### buza3 / buzaR3 – VYDÁNO (`fw-9.2.0-buza3`), buzaR3-200 vyzkoušeno na tiskárně
- Menší stavové texty a patička, časy v rovině, varování se vejdou, žádné QR kódy, úprava čitelnosti a přehlednosti gui.
- **Poslední verze na výšku.** Od buzaR4 jen na šířku.

### buza2 / buzaR2 – test, nevydáno
- **Délka os X/Y 100–600 mm = velikost tiskárny:** dojezd, homing, síť, tisková plocha, parkování, selftest.
- Oprava: pohyb za 248/212 mm se tiše zahodil. Logo BŮŽA na startu.
- Délka osy Y je největší **souřadnice**, ne dráha. Jak ji nastavit: [README 9.2.0](../BUZA_MK2.7_9.2.0/README.md#axis-length).

### buza1 / buzaR1 – první build, netestováno
- Přenesené všechny naše úpravy z 8.0.3.
- Z Prusy: menu Printer Functions, rychlejší Connect, opravy Wi-Fi a bezpečnosti, pauza u vršku Z už neujede níž.

</details>

---

## Bůža Bootloader
- **2.6.51:** na šířku, nové logo, ukazuje celé názvy souborů, úprava grafiky.
- ⚠ Nežádá potvrzení u nepodepsaných souborů, **a to ani od cajzlů**. Poškozený soubor hlásí pořád.
- **2.6.50:** ještě na výšku, naše logo.
- Podrobně: [`research/bootloader/LANDSCAPE.md`](research/bootloader/LANDSCAPE.md).

---

<details>
<summary>8.0.3, 8.0.2, 6.6.0, 6.4.2, 5.1.2, 4.3.1</summary>

## 8.0.3 (Prusa v8.0.3+17111)
- **buza3 / buzaR3 – VYDÁNO (`fw-8.0.3-buza3`):** délka os X/Y v menu, ±20 mm; ověřeno v simulátoru.
- **buza2 / buzaR2:** G-cody pro MK3.5 jdou tisknout, pro Connect zůstává MINI.
- **buza1 / buzaR1:** nové označení verzí.
- Z 6.6.0: ikony, logo, Experimental menu, deska bez sériového čísla nespadne.
- **Ignore Calibration** (výchozí vypnuto): bez průvodce kalibrací. Displej na šířku nebliká.
- ⚠ Uložené kroky X/Y přebijí build: po nahrání `-400` dej „Reset steps“.

## 8.0.2 – jen zkompilováno
- Nový základ, hodnoty přenesené **z 6.4.2**, ne z 6.6.0. Verze pro motory 0,9° má nižší limity.
- Crash detection vypnutá, selftest a teplotní ochrany podle kódu Prusy.
- ⚠ Návrat z 8.x na 6.x může smazat nastavení.

## 6.6.0 – ručně psaná
- **Vyšší proudy motorů:** X/Y 400, Z 600, E 450 mA. ⚠ V 9.2.0 nejsou (350, 450, 400).
- Rychlosti zpátky na 250 mm/s, po zavedení filamentu se vytlačí 40 mm (dřív 21), PINDA Z offset 0.
- Experimental menu vidět i v běžném buildu, vlastní ikony, logo a texty.
- Deska bez sériového čísla nespadne do modré obrazovky.
- ⚠ Selftest vždycky hlásí „passed“. Do 8.x a 9.x se to schválně nepřevzalo.

## 6.4.2 – ručně psaná
- **Rozměr 248 × 212 mm podle skutečné tiskárny** (250 narážel o 2 mm, 210 nedojel na konec). Z 210, 212 už naráží.
- Schválně pomalejší: X/Y 160 mm/s, zrychlení 900, jerk 6. Hledaly se falešné nárazy, nakonec se crash detection vypnula.
- Parkování Z 20 mm/s (5 bylo moc pomalé), homing X/Y bez StealthChopu.
- Chyba: po Cancel jelo Z hrozně pomalu (0,5 mm/s). Opraveno až v pozdější 6.4.2 a v 8.x, uložený konfigurák ji pořád má.
- 6.4.2.4: funguje Wi-Fi a Prusa Connect; pro motory 1,8°.
- Input shaper: X MZV 50 Hz, Y MZV 39 Hz.

## 5.1.2 – ručně psaná
- **Odladěné tady a platí dodnes:** PINDA 23, 5 mm, síť 21 × 21 (měří se 7 × 7), homing Z v bodě 36,5; 14, PID trysky a podložky MK3,
  max. teploty 305 / 125 °C, délky filamentu pro direct drive a ramming.
- Kroky X/Y 100 na mm, X od −1 a Y od −4 mm.
- Zmizelo „trrrr“ po homingu X a Y (vypnuté `MANUAL_X_HOME_POS`).
- ⚠ Teplotní ochrany čekají déle než u Prusy (tryska 60 s místo 20). Platí i v 9.2.0, důvod neznámý.

## 4.3.1 – ručně psaná, první
- MINI deska v rámu MK3: podložka 250 × 210, Z 210, směry X a Z obráceně, X homuje doleva.
- Extruder 133 kroků/mm, Z 400 kroků/mm, proud Z 450 mA pro dva motory. Platí dodnes.
- Krátké zavedení a vytažení filamentu, protože extruder sedí přímo na hlavě.
- Dvě verze, pro motory 1,8° a 0,9°. S jakým mikrokrokem se sestavily, z uloženého konfiguráku nejde poznat.

</details>

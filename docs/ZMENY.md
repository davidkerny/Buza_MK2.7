# Bůža MK2.7 – změny firmwaru

Nejnovější nahoře. Jen to hlavní; podrobnosti a měření: [`agent/HISTORY.md`](agent/HISTORY.md), rozhodnutí: [`agent/DECISIONS.md`](agent/DECISIONS.md).

- **Vydané je 9.2.0 buzaR3. Beta je buzaR4b10** ([`fw-9.2.0-buzaR4b10-beta1`](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b10-beta1)), jen `-200`. Všechny buzaR4 běžely jen na desce s displejem, celý tisk ještě žádná neudělala.
- **Od 9.2.0 je kód vibecoded (psaný AI), 4.3.1 až 6.6.0 jsou psané ručně.** Chyby od AI hledej od 9.2.0 dál.
- Odladěné hodnoty napříč verzemi (rozměry, proudy, PINDA, rychlosti): [`research/HODNOTY_VERZI.md`](research/HODNOTY_VERZI.md).

Označení: `9.2.0+17496.buzaR4b6-200` = verze Prusy + její build, `R` displej na šířku, `4` naše pořadí, `b6` testovací, `-200`/`-400` motory X/Y 1,8°/0,9°.

---

## 9.2.0 (Prusa v9.2.0+17496)

### buzaR4 – nové GUI, zatím beta
Do ostré verze chybí: skutečný tisk na celé tiskárně, build `-400`, bootloader 2.6.51 nahraný z bbf.

#### buzaR4b10 – BETA, `-200` běží na desce, 31. 12. 2026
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

#### buzaR4b9 – test, nahrazená b10
- **Preheat:** podrž knob na filamentu → Info (u vlastního Edit), Move to top, Reorder, Hide / Show, Back. Stejná bublina jako u souborů.
  Zapisuje do stejných míst jako Settings → Manage Filaments, starší verze 9.2.0 to přečtou.

#### buzaR4b8 – test, nahrazená b10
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

#### buzaR4b7 – test, `-200` běžela na desce (sestavení bez bzučáku), majitel ještě nezkoušel
- **Start 13,5 → 5,0 s. Pre-print i s náhledem 1,3 → 0,3 s. Seznam souborů do 0,2 s.** Změřeno na desce.
- Název souboru dvoubarevně: jméno bíle, údaje ze sliceru šedě. Rolování knobem končí na začátku i na konci.
- Preheat se otevře na zavedeném filamentu; studená tiskárna začíná na dlaždici Preheat. Hlavička domů hlásí „Preheating...“ a „Ready“.
- Firmware Update bez QR kódu, s odkazem na MK2.7. Live adjust Z a výměna filamentu mají hlavičku. Kratší texty.
- Na startu celá verze a proužek, který dojede. Back je trojúhelník z Print obráceně.
- V bbf je bootloader 2.6.51 (šesté sestavení). Instalaci z bbf ještě nikdo nezkusil.
- Oprava: domeček posunutý v b6 se do bbf nedostal, balení obrázků si změny nevšimlo.

#### buzaR4b6 – test, `-200` na desce potvrzeno
- Velký náhled se čte méně požadavky na flešku; než přijde, svítí „Loading...“.
- Při tisku knob za posledním nebo před prvním tlačítkem roluje názvem souboru.
- Spořič při tisku po 3 minutách (dřív 30 s), po dotištění už ne.
- Úvodní dlaždice „USB“ a zavedený filament (PETG). „So far“ místo „Elapsed“.
- Víc místa mezi ikonou a textem tlačítek a v dialogu zavádění.

#### buzaR4b5 – test, `-200` na desce potvrzeno
- G-code se otevře hned po kliknutí, náhled přijde nakonec. První pohyb pořád čeká na plnou tiskovou paměť.
- Obrázky v hlavičce se přeskakují: 611 → 99 kB čtení (model na PC, ne měření).
- Přípony .gcode/.bgcode se neukazují, seznam se jmenuje „USB“, čekací obrazovka píše jen, na co se čeká.
- Knob za tlačítkem Home už neotvírá velký náhled.

#### buzaR4b4 – test, `-200` na desce potvrzeno
- Náhledy prvních 6 souborů se čtou už na úvodní obrazovce, nikdy při tisku.
- Zaoblené náhledy a posuvník. Před tiskem „Time“ a váha pod „Material“.

#### buzaR4b3 – test, `-200` na desce potvrzeno (kromě „Change Filament“)
- Náhledy v seznamu se čtou na pozadí; dřív na každý čekal knob 23–232 ms (změřeno). Paměť na 11 náhledů (b4: 9).
- Ukážou se i větší náhledy 16×16, zmizela bílá čárka nad nimi.
- Posuvník v dlouhých menu, čtvrtý znak na klávesnici, menu Filament začíná na „Change Filament“.

#### buzaR4b2 – test, `-200` na desce
- Menu se kreslí jednou místo až třikrát: otevření asi 224 → 83 ms, překreslení po 20 ms.
- Volba `BUZA_BOOTLOADER_BIN` (vlastní bootloader v bbf), výchozí vypnutá.

#### buzaR4b1 – test, jen simulátor
- Úplně nové GUI na šířku: domů 6 dlaždic, tisk s náhledem, obrazovka před tiskem, náhledy v seznamu, patička na jeden řádek,
  Back vždy vlevo. Přesný popis: [`design/GUI_v2.md`](design/GUI_v2.md).

### buza3 / buzaR3 – VYDÁNO (`fw-9.2.0-buza3`), buzaR3-200 vyzkoušeno na tiskárně
- Menší stavové texty a patička, časy v rovině, varování se vejdou, žádné QR kódy.
- **Poslední verze na výšku.** Od buzaR4 jen na šířku.

### buza2 / buzaR2 – test, nevydáno
- **Délka os X/Y 100–600 mm = velikost tiskárny:** dojezd, homing, síť, tisková plocha, parkování, selftest.
- Oprava: pohyb za 248/212 mm se tiše zahodil. Logo BŮŽA na startu.
- Délka osy Y je největší **souřadnice**, ne dráha. Jak ji nastavit: [README 9.2.0](../BUZA_MK2.7_9.2.0/README.md#axis-length).

### buza1 / buzaR1 – první build, netestováno
- Přenesené všechny naše úpravy z 8.0.3.
- Z Prusy: menu Printer Functions, rychlejší Connect, opravy Wi-Fi a bezpečnosti, pauza u vršku Z už neujede níž.

---

## Bootloader 2.6.51 na šířku
Všechna sestavení mají stejné číslo, takže jedno za druhé vyměníš jen přes ST-Link a **se zálohou**. Poznají se podle sha256.
Podrobně: [`research/bootloader/LANDSCAPE.md`](research/bootloader/LANDSCAPE.md).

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

---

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

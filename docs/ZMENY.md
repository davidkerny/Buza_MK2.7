# Bůža MK2.7 – změny firmwaru

Nejnovější nahoře.

- **Vydané: 9.2.0 buzaR3. Beta: buzaR4b10** ([stáhnout](https://github.com/davidkerny/Buza_MK2.7/releases/tag/fw-9.2.0-buzaR4b10-beta1)).
- Od 9.2.0 je kód vibecoded (psaný AI), 4.3.1 až 6.6.0 jsou psané ručně.
- Podrobnosti a měření: [`agent/HISTORY.md`](agent/HISTORY.md). Odladěné hodnoty: [`research/HODNOTY_VERZI.md`](research/HODNOTY_VERZI.md).

`R` = displej na šířku, `b10` = testovací verze, `-200`/`-400` = motory X/Y 1,8°/0,9°.

---

## 9.2.0 (Prusa v9.2.0+17496)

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

---

## Bůža Bootloader
- **2.6.51:** na šířku, nové logo, ukazuje celé názvy souborů, úprava grafiky.
- ⚠ Nežádá potvrzení u nepodepsaných souborů, **a to ani od cajzlů**. Poškozený soubor hlásí pořád.
- **2.6.50:** Landscape orientace, naše logo.
- Podrobně: [`research/bootloader/LANDSCAPE.md`](research/bootloader/LANDSCAPE.md).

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

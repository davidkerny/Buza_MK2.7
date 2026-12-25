# Design Review: Bůža MK2.7 landscape UI (9.2.0 buzaR, 23. 12. 2026)

Podklady: screenshoty ze simulátoru (home, menu, Printing, náhled, Tune, Messages, varování, červené chyby) a fotky z tiskárny.
Použito: Steve Jobs design review, Refactoring UI. Apple HIG v nainstalovaných skillech není, zásady HIG (jasnost, hierarchie, konzistence, minimum prvků) beru z obecné znalosti.

**Verdikt:** NOT DONE, 5/10. Je to čisté a srovnané, ale pořád to vypadá jako Prusa MINI otočená na šířku, ne jako UI navržené pro 320×240.
**The One Thing:** během tisku na první pohled vědět, jak daleko je tisk a kdy skončí, a mimo tisk se ke všemu dostat do 2–3 kliknutí.

## Hlavní zjištění

1. **Flash je plná na 99,96 % a brzdí každou další úpravu.** Největší položky v GUI jsou fonty: 11x18 (16,8 kB), 9x16 (12,2 kB), 7x13 (7,8 kB). Font 9x16 („special“) se používá jen v hlavičce a na pár místech.
   → Návrh: v rot90 jen **2 velikosti písma** (13 px na vedlejší informace, 18 px na hlavní). Hierarchii dělat barvou (bílá / šedá), ne třetí velikostí. Tím vypadne font 9x16 a uvolní se **asi 12 kB** flash. Je to zároveň čistší typografie.
   → Prototyp ve větvi `ui-concept` (commit 59d09a81, jen přemapování `Font::special` na 7x13): flash **99,96 % → 98,62 %**, uvolněno ~12 kB. Přeloženo a změřeno; v simulátoru domovská obrazovka s hlavičkou 7x13 vypadá v pořádku (`concept_home_font.png`), na tiskárně neověřeno.
   → Mockup sloučené tiskové obrazovky: `concept_printing.png` (kreslený v Pythonu, ne z firmwaru).

2. **Tisková obrazovka ukazuje všechno stejně hlasitě.** Název souboru, progress bar, %, dva časy a tři tlačítka mají podobnou váhu. Nejdůležitější údaj (kdy to skončí) je malým písmem uprostřed.
   → Návrh: **z náhledové obrazovky udělat hlavní tiskovou obrazovku.** Vlevo obrázek, vpravo velká % a progress bar, pod tím „zbývá 25 min“ a malým šedým „hotovo ve 14:35“. Tlačítka Tune / Pause / Stop se ukážou až po otočení knobem a po 10 s zmizí. Jedna obrazovka místo dvou, žádné přepínání.

3. **Hlavička je přeplněná.** „BUZA MK2.7 9.2.0+17496“ na každé obrazovce: verze patří do Info, ne do hlavičky.
   → Návrh: na domovské obrazovce jen „BŮŽA MK2.7“, v menu jen název menu. Ikony stavu (Connect, Wi-Fi, USB) zůstanou vpravo.

4. **Footer má 5 údajů v různých barvách a ikonách**, i když potřebuješ hlavně teplotu trysky a podložky.
   → Návrh: výchozí footer **jen tryska + podložka**, jeden řádek. Z, rychlost a filament jen během tisku nebo v Tune. To dá menu ještě jeden řádek navíc.

5. **Barvy nejsou konzistentní.** Položka Hardware v Tune je zelená, ikony mají každá jiný odstín, progress bar je oranžový, fokus světle modrý.
   → Návrh: jedna akcentní barva (oranžová Bůža) pro fokus i progress, všechno ostatní bílá / šedá na tmavém pozadí. Zelenou nechat jen pro „hotovo“.

6. **Červené chybové obrazovky mají velkou prázdnou díru** a text začíná nahoře u hlavičky.
   → Návrh: velký nadpis (např. „Thermal runaway“), jedna věta co se stalo, jedna věta co udělat, dole malým šedým kód chyby a verze. Odkaz prusa.io jen jako krátký kód (prusa.io/12202), bez „More details at“.

7. **Varovná okna (Heating disabled…)** jsou teď v pořádku. Jen tlačítko OK by mohlo být vycentrované a menší.

8. **Domovská obrazovka**: 6 velkých dlaždic je dobré pro knob. Ikony jsou ale každá jiného stylu (Kernyho ikony vs. Prusa).
   → Návrh: sjednotit ikony na jeden styl (obrys, jedna barva), popisek pod ikonou šedý, u fokusu bílý.

9. **Messages**: dlouhý výpis bez času. Návrh: poslední zpráva nahoře, starší šedě.

10. **Rychlost**: neměřil jsem. Podezření: celé překreslení obrazovky při změně fokusu a velké QOI ikony 64×64. Ověřit na tiskárně (jak rychle reaguje knob v menu) dřív, než se do toho pustíme.

## Cut list (co vyhodit)
- verze v hlavičce
- font 9x16
- „More details at“ na chybových obrazovkách
- Z / rychlost / filament ve footeru mimo tisk
- samostatná tisková obrazovka (sloučit s náhledem)
- diagnostika displeje přes SWD (`buza_lcd_dbg`), už není potřeba

## Navrhované pořadí
1. Dvě velikosti písma (uvolní ~12 kB, bez toho se nedá dělat nic dalšího)
2. Jedna akcentní barva + čistší hlavička
3. Sloučená tisková obrazovka s náhledem
4. Footer jen 2 teploty
5. Červené obrazovky
6. Ikony (potřebuju od tebe nebo od Kernyho, jestli chceme nový styl)

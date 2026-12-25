# Design brief: Bůža MK2.7 rot90 UI ve stylu PrusaSlicer 3.0 (320×240, knoflík)

Stav 24. 12. 2026. Návrh, nic z toho není ve firmware. Mockupy jsou pixelově přesné (320×240, RGB565, skutečné FW bitmapové fonty 7x13 a 11x18 z `src/module/gui/font_data/png`, skutečný náhled z `sim/gcode/BUZATEST.gcode`): `out/docs/mockups/` (`*_1x.png` 1:1, `*_3x.png` zvětšené NEAREST, přehled je v `contact_sheet.png`, generátor `render_mockups.py`). Referenční screenshoty PS3 už v repu nejsou (složka design_refs smazána), URL jsou na konci.

## 1. Co je PrusaSlicer 3.0 doopravdy (ověřeno)

- **Verze:** první veřejný preview je 3.0.0-alpha11 z 1. 9. 2026, UI je přepsané od nuly. Výchozí je tmavý motiv, světlý je navíc. Nástroje jsou nahoře, scene browser vlevo a kontextový pravý panel vpravo. [blog][blog] [alpha11][a11]
- Styl platí jednotně i pro dialogy ve scéně: *„styling is now applied even to in-scene dialogs … much more consistent“*. [alpha11][a11]
- Úplně vlevo je úzký sidebar Slicing / Connect / Printables (ikona + popisek, aktivní položka modře podbarvená). [3dprint][3dp] [lightning][ls] Vidět je i na `design_refs/ps3_main_window_multibed.jpg`.
- 3.0.0-beta1 vyšla 16. 12. 2026 (MCP server, správa presetů). Vizuální změny proti alfě v poznámkách nejsou. [beta1][b1]
- **Barvy, přesně ze zdrojáku** `src/slic3r-shared/src/Slic3r/App/Theme.cpp`, master `e45e1e9` z 16. 12. 2026 [theme][theme]:
  - `WindowBg` (27,27,27) = **#1B1B1B**, `WindowBgAlternate` (41,41,41) = **#292929** (karty, pole, tlačítka), ImGui `PopupBg` 0.08 = **#141414**.
  - `Text` 0.90 = **#E6E6E6**, disabled 0.50 = **#808080**.
  - `AccentPrimary` (223,93,45) = **#DF5D2D**. Je to Prusa oranžová a používá se jen na hlavní akci (tlačítko Slice/Continue, zavírací ×, rámeček vybrané podložky).
  - Tlačítko ve stavu „active/selected“ je (54,73,117) = **#364975**, tlumená modrá. **Výběr a focus jsou v PS3 modré, ne oranžové.** Je to vidět na vybraném řádku, vybrané kartě i na položce dropdownu, viz `design_refs/ps3_preferences.jpg` a `ps3_workflow_cards.jpg`.
  - `AccentSecondary` = #527AD6, `Error` = #C92E24, `Success` = #24A645, `Warning` = #FFC107, `NavCursor` (focus při ovládání klávesnicí) = #4296FA.
  - Hover/disabled stavy vznikají násobením jasu (×1.2, ×1.5, ×0.8), nejsou to zvláštní barvy.
- **Zaoblení** je ve výchozím stavu 5 px (`Yoga/Rectangle.hpp`: `m_rounding = 5.f`). Tlačítko má padding 4 a gap 5 (`RectangleButton.cpp`). [rect][rect] [rbtn][rbtn]
- **Písmo** je Inter (`resources/fonts/Inter-*.ttf`, Noto jako fallback), v Preferences výchozí 11 pt. Nadpisy sekcí jsou tučné, popisky mají velké jen první písmeno, verzálky se nepoužívají. [tree][tree] Na screenshotu: `ps3_preferences.jpg`.
- **Vzhled podle screenshotů** z blogu ([blog][blog], uloženo v `design_refs/`):
  - Ploché tmavé panely bez stínů, oddělené jen odstínem (#141414 / #1B1B1B / #292929) a 1px linkami #393939.
  - Řádky „label vlevo, hodnota vpravo“, chevrony ›.
  - Hodně vzduchu, žádné rámečky kolem obsahu.
  - Ikony jsou tenké bílé linky, oranžová se používá střídmě.
- **Prusa Connect (nový local-first, beta 11–12/2026)** sdílí stejnou logiku [connect][cn] [tokens][tok]:
  - písmo Inter;
  - radius badge 2, button 6, card/input 8, dialog 10 px, nic nesmí mít větší zaoblení než dialog, pilulky jsou zakázané;
  - oranžová má odstín 37.8° (OKLCH), šedé jsou mírně studené (odstín 277.7°);
  - zakázané je měnit šířku rámečku při hoveru (stav se ukazuje barvou).
- **Firmware tiskáren (Core One/MK4 6.5.x):** release notes zmiňují jen *„Redesigned error screens (BSOD/RSOD) … calmer“*. [6.5.1][fw651] Že by UI tiskáren převzalo jazyk PS3, **jsem neověřil**: nenašel jsem žádný screenshot ani poznámku.

## 2. Apple HIG převedené na 320×240 a knoflík

Stránky developer.apple.com se renderují přes JS a extraktor z nich text nevytáhl. Zásady níže jsou proto z obecné znalosti HIG, odkazy uvádím pro dohledání: [focus][hig-focus], [accessibility][hig-a11y], [Digital Crown][hig-crown], [Live Activities][hig-live], [progress][hig-prog]. Kontrastní pravidlo je ověřené z WCAG 2.2 SC 1.4.3: 4.5:1, velký text 3:1. [wcag][wcag]

- **Hierarchie místo dekorace.** Na obrazovce je jedna hlavní informace. Při tisku je to „kolik zbývá“ (UI review: The One Thing). Ostatní je sekundární šedá. Hierarchii dělá barva (bílá / šedá / akcent) a pozice, ne třetí velikost písma.
- **Deference.** Obsah (náhled modelu) dostane největší plochu. Chrome (hlavička, patička) je tichý, bez rámečků a podkladů.
- **Konzistence.** Jedna mřížka (okraj 8 px), jeden radius (5 px), jedna barva focusu na všech obrazovkách.
- **Focus pro knoflík** (tvOS focus engine / watchOS Digital Crown): vždy je fokusovaný právě jeden prvek a pozná se do 0,5 s z 1 m.
  - Focus = **plná výplň #364975 + bílý text**. Nepoužívat jen tenký rámeček nebo jen změnu barvy textu.
  - Pořadí focusu kopíruje čtení: zleva doprava, shora dolů. Otočení knoflíkem vpravo = další prvek.
  - Žádný prvek nemá focus „schovaný“ (dnešní virtuální položka za Stop pro obrazovku s náhledem je proti HIG; nahradí ji karta s náhledem přímo na obrazovce Tisk).
- **Destruktivní akce** (Stop) má červený text #E94E44, ne červenou výplň. Výplň dostane jen při focusu, a to modrou jako vše ostatní.
- **Progress jako Live Activity:** velké „25 min left“, lineární pruh 6 px s plným zaoblením a procenta jako doplněk v akcentu. Stavová hláška („Waiting for hotend“) nahrazuje sekundární řádek a nic nepřekrývá.
- **Kontrast:** text proti pozadí ≥ 4.5:1, ikony a pruhy ≥ 3:1. Čísla jsou spočítaná po kvantizaci na RGB565, viz tabulka níže.

## 3. Tvrdá omezení (platí pro každý návrh)

- **Displej:** 320×240, RGB565, ovládání jen knoflíkem (žádný dotyk → cíle mohou být malé, rozhoduje viditelnost focusu).
- **Písmo:**
  - Jen dvě bitmapová písma: **7x13 (`Font::small`)** a **11x18 (`Font::normal`)**. `Font::special` je ve větvi `ui-concept` přemapovaný na 7x13 a ušetří 12 kB.
  - Obě jsou monospace (LiberationMono) se **4bit vyhlazováním** (16 úrovní, `display::GlyphPalette`). Text je tedy vyhlazený proti zadané barvě pozadí. Musí se proto kreslit se správnou `back color`, jinak vzniknou okraje.
  - Jiné velikosti nejsou. Velké číslo (např. 32 px) jde udělat dvěma způsoby:
    - nový font `Font(18, 32, 'regular', 'digits')` v `font.py` (zdroj se vygeneruje z `LiberationMono-bold_30x53.png`): 16 znaků × 288 B ≈ **4,6 kB MCU flash**;
    - sada QOI obrázků číslic v **xflash** (MCU flash stojí jen kreslicí kód, ~0,2–0,5 kB).
- **Kreslení:**
  - K dispozici je `fill_rect`, `draw_line`, `draw_rect`, **`draw_rounded_rect(rect, back, front, cor_rad, flags)`** (zaoblení už ve FW je, menu ho používá s r = 5) a QOI obrázky.
  - QOI se kreslí s alfou smíchanou proti `back_color` (`st7789v_draw_qoi_ex` → `Color::mix`). Průhledná ikona na kartě tedy funguje, pokud widget předá barvu karty.
  - Obecné alfa blendování vrstev není, stíny ani rozmazání nejsou.
- **Flash:**
  - MCU flash rot90 je obsazená na 99,96 %. Po zrušení fontu 9x16 se uvolní ~12 kB, víc ne.
  - Prioritou jsou změny barev a rozměrů (konstanty, 0 B), potom přeskládání widgetů. Nové fonty jen pokud se vyplatí.
  - **Obrázky (ikony, číslice) jsou v externí xflash**, ne v MCU flash: `qoi.data` má dnes 142 kB. Volné místo v oddílu resources jsem neověřil.
- **Rozložení:** hlavička 24 px (y 0–23), patička 36 px (y 204–239, 2 řádky po 16 px), tělo y 24–203 = 180 px.
- **Náhled:**
  - FW kreslí náhledy v nativní velikosti, neškáluje. Každá velikost náhledu = nový řádek v `thumbnails` tiskárenského profilu slicu (QOI), např. `16x16/QOI, 120x120/QOI, 220x124/QOI, 240x240/QOI`.
  - Hledání nové velikosti v G-kódu je malá změna FW (GCodeInfo).
- **Pravidlo projektu:** jen vizuální změny (rects, barvy, fonty, viditelnost), vše za `#if BUZA_ROT90`. Akce tlačítek, bezpečnost i ohřevy zůstávají beze změny.

## 4. Design tokens

Hodnoty jsou zvolené tak, aby po kvantizaci na RGB565 zůstaly stejné, nebo se posunuly o ≤ 3 jednotky. Kontrast je spočítaný z barev po kvantizaci.

| Token | Hex (24bit) | RGB565 | Zobrazí se | Kontrast / použití |
|---|---|---|---|---|
| `bg` pozadí | #101010 | 0x1082 | #101010 | PS3 popup #141414 / okno #1B1B1B |
| `surface` karta, tlačítko | #202020 | 0x2104 | #212021 | 1.2:1 vůči bg (tonální, jako PS3) |
| `surface2` dráha pruhu | #303030 | 0x3186 | #313031 | |
| `divider` linka 1 px | #2C2C2C | 0x2965 | #292C29 | PS3 #393939 je na tak malé ploše moc výrazná |
| `focus` výplň focusu | #364975 | 0x324E | #314973 | = PS3 „Button active“. 2.1:1 vůči bg, 1.8:1 vůči surface |
| `text` primární | #E6E6E6 | 0xE73C | #E7E7E7 | 15.4 (bg), 13.1 (surface), 7.3 (focus) |
| `text2` sekundární | #9C9C9C | 0x9CF3 | #9C9E9C | 7.1 (bg), 6.0 (surface); **na focusu 3.3 → při focusu přepnout na `text`** |
| `text3` disabled | #808080 | 0x8410 | #848284 | 5.0 (bg) |
| `accent` | #DF5D2D | 0xDAE5 | #DE5D29 | 5.2 (bg): pruh, % a jediná primární akce |
| `warn` | #FFC107 | 0xFE00 | #FFC300 | 11.8: stavové hlášky „Waiting…“, „Heating…“ |
| `error` výplň | #C92E24 | 0xC964 | #CE2C21 | 3.6: jen výplň s bílým textem (červené obrazovky, chyby) |
| `error_text` | #E94E44 | 0xEA68 | | 4.5 na surface: text „Stop“ |
| `ok` | #24A645 | 0x2528 | #21A642 | stav OK, ustálený ohřev |
| `info` | #527AD6 | 0x53DA | #5279D6 | chladnutí (místo dnešního COLOR_AZURE) |

- **Mřížka:** okraj obrazovky 8 px, mezery 4 / 8 / 12 / 16 px. Mezi bloky 8, uvnitř karty 8, mezi řádky textu 2–4. Žádné liché odsazení „od oka“.
- **Radius:** **5 px** všude (PS3 default, FW `draw_rounded_rect`). Výjimka je pruh 6 px s radiusem 3 (pilulka), Connect pilulky zakazuje jen pro badge. Náhled je na kartě se stejným radiusem 5.
- **Focus:** výplň `focus` + text `text`. Neaktivní tlačítko nebo dlaždice má výplň `surface` a stejný rozměr, focus tedy nic neposouvá. Řádek menu bez focusu nemá podklad. Bílý podklad focusu (dnešní `MenuColorFocusedBack = COLOR_WHITE`) zmizí.
- **Oddělení:** tonální (bg / surface) a jedna linka nad patičkou. Žádné rámečky kolem obsahu ani kolem náhledu (předchozí mockup s rámečkem byl zamítnutý).
- **Ikony:** 16×16 jen v menu, patičce a hlavičce. Na Home nová sada 48×48 v čistě bílé lince s oranžovým akcentem, na průhledném pozadí. Jde o assety v xflash, MCU flash ~0 B.
- **Mapování na FW:** `GuiDefaults::ColorBack`, `MenuColorFocusedBack`, `ColorSelected`, `COLOR_BRAND`, barvy stavů ohřevu ve `footer_items_heaters.hpp`. Přepis konstant stojí 0 B.

## 5. Typografie (jen 2 fonty)

- **11x18 (normal):** název souboru, hlavní hodnota („25 min left“), popisky řádků menu, texty tlačítek s výškou ≥ 28 px. Nejvýš 2 různé řetězce v normal na jedné „kartě“.
- **7x13 (small):** hlavička, patička, sekundární popisky („Elapsed“, „Printing“), hodnoty vpravo v menu, stavové hlášky, tlačítka s výškou < 28 px.
- **Pořadí:** hierarchie = velikost × barva: normal+`text` > small+`text` > small+`text2`. Akcent jen na jedno číslo na obrazovce (%).
- **Text:** psát Sentence case („Remaining time“), žádné VERZÁLKY ani výpustky „PRINTING …“ v hlavičce.
- **Zarovnání:**
  - Čísla vpravo zarovnat k pravému okraji 312.
  - Popisky vlevo k levému okraji bloku.
  - Účaří textů v jednom řádku sjednotit: small vedle normal = y_small = y_normal + 4, tím se zarovnají spodní hrany.
- **Délky (monospace):** šířka 312 px pojme 28 znaků normal nebo 44 znaků small. Delší texty zkrátit znakem „…“, nikdy nezalamovat uprostřed čísla.
- **Kreslení:** vždy kreslit s `back color` = barva podkladu (karta / focus / bg), kvůli 4bit vyhlazení.

## 6. Obrazovky (souřadnice x, y, w, h v px)

### Hlavička (všechny obrazovky), mockup v každém PNG
- Podklad `bg`, výška 24, bez linky.
- Ikona 16×16 na (8, 4), titulek small `text` na (30, 6), např. „Printing“, „Settings“, „BUZA MK2.7“.
- Stavové ikony vpravo: USB 20×16 na (292, 4), LAN 16×16 na (268, 4), další vždy o 24 px vlevo.
- Pokud se drží uživatelův dnešní posun (HeaderPadding top 1), platí celé o 3 px výš (ikona y 1, text y 3).

### Patička 2 × 4 položky
- Linka `divider` 1 px na y 204 přes celou šířku. Řádky na y **206** a **224** (16 px, dnešní FooterPadding {4,2,4,0} + LinesSpace 2 platí beze změny).
- Sloupce x = **8, 86, 164, 242** (rozestup 78). Ikona 16×16 na x, text small na x+20, y+2. Na text zbývá 54 px = 7 znaků („215/215“, „60/60“, „100%“).
- Barva textu `text`, při ohřevu `accent`, při chladnutí `info`, nepoužitý nebo vypnutý prvek `text2` (např. „0%“ ventilátor).
- Obsah řádku 1: tryska · podložka · Z · rychlost. Obsah řádku 2: filament · ventilátor tisku · ventilátor hotendu · filament senzor. Navazuje to na experiment `BUZA_FOOTER=2x4` ve větvi footer-mockup.
- Formát hodnot: bez „°C“ (jednotka je zřejmá z ikony), cíl jen při ohřevu „215/215“, jinak „215°“. Vejde se to do 7 znaků.

### Home (6 dlaždic), `mockups/home_3x.png`
- Mřížka 3 × 2. Dlaždice **96×78**, x = 8 / 112 / 216, y = **32 / 118**, mezery 8, nahoře, dole i po stranách 8.
- Dlaždice má `surface`, radius 5. Focus = výplň `focus`.
- Ikona 48×48 na (x+24, y+8), popisek small `text` vycentrovaný, y+59. Odsazení ve dlaždici: 8 nahoře, 3 mezi ikonou a textem, 6 dole.
- Ikony: dnešní 64×64 mají zapečený šedý (normal) a bílý (focused) čtverec. Mockup používá dnešní glyfy s vyklíčovaným pozadím zmenšené na 48 px, to je náhrada. Finálně nakreslit 6 ikon 48×48 jako průhledná PNG (bílá linka 3 px + oranžový detail).
  - Pokud widget předá jako back color barvu dlaždice, stačí jedna varianta pro normal i focus. **Neověřeno v kódu**, jinak se PNG zkopíruje do `_focused`.
  - Disabled = šedá `text3`.
- Logo se nezobrazuje (stejně jako dnes), v hlavičce je „BUZA MK2.7“.
- Varianta bez nových ikon (tvOS styl): dnešní 64×64 glyfy bez popisků, název fokusované dlaždice v hlavičce. Ušetří práci s ikonami, ale zhorší orientaci. Nedoporučuju.

### Seznam / menu, `mockups/menu_3x.png`
- 6 řádků po **30 px**, řádek k: y = 24 + 30·k.
- Focus: rounded rect (4, y+1, 312, 28) r 5, výplň `focus`.
- Ikona 16×16 na (12, y+7). Popisek normal na (36, y+6). Hodnota small vpravo zarovnaná k x 308, y+8, barva `text2` (při focusu `text`).
- Oddělovač 1 px `divider` od x 36 do 316 na horní hraně řádku (iOS inset separator). Vedle fokusovaného řádku se nekreslí.
- Scrollbar (pokud je) 2 px `surface2` u pravého okraje x 317.

### Tisk: varianty (všechny s náhledem, všechny s 2×4 patičkou)

**A – „Karta“ (doporučená)**, `printing_A_card_3x.png`, `printing_A_card_waiting_3x.png`
- **Náhled 120×120** QOI na kartě (8, 32, 120, 120), karta `surface` r 5, bez rámečku. Slicer: přidat `120x120/QOI`.
- Pravý sloupec x 140–312 (172 px = 15 znaků normal / 24 znaků small):
  - (140, 32) název souboru, normal `text`, zkrácený „…“;
  - (140, 52) **stavová hláška**, small: normálně „Printing“ `text2`, při „Waiting for hotend / Dwelling / Probing…“ `warn`. Hláška tu nahrazuje řádek, nic nepřekrývá;
  - (140, 87) „25 min left“ normal `text` + vpravo „37%“ normal `accent` (zarovnané k 312);
  - pruh (140, 111, 172, 6) r 3, dráha `surface2`, výplň `accent`;
  - (140, 139) „Elapsed“ small `text2` + „14 min“ small `text` vpravo. Spodní hrana 152 lícuje se spodkem náhledu.
- Mezery ve sloupci jsou symetrické (22 px nad hlavním řádkem i pod pruhem).
- Tlačítka: 3 × (96×32) na y **164**, x = 8 / 112 / 216, r 5, text normal na střed. Neaktivní `surface`, focus `focus`. „Stop“ text `error_text`.
- Konec těla 196, 8 px nad patičkou.
- Čas konce „hotovo 14:35“ jen pokud FW zná čas (NTP). Tak se dá vyměnit za „Elapsed“.
- Proti dnešku: zmizí 64×64 ikonová tlačítka, nová jsou textová přes `draw_rounded_rect`. Náhled se kreslí stávajícím kódem pro náhledy na nové pozici.
- Odhad MCU flash: +0,5–1,5 kB. **Neměřeno.**

**B – „Velký náhled“**, `printing_B_hero_3x.png`
- **Náhled 160×160** na kartě (8, 32, 164, 164), slicer `160x160/QOI`.
- Pravý sloupec x 184–312 (128 px = 11 znaků normal):
  - (184, 32) název normal; (184, 52) stav small;
  - (184, 74) „37%“ normal + „25m“ vpravo;
  - pruh (184, 96, 128, 6);
  - (184, 108) „Elapsed / 14m“ small.
- Tlačítka jako seznam ve stylu polí pravého panelu PS3: 3 řádky (184, 128 + 24k, 128, 20), small, r 5. Konec 196, lícuje se spodkem náhledu.
- Plus: nejvíc obrazu. Minus: názvy souborů do 11 znaků, časy jen zkráceně (25m), tlačítka 20 px vysoká.

**C – „Glance“ (watchOS / Live Activity)**, `printing_C_glance_3x.png`
- **Náhled 96×96** (8, 32, 96, 96), slicer `96x96/QOI`.
- (116, 32) název normal. (116, 60) **„37%“ vlastní číslice 18×32**: nový font 4,6 kB MCU flash, nebo QOI číslice v xflash.
- Vpravo „25 min“ normal na (312↤, 74), pod tím „remaining“ small na y 96.
- (116, 110) stavová hláška small `warn`.
- Pruh přes celou šířku (8, 140, 304, 6). (8, 152) „Elapsed 14 min“ small `text2`.
- Tlačítka 3 × (96×24) na y 172, small.
- Plus: největší čitelnost postupu z dálky. Minus: nový asset nebo font a nejmenší náhled. Číslice v mockupu jsou zmenšené z FW zdroje `LiberationMono-bold_30x53.png` jako náhrada, nejsou to finální glyfy.

**Doporučení:** A. Má nejlepší poměr čitelnost / náhled / cena, nepotřebuje nové fonty a je to přímý překlad PS3 karty a pravého panelu. Pokud bude flash po zrušení 9x16 stačit, dá se později přidat velké číslo z C místo „25 min left“.

## 7. Pořadí prací (od nejlevnějšího)
1. Zrušit font 9x16 (větev `ui-concept`, −12 kB).
2. Barvy: tokeny do `GuiDefaults`/`color.hpp` pod `#if BUZA_ROT90` (0 B), focus menu na modrou, pozadí #101010.
3. Patička 2×4 + formát hodnot.
4. Obrazovka Tisk A (náhled 120×120 + textová tlačítka) + přidat velikost náhledu do slicer profilu.
5. Home: nové ikony 48×48 (xflash) + dlaždice.
6. Až potom zvážit velké číslice (C).
- Po každém kroku sim screenshot a foto z tiskárny. **Tmavé šedé (#101010 / #202020) ověřit na skutečném panelu MINI:** při pohledu z úhlu mohou splynout. Záložní řešení je bg #000000 a surface #282828.

## 8. Neověřeno / otevřené
- Jestli UI tiskáren (Core One/MK4 6.5.x) převzalo jazyk PS3: žádný důkaz jsem nenašel.
- Rozestupy PS3 mimo radius 5 a padding 4 / gap 5 jsem v kódu nedohledal. Mřížka 8 px je můj návrh.
- Text Apple HIG nebyl staženitelný (JS stránky). Zásady jsou z obecné znalosti, odkazy jsou pro kontrolu.
- Volné místo v xflash oddílu resources, jedna varianta ikony pro focus i normal (předání back color), cena textových tlačítek a nové velikosti náhledu v MCU flash: vše neměřeno.
- Testovací náhled v BUZATEST je syntetický (kostka s 1px šedým rámečkem, ten jsem v mockupu odstranil). Skutečný render slicu bude vypadat jinak.

[blog]: https://blog.prusa3d.com/prusaslicer-3-0-preview-built-for-the-future-of-3d-printing_137672/
[a11]: https://github.com/prusa3d/PrusaSlicer/releases/tag/version_3.0.0-alpha11
[b1]: https://github.com/prusa3d/PrusaSlicer/releases/tag/version_3.0.0-beta1
[theme]: https://github.com/prusa3d/PrusaSlicer/blob/e45e1e9d08781ef3aac1bfaed6af4be1e14b23fb/src/slic3r-shared/src/Slic3r/App/Theme.cpp
[rect]: https://github.com/prusa3d/PrusaSlicer/blob/e45e1e9d08781ef3aac1bfaed6af4be1e14b23fb/src/slic3r-app-yoga/include/Slic3r/App/Yoga/Rectangle.hpp
[rbtn]: https://github.com/prusa3d/PrusaSlicer/blob/e45e1e9d08781ef3aac1bfaed6af4be1e14b23fb/src/slic3r-app-yoga/src/Slic3r/App/Yoga/RectangleButton.cpp
[tree]: https://github.com/prusa3d/PrusaSlicer/tree/e45e1e9d08781ef3aac1bfaed6af4be1e14b23fb/resources/fonts
[3dp]: https://3dprint.com/331710/prusaslicer-3-0-gets-a-major-overhaul/
[ls]: https://lightning-studio.org/blog/prusaslicer-3-0-preview-what-changed/
[cn]: https://github.com/prusa3d/prusa-connect/blob/HEAD/packages/svelte/src/styles/tokens.css
[tok]: https://deepwiki.com/prusa3d/prusa-connect/5.3-styling:-tailwind-theme-and-design-tokens
[fw651]: https://forum.prusa3d.com/forum/prusa-core-one-l-general-discussion-announcements-and-releases/6-5-1-firmware-for-prusa-core-one-l/
[hig-focus]: https://developer.apple.com/design/human-interface-guidelines/focus-and-selection
[hig-a11y]: https://developer.apple.com/design/human-interface-guidelines/accessibility
[hig-crown]: https://developer.apple.com/design/human-interface-guidelines/digital-crown
[hig-live]: https://developer.apple.com/design/human-interface-guidelines/live-activities
[hig-prog]: https://developer.apple.com/design/human-interface-guidelines/progress-indicators
[wcag]: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

Screenshoty PS3 (zdroj: blog výše, assets.prusa3d.com): `design_refs/ps3_main_window_multibed.jpg` (060a923f…), `ps3_right_panel_printers.jpg` (0d858669…), `ps3_workflow_cards.jpg` (4393f079…), `ps3_preferences.jpg` (c0e86839…), plné URL `https://assets.prusa3d.com/cdn-cgi/image/width=1440,quality=85,format=auto/<id>.png`.

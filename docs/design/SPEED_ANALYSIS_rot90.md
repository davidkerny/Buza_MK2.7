# Rychlost GUI – fw_9.2.0_rot90 (MINI, ST7789 na šířku) – analýza z kódu

Strom `fw_9.2.0_rot90` (větev rot90, HEAD a18b928f), build `build_920rot_gui`. Jen čtení kódu: nic se nezměnilo ani nebuildilo a na tiskárně se nic neměřilo.
**Všechny časy jsou ODHADY:** spodní mez počítaná jen z bajtů přenesených po SPI při 21 MHz (2,625 kB/ms). Čas CPU (dekódování QOI, glyfy) a režie RTOS v nich nejsou. Skutečné ms je potřeba změřit (viz bod 0).

## Shrnutí
- **SPI je na maximu a nic dalšího se z něj nevymáčkne.** Displej sedí na SPI2 (PB10/PC3, AF5). SPI2 je na APB1 = 168/4 = 42 MHz a s předděličkou /2 jede na 21 MHz, což je strop SPI2 na F407 (`src/device/stm32f4/peripherals.cpp:661`, `core_init.cpp:34`). ST7789 sice zvládne zápis až 62,5 MHz, jenže limit je na straně MCU. Na SPI1 (APB2, 42 MHz) se přepnout nedá, protože piny jsou zadrátované na SPI2. Celá obrazovka 320×240×2 B = 153,6 kB tak trvá nejméně **58,5 ms** (max. ~17 fps při překreslení všeho).
- DMA už se používá (DMA1_Stream4, `hal_msp.cpp:677`, `st7789v.cpp:227-238`, přenosy > 4 B). Režie jednoho přenosu (CASET/RASET/RAMWR v pollingu + 2× osSignalWait) vychází odhadem na 2–5 % (1920 B ≈ 0,73 ms dat). Větší buffer by tedy pomohl jen o jednotky procent a stál by RAM.
- **Softwarová transpozice na tiskárně neběží.** `BUZA_ROT90_SWEMU` je jen pro simulátor (`CMakeCache: BUZA_ROT90_SWEMU:BOOL=OFF`, v compile_commands je jen `BUZA_ROT90=1`). Na tiskárně jde `st7789v_cmd_caset/raset/ramwr` rovnou do nativních příkazů (`st7789v.cpp:413-425`) a otočení dělá řadič přes MADCTL 0xA0 (MV). Rot90 proto nemá žádnou ztrátu na pixel oproti portrétu. Buffer je dokonce o něco větší (320×3×2 = 1920 B místo 1440 B).
- **Jediná skutečná rezerva je v přepisování stejných pixelů vícekrát (overdraw).** Při otevření menu odejde po SPI ~580 kB, i když užitečných je 153,6 kB, tedy zhruba 3,8× víc. Na položce menu se pozadí pod textem kreslí dvakrát. To se dá opravit levně a s malým rizikem.

## Pořadí návrhů (podle zisku/rizika)

| # | Co | Soubor:řádek | Odhad zisku | Riziko | Flash |
|---|----|--------------|-------------|--------|-------|
| 0 | Nejdřív změřit | – | – | žádné | ±0 B (přepoužít `buza_lcd_dbg`) |
| 1 | Obrazovka menu nevyplňuje pozadí pod hlavičkou/menu/patičkou | `window_frame.cpp:185-187`, `window.cpp:388-395`, `screen_menu.hpp:10-40` | otevření menu −58 ms | nízké | ~+60–100 B |
| 2 | `WindowExtendedMenu` nevyplňuje svůj rámeček (menu si ho kreslí celé samo) | `window_menu_adv.hpp:29` | otevření menu −44 ms | nízké | ~+10–40 B |
| 3 | Položka menu: zaoblený obdélník jen vlevo a vpravo od labelu | `i_window_menu_item.cpp:287-289` | krok knobem 27→15 ms, scroll o stránku 82→44 ms | nízké až střední | ~+40–80 B |
| 4 | `GUI_DELAY_REDRAW` 40 → 20 ms | `gui.cpp:69` | odezva až o 20 ms rychlejší (smysl má hlavně po bodě 3) | nízké | 0 B |
| 5 | Diagnostika `buza_lcd_dbg` do .bss nebo pryč | `st7789v.cpp:432-449, 534-547, 582-589` | rychlost 0 (ušetří flash) | žádné | **−240 B** (.bss) / ~−400 B (smazat) |
| 6 | QOI: přeskočit `Color::mix` při alpha 255 a `apply_rop` při prázdném rop | `st7789v.cpp:843-847` | odhad ~0,3–0,8 ms na ikonu 64×64 | nízké | ~+30 B |
| 7 | QOI: double-buffer (dekódovat do jedné půlky během DMA druhé) | `st7789v.cpp:806-858`, `227-238` | odhad ~1,5–3 ms na ikonu 64×64 | střední | ~+150–250 B |

Odhad pro otevření menu po bodech 1+2+3: **~222 ms → ~82 ms jen za SPI** (6 položek, hlavička a patička beze změny). U hlavních bodů zbytek zabere CPU na text. Skutečný poměr bez měření neznám.

## Podrobně

### 0) Měření (doporučuju jako první krok)
Kolem `Screens::Access()->Draw()` v `gui.cpp:157` dát `DWT->CYCCNT` (nebo `ticks_us()`) a ukládat poslední a max. čas kreslení. Totéž kolem `st7789v_draw_qoi_ex`. Výsledky zapisovat do existující struktury `buza_lcd_dbg` místo ringu MADCTL (ring už úkol splnil) a číst je přes SWD stejně jako minule (`pyocd ... savemem`). Při stejné velikosti struktury je to flash-neutrální. Teprve tím se potvrdí, jestli je úzké hrdlo SPI (jak předpokládám), nebo CPU. TEST build, nevydávat.

### 1) Pozadí obrazovky menu se kreslí zbytečně
- **Teď:** `window_frame_t::draw()` u invalidního rámečku volá `unconditionalDraw()`, tedy `fill_rect(GetRect())` přes celých 320×240 (`window.cpp:392`), a teprve pak kreslí potomky. U `ScreenMenu` (hlavička 0–24, menu 24–204 nebo 24–240, patička 204–240) ale potomci pokryjí celou plochu, takže prvních 153,6 kB (58,5 ms) se hned přepíše.
- **Návrh:** pod `#if BUZA_ROT90` v `ScreenMenuBase_` přepsat `unconditionalDraw()` tak, aby vyplnil jen vodorovné pruhy, které viditelná hlavička, menu ani patička nepokrývají (dnes nic, ale pojistka pro schovanou patičku). Cesta přes `invalid_area` (`window_frame.cpp:191`) zůstane beze změny.
- **Riziko:** nízké. Zbytky po předchozí obrazovce by zůstaly, jen kdyby některý potomek nebyl neprůhledný. Hlavička i patička jsou `window_frame_t` (vyplní se samy) a menu vyplní i prázdné sloty (`i_window_menu.cpp:303-318`). Ověřit v simu: menu s patičkou, bez patičky a s méně položkami než sloty.

### 2) `WindowExtendedMenu` vyplňuje celé tělo
- **Teď:** jde o `window_frame_t` kolem menu. Scrollbar má na MINI šířku 0 (`GuiDefaults.hpp:199`), takže menu má stejný rect jako rámeček a pozadí těla (115 kB, 43,9 ms) se kreslí podruhé.
- **Návrh:** `void unconditionalDraw() override {}` (případně jen `if constexpr (MenuScrollbarWidth)`). Menu se samo dokreslí, protože invalidace od rodiče nastaví `invalid_background`.
- **Riziko:** nízké. Je to šablona, takže `override` přibude u každé instanciace (malé, ICF to může sloučit). Ověřit i dialogy, které používají `WindowExtendedMenu`.

### 3) Dvojí kreslení položky menu
- **Teď:** `IWindowMenuItem::Print` nejdřív vykreslí `render_rounded_rect` přes celou položku (320×30 = 19,2 kB) a hned potom `render_text_align(..., fill_rect=true)` / `txtroll_t::render_text` znovu vyplní celý label rect (~274×30 ≈ 16,4 kB, `text_roll.cpp:85-86`). Asi 86 % plochy jde po SPI dvakrát.
- **Návrh:** pod `BUZA_ROT90` místo jednoho velkého zaobleného obdélníku nakreslit dva menší: levý `[rect.Left, label_rect.Left)` s rohy TL|BL a pravý `[label_rect.Right, rect.Right)` s rohy TR|BR. Ikona a extension se kreslí přes ně jako dnes. Label rect pokryje text sám.
- **Zisk (odhad SPI):** položka 13,6 → 7,3 ms. Krok knobem (stará + nová položka) 27 → 15 ms. Scroll (6 položek) 82 → 44 ms. Tohle uživatel pocítí nejvíc, protože scroll v dlouhém menu dnes přesahuje 40ms okno.
- **Riziko:** nízké až střední. Pozor na položky s `buza_wide_label` (soubory), na fokus/nefokus barvy a na položky bez extension. Ověřit sim screenshoty (rohy, zvýraznění).

### 4) Rate limit kreslení 40 ms
- **Teď:** `GUI_DELAY_REDRAW = 40` (`gui.cpp:69`, max. 25 fps). `RateLimiter` počítá od začátku minulého kreslení. Smyčka spí 1–10 ms (`gui.cpp:164-166`). Enkodér se čte v 1ms ISR (`Jogwheel.cpp:159`) a pomalá není ani fronta, ani debounce (jen 1 vzorek filtru).
- **Návrh:** 20 ms. Dnes je krok knobem (~27 ms) kousek pod limitem, po bodu 3 (~15 ms) by se čekalo na limit. Zisk do ~20 ms latence na krok.
- **Riziko:** nízké. GUI má prioritu Normal a Marlin High, takže tisk to neomezí. Jen víc času CPU pro GUI při rolování textu (`txtroll` tick je beztak 40 ms). Flash 0 B.

### 5) Naše diagnostika displeje (`buza_lcd_dbg`)
- **Rychlost:** nulový dopad. Kontrola běží jednou za 2048 ms (`display_hw_checks_MINI.cpp:28`) a přečte 4 B ≈ 2 µs, jako u Prusy. Učení po initu je 8 čtení jednou. Žádné jiné periodické čtení MADCTL ani re-init není: díky `buza_known_good` (E0/F0/F8) se nic nevolá navíc.
- **Flash:** struktura má nenulový inicializátor (magic), proto je v `.data` (`firmware.map`: 0x20000b1c, 240 B). Celých 240 B je tak i v obrazu flash. Při `= {}` a zápisu magicu v `st7789v_init()` se přesune do .bss: **−~236 B a diagnostika zůstane**. Smazání celé diagnostiky (ring, flag_tick, learned + kód v `is_reset_required`/init) dá odhadem −350–450 B. `buza_known_good` (104 B) je potřeba, ta zůstává.

### 6) a 7) QOI ikony
- **Teď:** `draw_img` čte `/system/res/qoi.data` (littlefs na xflash SPI3, 21 MHz) po 512 B a nic necachuje. Každý pixel jde přes `apply_rop` + `Color::mix` (out-of-line v `color.cpp:31`) + 565. Zápis je blokující: dekodér čeká, dokud DMA neodešle buffer (`st7789v.cpp:852-855`), takže CPU a SPI se nepřekrývají.
- Home při změně fokusu překreslí jen 2 ikony 64×64 (`window_icon.cpp:128-141`, invalidace jen při změně, `filamentBtnSetState` mění res jen při změně). SPI ≈ 2× 3,1 ms plus dekódování a čtení xflash, celé v řádu ~10–15 ms (odhad). Je to už teď pod rate limitem, takže zrychlení na home bude **těžko postřehnutelné**.
- 6) Rychlá cesta bez míchání a bez rop: levné a bezpečné, ale zisk je malý.
- 7) Double-buffer: rozdělit `p_buf` na dvě půlky, spustit DMA a nečekat na něj, čekat až před dalším použitím té půlky. Ušetří min(dekódování, SPI) na ikonu. Má smysl hlavně u velkých QOI (náhled 240×240 při tisku: 115 kB ≈ 44 ms SPI + dekódování). Riziko je střední (CS, signály, `st7789v_wr` dnes čeká synchronně).
- Cache ikon v RAM (64×64×2 = 8 kB na ikonu) **nedoporučuju**: RAM je drahá a zisk malý.

## Co jsem prověřil a nemá cenu (rezerva ~0)
- **Fonty:** `store_glyph` (`glyph_store.hpp:55`) už používá paletu 16 úrovní a zapisuje 2 pixely najednou, takže CPU na glyf je malé proti SPI. Text 11×18 jde po 4 znacích na chunk (`display_helper.cpp:54`, 960 px buffer), režie chunku ~2–3 %.
- **Patička:** položky se aktualizují po 500 ms a jen při změně hodnoty (`ifooter_item.cpp:26,46,102`). `FooterItemBed` při změně invaliduje i ikonu 16×16, to je zanedbatelné.
- **Tiskový screen rot90:** `buza_layout()` se při beze změny vrací hned (`print_progress.cpp:193`), `SetText` neinvaliduje stejný text (`window_text.cpp:11`).
- **Umělá zpoždění v GUI:** žádná. Jediné `osDelay` jsou spánek smyčky (1–10 ms) a `window_dlg_wait` (10 ms). Délka podržení tlačítka je 1000 ms (`Jogwheel.cpp:16`) a klik se posílá při uvolnění, tak to má Prusa.
- **Větší display buffer:** zisk 2–5 % SPI za kB RAM, nevyplatí se.
- Fill přes DMA bez inkrementu (jedna barva): zisk ~2–5 %, nevyplatí se.

## Flash (99,96 %, volných ~372 B; FLASH 0xdfc00 = 916 480 B, bin 916 108 B)
Body 1–4 + 6 vyjdou dohromady odhadem na +150–250 B. Vejdou se už po bodu 5 (.bss varianta −236 B), s rezervou pak po vyhození fontu 9×16 (~12 kB, větev `ui-concept`). Bod 7 dávat až po uvolnění fontu.

## Doporučený postup
1) Měřicí TEST build (bod 0), na tiskárně přečíst časy přes SWD. 2) Body 5 (.bss), 2, 1, 3 pod `#if BUZA_ROT90`, sim screenshoty všech typů menu. 3) Znovu změřit, potom bod 4. 4) Body 6/7 až po uvolnění fontu a jen když měření ukáže, že ikony/náhled jsou znát.

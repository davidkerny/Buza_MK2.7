# Buza MK2.7 – firmware 8.0.3

Postaveno na Prusa-Firmware-Buddy **v8.0.3** (MINI Buddy deska, MK3 rám). Verze: `8.0.3+17111.buzaR3-400` = oficiální Prusa verze + číslo Prusa buildu, za tím naše označení:
`buza` = displej na výšku, `buzaR` = na šířku (rot90), číslo = naše verze, `-200`/`-400` = X/Y motory.

## Soubory
- `BUZA_MK27_8.0.3_buza3-200.bbf` / `buza3-400.bbf` – displej na výšku, X/Y motory 1,8° / 0,9°
- `BUZA_MK27_8.0.3_buzaR3-200.bbf` / `buzaR3-400.bbf` – displej na šířku (320×240), experimentální
- `Configuration_MINI.h`, `Configuration_MINI_adv.h` – konfigurace Marlinu
- `patches/portrait/` – změny proti čistému Prusa v8.0.3
- `patches/rot90/` – displej na šířku, aplikuje se navíc na portrait

## Co je navíc proti Prusa 8.0.3
- Konfigurace MK2.7: rozměry 248×212×210, směry os, X home na min, PINDA, MBL 21×21, PID, kroky (E 133, Z 400), rychlosti/zrychlení MK3.5, max. teplota hotend 305 / bed 125, direct-drive load/unload
- `HOMING_FEEDRATE_INVERTED_Z` opraveno (pomalý Cancel/Pause v 6.4.2)
- Crash detection defaultně vypnutá, nižší XY limity pro 400-krok motory
- Od Kernyho (6.6.0): ikony hlavního menu, logo BUZA MK2.7, Pepa, experimentální menu v Nastavení → Hardware (kroky/směry/proudy X Y Z E, délka Z), žádný BSOD při prázdném OTP (bez sériového čísla)
- Délka os **X/Y** pro každý kus zvlášť (Nastavení → Hardware → Experimental: X-axis length, Y-axis length; ±20 mm od 248/212) – mění maximální dojezd a rozsah Move Axis, podložka/měření/parkování zůstávají
- Přepínač **Ignore Calibration** (Nastavení → Hardware, defaultně vypnutý) – bez průvodce kalibrací a varování o neprovedeném selftestu
- G-cody pro MK3.5/MK3.5S se berou jako kompatibilní (pro Connect zůstává tiskárna MINI); ve sliceru přidat náhledy 16x16, 220x124, 240x240 QOI
- Hlavička domovské obrazovky „BUZA MK2.7“ místo „PRUSA MINI“
- ROT90: rozvržení všech hlavních obrazovek na šířku, kontrola displeje přijímá MADCTL readback otočeného panelu (měřeno přes ST-Link) – nebliká; klávesnice 6×3, celé názvy souborů a položek Sensor Info

## Build
```
git clone --depth 1 --branch v8.0.3 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch          # + ../patches/rot90/*.patch pro verzi na šířku
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17111.buzaR3-400 --version-suffix-short=+17111 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200          # nebo 400; rot90: + -DBUZA_ROT90:BOOL=ON
```

## Po flashi
- 400-krok: v experimentálním menu dát **Reset kroků** a ověřit, že 100 mm = 100 mm
- Délky X/Y nastavit podle skutečného dojezdu kusu (raději o 1–2 mm méně), jinak náraz do rámu
- Návrat na 6.x může smazat nastavení

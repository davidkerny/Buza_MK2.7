# Buza MK2.7 – firmware 9.2.0

> **Testovací verze – na tiskárně zatím NEOVĚŘENO** (jen překlad a simulátor). Výsledky testů doplníme.

Postaveno na Prusa-Firmware-Buddy **v9.2.0** (MINI Buddy deska, MK3 rám). Verze: `9.2.0+17496.buzaR2-400` = oficiální Prusa verze + číslo Prusa buildu, za tím naše označení:
`buza` = displej na výšku, `buzaR` = na šířku (rot90), číslo = naše verze (pro 9.2.0 od 1), `-200`/`-400` = X/Y motory.

## Soubory
- `BUZA_MK27_9.2.0_buza2-200.bbf` / `buza2-400.bbf` – displej na výšku, X/Y motory 1,8° / 0,9°
- `BUZA_MK27_9.2.0_buzaR2-200.bbf` / `buzaR2-400.bbf` – displej na šířku (320×240), experimentální
- `Configuration_MINI.h`, `Configuration_MINI_adv.h` – konfigurace Marlinu
- `patches/portrait/` – změny proti čistému Prusa v9.2.0
- `patches/rot90/` – displej na šířku, aplikuje se navíc na portrait

## Novinky Prusa 9.2.0 pro MINI
- Nové menu **Printer Functions** (v Nastavení i v Tune) – Crash Detection, Autoload, G-Code Checks atd. se přesunuly sem
- Rychlejší Connect a PrusaLink upload, Wi-Fi na nejsilnější AP, bezpečnostní opravy, při 1. startu aktualizace ESP
- Pauza u vršku Z už neujede níž, M92 se při homingu neresetuje

## Co je navíc proti Prusa 9.2.0
Vše z 8.0.3 buza3 (konfigurace MK2.7, Kernyho ikony a experimentální menu, Ignore Calibration, MK3.5 G-cody, hlavička „BUZA MK2.7“, crash detection vypnutá, nižší limity pro 400-krok motory) a navíc:
- **Velikost tiskárny X/Y 100–600 mm** (Nastavení → Hardware → Experimental: X-axis length, Y-axis length). Řídí se tím:
  maximální dojezd, homing, měření podložky (síť 21×21 přes celou plochu), dosah sondy, oblast tisku, parkování,
  výpadek proudu, selftest os X/Y, Move Axis a kalibrace první vrstvy (na menší tiskárně se vzor zmenší).
  Výchozí 248×212 = chování jako dřív. Oprava: dřív se pohyb za 248/212 mm tiše zahodil.
- ROT90: logo BŮŽA MK2.7 na úvodní obrazovce

## Build
```
git clone --depth 1 --branch v9.2.0 https://github.com/prusa3d/Prusa-Firmware-Buddy.git && cd Prusa-Firmware-Buddy
git am ../patches/portrait/*.patch          # + ../patches/rot90/*.patch pro verzi na šířku
python utils/build.py --preset mini --build-type release --bootloader yes \
  --version-suffix=+17496.buzaR2-400 --version-suffix-short=+17496 \
  -DBUZA_XY_MOTOR_STEPS:STRING=200          # nebo 400; rot90: + -DBUZA_ROT90:BOOL=ON
```

## Po flashi
- Při prvním startu se může aktualizovat Wi-Fi modul, chvíli to trvá
- Ověřit, že Crash Detection je vypnutá (teď v Printer Functions)
- 400-krok: v experimentálním menu dát **Reset kroků** a ověřit, že 100 mm = 100 mm
- Velikost X/Y nastavit podle skutečného dojezdu kusu (raději o 1–2 mm méně), uložit přes Save and return → Yes (restart);
  ve sliceru nastavit stejnou velikost podložky
- Flash 99,2 % (na výšku) / 99,6 % (na šířku) – místa na další funkce je málo

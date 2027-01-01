---
name: pixel-typography
description: Fonts for small displays (printers, gauges, OLED and TFT on a microcontroller) that are sharp, smooth, easy to read and small in flash. Covers fitting a normal font to the pixel grid, drawing a small font with a virtual pen, letter spacing and kerning without a kerning table, telling similar letters apart (I l 1 |, O 0, 6 8) by measurement, packing glyphs into 2 bits per pixel, and moving a GUI from a monospaced to a proportional font. Use it whenever somebody wants another font in a firmware, complains that text on a display is blurred, lopsided, cramped or hard to read, asks for kerning or anti-aliasing of a bitmap font, or needs a font to take less memory.
---

# Pixel typography

How the font Buza Sans for the 320x240 display of the Buza MK2.7 was made (January 2027): 16 kB of flash less than the monospaced
fonts before it, easier to read, 20 % more text on a line. Everything here was tried on that job, the owner looked at every step.

## Rules that decide whether it looks good

1. **A vertical stroke is a whole number of pixels wide and starts on the edge of a pixel.** 1.5 px is always blurred. At 18 px of a
   regular font the stroke is 1.5: make it 2. At 13 px make it 1. This matters more than anything below.
2. **Baseline, top of x and top of H lie on pixel lines.** Round letters do not overshoot them at this size.
3. **Symmetric letters are symmetric** (o O 0 8 H T v w). A search for the sharpest position makes one side sharp and the other grey,
   people see it at once ("the o is lopsided"). Give them a whole width and mirror them.
4. **Curves and diagonals are smooth, straight strokes are not.** No smoothing at all looks cheap, smoothing everything looks blurred.
   4 shades (2 bits) are enough, 16 can't be told apart at this size.
5. **Spaces.** Big letters: as the font wants them, rounded so that the pairs that really occur come out even. Small letters (x-height
   of 7 px and less): exactly one empty pixel between all letters. Never zero.
6. **Digits are equally wide**, else numbers jump when they change. A thin 1 leaves a hole ("215"): give the small one a foot.
7. **Air behind numbers**: 0°C, 0m, 100%. Digits 5 px wide in a cell of 7.
8. Every pair can be told apart: I with serifs or l with a foot of 1 px, comma with a tail of 2 px, dot of 2x2, 6 and 9 open, a flat
   stroke in %. Measure it, do not guess (`scripts/legibility.py`).
9. Two sizes, the same style. The small one may not be angular when the big one is round.
10. Same baseline in the line as the old font, else everything seems to be one pixel higher.

Show the person real pixels enlarged 3 to 6 times without smoothing, next to what they have now, with texts from their own screens.
They judge in seconds and they are right.

## Which way to take

| Size of x | Way | Script |
|---|---|---|
| 9 px and more | take an outline font and fit it | `scripts/fit.py`, `scripts/spacing.py` |
| up to 8 px | draw it with a pen, an outline font falls apart here | `scripts/pen.py`, `scripts/signs.py` |
| one bit per pixel is enough (OLED) | fonts of the U8g2 library (`helvR08` to `helvR24`, `crox…h`), drawn by hand | – |

**Fitting** (`fit.py`): draw the letter 16 times bigger, widen the strokes to a whole number of pixels, snap top and bottom to lines,
then try widths and positions and keep the one with the most contrast (sum of squares of the coverage). FreeType can't do it: its
hinting leaves the horizontal position alone.

**Pen** (`pen.py`): a letter is a few lines and arcs. The pen is 1.0 px for straight strokes, 1.12 for diagonals, 1.18 for curves,
because grey edges look thinner. Centres of straight strokes lie at .5. Superellipse with the exponent 2.25 is the roundness of Helvetica.

**Spacing** (`spacing.py`): whole-pixel sides of every letter, found by repeated improvement over pairs counted in the texts of the
product. No kerning table, no code in the firmware.

## Memory

- One letter: 4 B (`offset:13 width:5 height:5 top:4 left:2 right:3`) and its pixels cropped to the ink, 2 bits each.
  171 letters: 2.9 kB at 13 px, 5.4 kB at 18 px. Monospaced cells with 4 bits took 7.8 and 16.8 kB.
- A glyph has to fit: width and height under 32, bitmap of a font under 8 kB.
- Letters that no text uses are the cheapest to leave out. File names need all of ASCII and the accents of the user.

## From monospaced to proportional in a GUI

Search for every place that multiplies by the width of a letter: `strlen`, `columns`, `->w *`. In the Prusa firmware there were 52 in 19 files:
breaking of lines, buttons, values on the right of a menu, rolling text, cursors, text in two colours.

- One function `measure_text(text, font, characters)`, everything asks it. The line breaker adds widths instead of counting.
- Rolling text moves by pixels: skip whole letters, keep the rest as a gap.
- Drawing: collect letters until the display buffer is full, never cut one.
- Cursor: position = width of the text before it. Fields that break anywhere need a function "where is the letter number n".
- Columns made of spaces fall apart (`"FW     9.2"`): write `"FW: 9.2"`.
- The backslash in a `// \\` comment of a generated table swallows the next line. All letters behind it are then shifted by one.
- Then open every screen and look at it: the longest text, the widest letters (mmm WWW), iii, 100%, accents.

## Checklist

- [ ] enlarged picture next to the old font, with the person's own texts
- [ ] `legibility.py`: no pair under 0.06, I l 1 | over 0.1
- [ ] 0°C 0m 215 100% 0.59mm 12:34 Il1| O0Q 8B6 rn m
- [ ] baseline where it was, nothing cut at the bottom (g p y , ;) and at the top (accents)
- [ ] every screen opened, texts that change leave nothing behind
- [ ] flash before and after
- [ ] seen on the real display, emulator pictures are not enough

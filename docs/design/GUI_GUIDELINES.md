# GUI guidelines – how to add something to the firmware of the MK2.7

Every new screen, row or dialog follows this page, so all of them look and work the same. How the finished screens look: [`GUI_v2.md`](GUI_v2.md).
Paths are in the source tree of the firmware, it is not in this repo (`tools/init.sh` makes it). Checked against buzaR4b16.
Pepík Cajzl has a different light switch in every room and still pees in the dark.

**The one rule:** do not invent, reuse. If you type a number of pixels, a colour or a font into a screen, it probably has a name already.

## 1. Before the first line of code

1. Does Prusa have it, hidden or for another printer? [`../agent/FEATURES.md`](../agent/FEATURES.md)
2. Is there a screen that does nearly the same? Copy its structure, not its pixels.
3. How many bytes? Flash is measured after every step (section 9). Say the number.
4. An extra function gets a build switch `BUZA_…` (section 8).

## 2. What to use for what

| I need | Use | Example |
|---|---|---|
| A menu | `ScreenMenu<EFooter::On, MI_RETURN, …>` | `screen_menu_control.hpp` |
| A list whose length is known only at run time | `WindowMenuVirtual` + `DynamicIndexMapping` | `screen_preheat.cpp` |
| A row that opens a menu | `MI_SCREEN<N_("Name"), class Screen, &img::icon_16x16>` | `MItem_menus.hpp` |
| A row that does something | `WindowMenuCallbackItem`, or `MenuItemGcodeAction` for one G-code | Cooldown |
| On / off | `WI_ICON_SWITCH_OFF_ON_t`, `MenuItemToggleSwitch` | Filament sensor |
| A number | `WiSpin` + a `NumericInputConfig` (shared ones: `numeric_input_config_common.hpp`) | Bed temp |
| One of two or three | `MenuItemSwitch`, its texts in an array | Printer type |
| One of a longer list | `MenuItemSelectMenu`, it opens the list | items of the footer |
| A value that changes by itself | `MenuItemAutoUpdatingLabel<float>` | Sensor info |
| A question, an error | `MsgBoxQuestion`, `MsgBoxWarning`, `MsgBoxError`, `MsgBoxInfo` | everywhere |
| A whole screen with a title and Back | `BuzaTitledScreen` | Version info |
| A screen the printer itself opens and closes | an FSM phase + `FramePrompt` (title, text, buttons) or `FrameProgressPrompt` (with a bar), around it `WithFooter<Frame, items>` | `FrameDrying` |
| Something takes long | `BuzaBusyDialog` | saving of a G-code |
| A menu of one row (hold the knob) | `buza_item_menu::exec()` | file, filament |
| Pick one from a list, outside of a menu | `buza_pick()` in `buza_pick_list.hpp` | commands of the editor |
| A text from the user | `DialogTextInput::exec()` | Hostname |
| Buttons at the bottom | the radio of the dialog (`IRadioButton`); on a screen of its own `BuzaTextButton` | Back · OK; Tune · Pause · Stop |
| Work with a file or the network | `AsyncJob`, a new screen never waits for the stick | `buza_file_thumbs` |

## 3. Numbers, colours, fonts: only by name

Sizes and places are in `include/guiconfig/GuiDefaults.hpp` (the part `#if BUZA_ROT90`), colours `COLOR_…` in `src/common/utils/color.hpp`. Change them there and the whole GUI follows.

| Name | Value | For |
|---|---|---|
| `RectHeader`, `RectScreenBody`, `RectFooter` | y 0, 24, 216 | the three parts of every screen |
| `RectScreenNoHeader` | y 24 to 240 | menus without a footer, dialogs |
| `DialogMargin`, `DialogTitleRect`, `DialogLineRect`, `DialogTextTop` | 16 px from the sides, title, line, first line of text | everything that is not a menu |
| `GetButtonRect(frame)`, `GetButtonRect_AvoidFooter(frame)` | 30 px high, 6 px from the sides, 10 px from the bottom | the bottom buttons, without and with a footer |
| `MenuPaddingItems` | with the 18 px letters makes a row of 27 px: 7 rows above the footer, 8 without | the height of **all** rows, the file list too |
| `BuzaCornerRadius` | 5 | every corner, except a box around a rounded item: the bubble menu has 8 px (`corner_radius` in `buza_item_menu.cpp`), so its arc goes with the 5 px of the focused row 6 px inside. Around a corner the list shows black, or the orange of the focused row when the corner lies on it |
| `COLOR_ORANGE` (`COLOR_BRAND` is the same) | #F8651B | the focus, titles of dialogs, progress bars, the status while printing. Never for decoration |
| `COLOR_WHITE`, `COLOR_LIGHT_GRAY`, `COLOR_SILVER` | white, #AAAAAA, #C0C0C0 | text, labels, values on the right of a menu |
| `ColorSlicerData` | `COLOR_GRAY` | nozzle, layer, material… behind the name of a file |
| `ColorButtonBack` | #3A3A3A | buttons and tiles without the focus |
| `MenuColorDisabled`, `MenuColorDisabledFocusedText` | #C0C0C0, #8A8A8A | what can't be used now, without and with the focus |
| `Font::normal`, `Font::small` | 18 and 13 px | there is no third size. Hierarchy = colour and place |

New place on a screen: multiples of 8 px. A constant that two screens need goes to `GuiDefaults.hpp`, never copied.

## 4. Layout

- From left to right, from top to bottom: title → what is going on → details → buttons.
- **Text is aligned to the left.** Centred are only the labels of buttons and a single sentence on an empty screen.
- A picture stands on the left, its text right of it, 16 px between them, both start at the same height. Nothing floats in the middle between them.
- Numbers that are read under each other are aligned to the right, digits are equally wide.
- One screen = one thing that is big. The current temperatures belong to the footer, not to the text.
- Buttons: the way back on the left (Back, Cancel, No), the action on the right. `IRadioButton` sorts them itself by `buza_response_rank()` in `i_radio_button.cpp`, a new `Response` has to be added there.
  While something runs: Tune on the left, Stop on the right. The safe one has the focus if the other one destroys something.
- Stop is #FF8A70 without the focus, but only on a `BuzaTextButton` (two different pictures for normal and focused do it). Buttons of dialogs and rows of a bubble are white.

## 5. The knob

| | Always means |
|---|---|
| Turn | next row, next button, or the value that is being edited |
| Click | open, do, confirm |
| Hold on a row | its menu, if it has one (accept the event `GUI_event_t::HOLD`) |
| Hold on Home and in menus | Move Z axis, during a print Live adjust Z. `ScreenMenu` has it, another screen calls `EnableLongHoldScreenAction()` |
| First row of a menu, left button of a screen | **Back**, the same word and icon everywhere. A question may have No or Cancel there |

- The focus starts where the user most probably wants to go, and comes back to the same row.
- Every place has a way out without changing anything.
- The knob answers at once. Reading, counting and drawing of pictures come after it.

## 6. Words

- English, sentence case: `Filament drying`, not `FILAMENT DRYING`. Capitals in the source are converted at draw time, write new ones right away.
- The same thing has the same name everywhere. Used: Back, OK, Yes, No, Stop, Abort (of a running operation), Tune, Measure, Delete, Restore defaults, Visible, Other.
- A row says what it is, a button says what it does, a question ends with `?` and can be answered by its buttons.
- Short. What doesn't fit on the row rolls, and nobody waits for it. About 30 average letters fit without a value, 20 with one.
- Units: `65°C`, `100%`, `0.59mm` without a space in small values, `7 h 05 min` in sentences.
- **Never count letters.** The font is proportional: `measure_text(text, font)`, `RectTextLayout`. `width(Font::…)` is the width of a digit, only for places reserved before the text is known.

## 7. Settings

- `StoreItem<type, default, ItemFlag::…, journal::hash("Buza Something")>` in `store_definition.hpp`. Two hashes may collide, the build says so: rename it.
- Things that belong together are one `struct`, not five items (`DryingSettings`).
- The default is what a freshly flashed MK2.7 needs, with the reason next to it. Most are in `defaults.hpp`, the hostname in `config.h`, the input shaper in `input_shaper_config.hpp`. Nobody should have to read a README first.
- Changing a default changes it for everybody who has never touched that setting. Write it in ZMENY.

## 8. Build switch

```cmake
cmake_dependent_option(BUZA_DRYING "Buza: what it is" ON "BUZA_ROT90" OFF)   # CMakeLists.txt, and add the name to the foreach below
```
```cpp
#include <option/buza_drying.h>
#if BUZA_DRYING()
```
`option()` is enough when it does not need the landscape display. The build without it must compile and must not have a byte of it. Row in `FEATURES.md`.

## 9. What it costs

Measured on the MK2.7, flash. RAM is shared by all screens (`ScreenFactory::Storage`, 4240 B from b16): a screen that fits costs nothing, a bigger one does not compile.

| | Flash |
|---|---|
| A row with a text that exists as a class | 20–60 B |
| A row of a new class (a number, a choice) | 100–200 B |
| A new stored setting | ~250 B, more values in one struct are nearly free |
| A new `ScreenMenu` with three rows | 500–900 B. Rows in a screen that exists are cheaper |
| An FSM phase with its own frame | ~600 B |
| A new type of window with its own drawing | 300 B and up |
| A 16×16 icon | 24 B (the pixels are in the external flash) |

Expensive without looking like it: `float` printing, `std::function`, a template with a new type, a second class that differs in one line, centring "by hand".

## 10. Heat and motion

- Waiting belongs to the server (Marlin), not to the GUI: the printer must be *busy*, or somebody starts a print over the network.
- The safety timer turns the heaters off after 30 minutes without printing. Heating for longer: `SafetyTimerBlocker`, and turn off everything you do not need (the nozzle!).
- Every end turns the heaters and the fan off: done, Stop, an error.
- Nothing moves without homing, or the user must know that it does not.

## 11. Done means

1. Builds with the switch on and off, both sizes written down.
2. Seen in the emulator: first look, the focus on every row, the longest text, zero, the biggest number, disabled, error (`prohlidka.py` and `test_vsechny.py` in `C:\buza\robot` on the owner's PC, not in this repo).
3. Back leads where it came from. Hold does what it does elsewhere.
4. Nothing of the old text stays on the display after a change (`test_vsechny.py` compares).
5. `GUI_v2.md`, `FEATURES.md`, `ZMENY.md` know about it, and say what was **not** tried on a printer.

/* Text on the full width of the landscape screen, and the long name of the .bbf (Buza MK2.7 bootloader).
 * Linked behind landscape_hook.S, which holds the entry points; the drawing itself is Prusa's code.
 *
 * Prusa breaks every message by hand for 20 characters. Here a single '\n' is only a space, "\n\n" starts a new line
 * and "-\n" joins a divided word; the lines are then broken again for the wide box.
 * On the new-firmware screen "\n\n" parts three groups (what, version, file name) with a gap between them.
 */
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

typedef struct { uint16_t x, y, w, h; } Rect;                      /* 240x320 layout, landscape_hook.S moves the windows */
typedef struct { uint8_t w, h; } Font;                             /* the first bytes of Prusa's font descriptor */

enum {
    WHITE = 0xFFFFFF,
    MARGIN = 10, SCREEN_W = 320, TEXT_W = SCREEN_W - 2 * MARGIN,
    PRUSA_TEXT_W = 220, RULE_Y = 69,                               /* the narrowest text box; the line under a header */
    PRUSA_BUTTON_W = 100, BUTTON_W = 140,                          /* a pair of buttons */
    SINGLE_BUTTON_W = 240,                                         /* the line buffer holds 16 rows of 240 px, no more */
    NEW_FW_Y = 52, NEW_FW_H = 90, GROUP_GAP = 9,                   /* 4 lines of 18 px and two gaps fill it exactly */
    LFN_PART = 13, LFN_MAX = 20 * LFN_PART, LFN_NONE = 0xFF,
    ATTR_MASK = 0x3F, ATTR_LFN = 0x0F, LAST_PART = 0x40, DELETED = 0xE5,
};

/* the untouched rest of the hooked functions (landscape_hook.S) */
void draw_string_original(Rect box, const char *text, const Font *font, uint32_t back, uint32_t ink);
void draw_button_original(Rect box, const char *label, uint32_t ink, uint32_t fill, uint32_t back);

#define fill_rect           ((void (*)(Rect, uint32_t))0x080087AD)
#define bbf_find_newest     ((int (*)(void *, void *, void *))0x08006975)
#define screen_new_firmware ((int (*)(const void *, int, const char *))0x0800974D)

typedef struct {
    char current[LFN_MAX + 1];                                     /* name of the last directory entry, "" = has only 8.3 */
    char newest[LFN_MAX + 1];                                      /* name of the newest .bbf so far */
    uint8_t parts_left, checksum;
} LongName;
#define long_name (*(LongName *)0x20010010)                        /* free RAM behind the scratch of landscape_hook.S */

static void copy_text(char *to, const char *from) {
    while ((*to++ = *from++)) {}
}

/* Text */

static void wrap(char *out, const char *end, const char *in, int columns) {
    char *line = out, *gap = NULL;                                 /* gap: the last place where the line may be broken */
    for (char c; (c = *in) && out < end; in++) {
        if (c == '\n' && in[1] == '\n') {
            in++;
            *out++ = '\n';
            line = out;
            gap = NULL;
            continue;
        }
        if (c == '\n') {
            if (out != line && out[-1] == '-') {
                out--;
                continue;
            }
            c = ' ';
        }
        if (c == ' ' && (out == line || out[-1] == ' ')) {
            continue;
        }
        if (out - line >= columns && c != ' ') {
            if (gap) {                                             /* the space or '_' gives way to the new line */
                *gap = '\n';
                line = gap + 1;
            } else {
                *out++ = '\n';
                line = out;
            }
            gap = NULL;
        }
        if (c == ' ' || c == '_') {
            gap = out;
        }
        *out++ = c;
    }
    *out = '\0';
}

/* One group after the other; `text` has at most two "\n\n". A name of three lines leaves no room for the gaps. */
static void draw_new_firmware(Rect box, const char *text, const Font *font, uint32_t back, uint32_t ink) {
    char lines[240];
    wrap(lines, lines + sizeof(lines) - 2, text, TEXT_W / font->w);
    int rows = 1;
    for (const char *p = lines; *p; p++) {
        rows += *p == '\n';
    }
    int gap = (NEW_FW_H - rows * font->h) / 2;
    gap = gap < 0 ? 0 : gap > GROUP_GAP ? GROUP_GAP : gap;

    const int bottom = box.y + NEW_FW_H;
    char *group = lines;
    for (int i = 0; i < 3 && box.y + font->h <= bottom; i++) {
        char *end = group;
        while (*end && (i == 2 || *end != '\n')) {                 /* the first two groups are single lines */
            end++;
        }
        const bool last = !*end;
        *end = '\0';
        box.h = bottom - box.y;
        draw_string_original(box, group, font, back, ink);
        if (last) {
            break;
        }
        box.y += font->h + gap;
        group = end + 1;
    }
}

void draw_string_hook(Rect box, const char *text, const Font *font, uint32_t back, uint32_t ink) {
    char lines[240];
    if (box.x == MARGIN && box.w >= PRUSA_TEXT_W) {                /* labels and status lines are centred, x differs */
        const int columns = TEXT_W / font->w;
        box.w = (columns + 1) * font->w;                           /* a line that fills the box would end the text */
        if (box.y == NEW_FW_Y) {                                   /* no other screen has its text here */
            draw_new_firmware(box, text, font, back, ink);
            return;
        }
        wrap(lines, lines + sizeof(lines) - 2, text, columns);
        text = lines;
    }
    draw_string_original(box, text, font, back, ink);
}

/* Shapes */

void draw_header_rule_hook(void) {
    fill_rect((Rect) { MARGIN, RULE_Y, TEXT_W, 1 }, WHITE);
}

void draw_button_hook(Rect box, const char *label, uint32_t ink, uint32_t fill, uint32_t back) {
    if (box.w == PRUSA_BUTTON_W) {
        box.x = box.x == MARGIN ? MARGIN : SCREEN_W - MARGIN - BUTTON_W;
        box.w = BUTTON_W;
    } else {
        box.x = (SCREEN_W - SINGLE_BUTTON_W) / 2;
        box.w = SINGLE_BUTTON_W;
    }
    draw_button_original(box, label, ink, fill, back);
}

/* Long name of the .bbf: Prusa's FatFs knows only BUZA_M~1.BBF and skips the entries with the long name */

static uint8_t short_name_checksum(const uint8_t *name) {
    uint8_t sum = 0;
    for (int i = 0; i < 11; i++) {
        sum = (uint8_t)((sum << 7) | (sum >> 1)) + name[i];
    }
    return sum;
}

void directory_entry(const uint8_t *entry) {
    static const uint8_t place[LFN_PART] = { 1, 3, 5, 7, 9, 14, 16, 18, 20, 22, 24, 28, 30 };
    LongName *const name = &long_name;

    if (entry[0] != DELETED && (entry[11] & ATTR_MASK) == ATTR_LFN) {   /* the parts go from the last one to the first */
        const uint8_t part = entry[0] & ~LAST_PART;
        if (entry[0] & LAST_PART && part * LFN_PART <= LFN_MAX) {
            name->parts_left = part;
            name->checksum = entry[13];
            name->current[part * LFN_PART] = '\0';
        }
        if (part == 0 || part != name->parts_left || entry[13] != name->checksum) {
            name->parts_left = LFN_NONE;
            return;
        }
        name->parts_left = part - 1;
        char *to = &name->current[(part - 1) * LFN_PART];
        for (int i = 0; i < LFN_PART; i++) {
            const uint16_t c = entry[place[i]] | entry[place[i] + 1] << 8;
            *to++ = c == 0 || c == 0xFFFF ? '\0' : c < ' ' || c > '~' ? '?' : (char)c;
        }
        return;
    }
    if (name->parts_left != 0 || short_name_checksum(entry) != name->checksum) {
        name->current[0] = '\0';
    }
    name->parts_left = LFN_NONE;
}

void newest_bbf_so_far(void) {
    copy_text(long_name.newest, long_name.current);
}

int bbf_find_newest_hook(void *file, void *version, void *header) {
    long_name.current[0] = long_name.newest[0] = '\0';
    long_name.parts_left = LFN_NONE;
    return bbf_find_newest(file, version, header);
}

int screen_new_firmware_hook(const void *version, int newer, const char *short_name) {
    char *const name = long_name.newest;
    if (!name[0]) {
        copy_text(name, short_name);
    }
    char *dot = NULL;
    for (char *p = name; *p; p++) {
        if (*p == '.') {
            dot = p;
        }
    }
    if (dot) {
        *dot = '\0';                                               /* only *.bbf gets here, the extension says nothing */
    }
    return screen_new_firmware(version, newer, name);
}

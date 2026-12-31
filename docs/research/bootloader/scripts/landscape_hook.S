/* Hooks for the Prusa MINI bootloader 2.6.0 (Buza MK2.7): landscape windows (ST7789V mounted landscape)
 * and no signature warning.
 *
 * Idea: every pixel of the bootloader goes out through ONE window pair, lcd_caset(x0,x1) at 0x0800870C
 * followed immediately by lcd_raset(y0,y1) at 0x08008734 (5 callers: lcd_clear, lcd_fill_rect,
 * draw_rounded_rect_aa, draw_glyph, and the dead draw_pixel 0x0800BC5C), then RAMWR + line buffer.
 * With MADCTL 0xA0 (MV|MY, the app's rot90 value) the panel's logical frame is 320x240 and a window
 * is still filled row by row, so glyphs and rects need NO pixel rotation: only the window moves.
 *
 *   lcd_caset  -> b.w caset_hook : remember x0,x1 (nothing is sent yet)
 *   lcd_raset  -> b.w raset_hook : compute the landscape window, send CASET then RASET
 *
 * Mapping (portrait 240x320 layout -> landscape 320x240):
 *   full screen (0..239 x 0..319, lcd_clear)  -> 0..319 x 0..239 (same 76 800 px), leaves the splash mode
 *   119x28 cell (only the logo font has it)   -> its place in the logo table, enters the splash mode
 *   splash mode (bar, version, status line)   -> x' = x + SPLASH_XOFF, y kept: the rows of the firmware splash,
 *                                                so the picture does not move when the firmware takes over
 *   otherwise x' = x + xoff(y0), y' = y - shift(y0), both from the band table (ascending y_min),
 *   height kept; y' clamped to 0..239 (a clamped window only re-draws its own rows on the panel,
 *   it never touches RAM). Texts and buttons are 300 px wide (landscape_text.c), the bar and the
 *   status line of the new-firmware screen keep their 240-wide layout and are centred.
 *
 * Signature: main's state S8 calls warning_hook instead of screen_warning_ignore_cancel. A bbf without Prusa's
 * signature (every Buza build) goes on as if IGNORE was pressed; a damaged file (bad SHA-256) still gets the warning.
 *
 * Built together with landscape_text.c by bl_landscape.py.
 */
        .syntax unified
        .cpu cortex-m4
        .thumb
        .equ LCD_CMD, 0x08008691          /* lcd_cmd(cmd, data*, len), Thumb */
        .equ SCREEN_WARNING, 0x08009231   /* screen_warning_ignore_cancel(prefix, code): 1 = IGNORE, Thumb */
        .equ BAD_SIGNATURE, 6             /* its code for the signature; 7 = bad hash */
        .equ STASH,   0x20010000          /* 6 B scratch {x0, x1, splash mode}, 52 KB above .bss end, 64 KB below stack top */
        .equ SPLASH_XOFF, 0               /* this and the logo table: filled in by bl_landscape.py from bl_fw_logo.py */

        .section .text
        .global caset_hook, raset_hook, warning_hook, directory_entry_hook, newest_bbf_hook
        .global draw_string_original, draw_button_original
        .org 0
hook_magic:
        .ascii "BUZA-LAND1\0\0"           /* 12 B tag so the blob is easy to find */

        .thumb_func
caset_hook:                               /* r0 = x0, r1 = x1 */
        ldr     r3, =STASH
        strh    r0, [r3]
        strh    r1, [r3, #2]
        bx      lr

        .thumb_func
raset_hook:                               /* r0 = y0, r1 = y1 */
        push    {r3-r7, lr}               /* 24 B: keeps SP 8-byte aligned (AAPCS) */
        ldr     r3, =STASH
        ldrh    r4, [r3]                  /* x0 */
        ldrh    r5, [r3, #2]              /* x1 */
        uxth    r0, r0
        uxth    r1, r1
        cbnz    r4, 1f                    /* full screen? (0,239,0,319) */
        cmp     r5, #239
        bne     1f
        cbnz    r0, 1f
        movw    r2, #319
        cmp     r1, r2
        bne     1f
        strh    r4, [r3, #4]              /* r4 = 0: no splash on a cleared screen */
        movw    r5, #319
        movs    r6, #0
        movs    r7, #239
        b       3f
1:      subs    r7, r1, r0                /* h - 1 */
        subs    r2, r5, r4                /* w - 1 */
        cmp     r7, #27
        it      eq
        cmpeq   r2, #118
        bne     7f
        strh    r2, [r3, #4]              /* a logo cell: splash mode on */
        orr     r2, r4, r0, lsl #16
        adr     r3, logo
6:      ldrd    r4, r6, [r3], #8          /* from, to = {u16 x, u16 y} */
        cbz     r4, 8f                    /* not a splash cell: end of the table, r6 = 0,0 */
        cmp     r4, r2
        bne     6b
8:      uxth    r4, r6
        lsrs    r6, r6, #16
        add     r5, r4, #118
        adds    r7, r6
        b       3f
7:      ldrh    r2, [r3, #4]
        movs    r3, #0                    /* shift */
        movs    r1, #SPLASH_XOFF          /* xoff */
        cbnz    r2, 4f
        movs    r1, #0
        adr     r2, bands
        cmp.w   r0, #320                  /* off-screen y0 (also 0xFFFF): no shift, clamp below; */
        bhs     4f                        /* guarantees the table walk ends at the 0xFFFF sentinel */
2:      ldrh    r6, [r2]                  /* y_min of this band */
        cmp     r0, r6
        blo     4f
        ldrb    r3, [r2, #2]
        ldrb    r1, [r2, #3]
        adds    r2, #4
        b       2b
4:      adds    r4, r1
        adds    r5, r1
        subs    r6, r0, r3                /* y0' */
        bpl     5f
        movs    r6, #0
5:      adds    r7, r6, r7                /* y1' */
        cmp     r7, #239
        ble     3f
        movs    r7, #239
        cmp     r6, #239
        ble     3f
        movs    r6, #239
3:      mov     r0, r4
        mov     r1, r5
        movs    r2, #0x2A
        bl      send_win
        mov     r0, r6
        mov     r1, r7
        movs    r2, #0x2B
        bl      send_win
        pop     {r3-r7, pc}

        .thumb_func
send_win:                                 /* r0 = a, r1 = b, r2 = cmd: lcd_cmd(cmd, {a>>8,a,b>>8,b}, 4) */
        push    {r0, r1, r4, lr}
        lsrs    r3, r0, #8
        strb    r3, [sp]
        strb    r0, [sp, #1]
        lsrs    r3, r1, #8
        strb    r3, [sp, #2]
        strb    r1, [sp, #3]
        mov     r0, r2
        mov     r1, sp
        movs    r2, #4
        ldr     r3, =LCD_CMD
        blx     r3
        pop     {r0, r1, r4, pc}

        .thumb_func
warning_hook:                             /* r0 = prefix, r1 = code */
        cmp     r1, #BAD_SIGNATURE
        itt     ne
        ldrne   r3, =SCREEN_WARNING
        bxne    r3
        movs    r0, #1                    /* IGNORE */
        bx      lr

/* Entries of landscape_text.c that need more than a plain call */

        .thumb_func
directory_entry_hook:                     /* in bbf_find_newest: r2 = first byte, r3 = the entry */
        push    {r2, r3, r4, lr}
        mov     r0, r3
        bl      directory_entry
        pop     {r2, r3, r4, lr}
        ldrb    r3, [r3, #11]             /* the two replaced instructions, the caller needs the flags */
        cmp     r2, #0xE5
        bx      lr

        .thumb_func
newest_bbf_hook:                          /* in bbf_find_newest, where it keeps the file as the newest one */
        push    {r4, lr}
        bl      newest_bbf_so_far
        pop     {r4, lr}
        add     r12, sp, #0x1C            /* the replaced instruction */
        bx      lr

        .thumb_func
draw_string_original:                     /* the replaced first instruction, then the rest of the function */
        push.w  {r4-r6, r8-r11, lr}
        ldr     pc, =0x08009069

        .thumb_func
draw_button_original:
        push.w  {r4-r11, lr}
        ldr     pc, =0x0800BD6F

        .ltorg
        .align 2
logo:                                     /* {u16 x, y in draw_splash, u16 x, y on the screen}, 0 ends */
        .hword  0, 0, 0, 0
bands:                                    /* {u16 y_min, u8 shift, u8 xoff}, ascending, 0xFFFF ends; from bl_landscape.py */
        .hword  0xFFFF, 0

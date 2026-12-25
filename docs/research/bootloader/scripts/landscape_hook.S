/* Landscape window hook for the Prusa MINI bootloader 2.6.0 (Buza MK2.7, ST7789V mounted landscape).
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
 *   full screen (0..239 x 0..319, lcd_clear)  -> 0..319 x 0..239 (same 76 800 px)
 *   otherwise x' = x + XOFF (centre the 240-wide layout), y' = y - shift(y0) with shift from the
 *   band table (ascending y_min), height kept; y' clamped to 0..239 (a clamped window only
 *   re-draws its own rows on the panel, it never touches RAM).
 * Assemble: arm-none-eabi-gcc -mcpu=cortex-m4 -mthumb -nostdlib -Wl,-Ttext=0x0801E000 ...
 */
        .syntax unified
        .cpu cortex-m4
        .thumb
        .equ LCD_CMD, 0x08008691          /* lcd_cmd(cmd, data*, len), Thumb */
        .equ STASH,   0x20010000          /* 4 B scratch, 52 KB above .bss end, 64 KB below stack top */
        .equ XOFF,    40                  /* (320 - 240) / 2 */

        .section .text
        .global caset_hook, raset_hook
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
        movw    r5, #319
        movs    r6, #0
        movs    r7, #239
        b       3f
1:      adds    r4, #XOFF
        adds    r5, #XOFF
        subs    r7, r1, r0                /* h - 1 */
        adr     r2, bands
        movs    r3, #0
        cmp.w   r0, #320                  /* off-screen y0 (also 0xFFFF): no shift, clamp below; */
        bhs     4f                        /* guarantees the table walk ends at the 0xFFFF sentinel */
2:      ldrh    r6, [r2]                  /* y_min of this band */
        cmp     r0, r6
        blo     4f
        ldrh    r3, [r2, #2]              /* its shift */
        adds    r2, #4
        b       2b
4:      subs    r6, r0, r3                /* y0' */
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

        .ltorg
        .align 2
bands:                                    /* {u16 y_min, u16 shift}, ascending, 0xFFFF ends */
        .hword  0,   37                   /* header, text, logo, bar, status: 41..200 -> 4..163 */
        .hword  215, 48                   /* website line 220..255 -> 172..207 */
        .hword  270, 65                   /* buttons 275..304 -> 210..239 (visible rect 214..234) */
        .hword  0xFFFF, 0

// lcd_clear @ 0x0800875c — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 6, "recorded_instructions": 34, "rendered_instructions": 34, "rendered_exact": 28, "rendered_partial": 6, "rendered_opaque": 0, "structured_diamonds": 2, "structured_loops": 2, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 6 calls with inferred arguments; saves of arm_r4, arm_r14 not shown
uint32_t lcd_clear() {
    extern uint32_t g_80087a8, g_8008648, g_800864c;
    uint32_t v5;
    uint16_t v1 = rgb888_to_rgb565_be(/* unknown arguments */);  /* 0x800875e */
    uint32_t v2 = g_80087a8;  /* 0x8008762 */
    uint32_t v3 = 0;  /* 0x8008764 */
    while (true) {
        *(uint16_t*)v2 = v1;  /* 0x800875e */
        if (v3 == 0xeff) break;  /* 0x8008766 */
        v2 = v2 + 2;  /* 0x8008766 */
        v3 = v3 + 1;  /* 0x8008766 */
    }
    lcd_cs_low();  /* 0x8008772 */
    lcd_caset(0, 0xef) /* arguments inferred */;  /* 0x8008776 */
    lcd_raset(0, 0x13f) /* arguments inferred */;  /* 0x800877e */
    lcd_cmd(0x2c, 0, 0) /* arguments inferred */;  /* 0x8008788 */
    uint32_t v4 = 0x14;  /* 0x8008792 */
    while (true) {
        v5 = lcd_send_linebuf(0x1e00) /* arguments inferred */;  /* 0x8008794 */
        if (v4 == 1) break;  /* 0x8008794 */
        v4 = v4 - 1;  /* 0x8008794 */
    }
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v6 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v6 = *(uint8_t*)v6 | 1;  /* 0x800863a */
    return v5;  /* 0x8008646 */
}

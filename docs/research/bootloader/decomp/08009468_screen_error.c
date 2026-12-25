// screen_error @ 0x08009468 — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 9, "recorded_instructions": 105, "rendered_instructions": 105, "rendered_exact": 94, "rendered_partial": 10, "rendered_opaque": 1, "structured_diamonds": 3, "structured_loops": 1, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 10 calls with inferred arguments; saves of arm_r11, arm_r14 not shown
void screen_error(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    extern uint32_t g_8009594, g_8009598, g_800959c, g_80095a0, g_80095a4;
    uint32_t v2, v5, v6, v7;
    *(uint32_t*)(arm_r13 - 0x2c) = arm_r2;  /* 0x8009468 */
    lcd_clear(0xff) /* arguments inferred */;  /* 0x8009470 */
    *(uint32_t*)(g_8009594 + 0x10) = 0xff;  /* 0x800947a */
    uint32_t v1 = font_get(1) /* arguments inferred */;  /* 0x800947e */
    *(uint32_t*)(arm_r13 - 0x1c) = 0;  /* 0x8009468 */
    memset(arm_r13 - 0x18, 0, 0x10) /* arguments inferred */;  /* 0x8009468 */
    v2 = (arm_r1 > 0x32) ? 0xd : arm_r1 >= 0x10 ? 1 : arm_r1;  /* 0x8009494 */
    uint32_t v3 = g_8009598;  /* 0x800949e */
    *(uint32_t*)(arm_r13 - 0x38) = v2;  /* 0x8009468 */
    sprintf(arm_r13 - 0x1c, 0x14, v3, arm_r0) /* arguments inferred */;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x22) = 0x29;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x1e) = 0x12;  /* 0x8009468 */
    *(uint32_t*)(arm_r13 - 0x38) = 0xff;  /* 0x8009468 */
    *(uint32_t*)(arm_r13 - 0x34) = 0xffffff;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x24) = 0xa;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x20) = 0xdc;  /* 0x8009468 */
    draw_string(*(uint32_t*)(arm_r13 - 0x24), *(uint32_t*)(arm_r13 - 0x20), arm_r13 - 0x1c, v1) /* arguments inferred */;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x26) = 0x45;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x24) = 0xe6;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x22) = 0x45;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x28) = 0xa;  /* 0x8009468 */
    draw_header_rule(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), 0xe6, 0x45) /* arguments inferred */;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x22) = 0x4b;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x1e) = 0x96;  /* 0x8009468 */
    *(uint32_t*)(arm_r13 - 0x38) = 0xff;  /* 0x8009468 */
    *(uint32_t*)(arm_r13 - 0x34) = 0xffffff;  /* 0x8009468 */
    uint32_t v4 = g_800959c;  /* 0x8009512 */
    *(uint16_t*)(arm_r13 - 0x24) = 0xa;  /* 0x8009468 */
    *(uint16_t*)(arm_r13 - 0x20) = 0xdc;  /* 0x8009468 */
    draw_string(*(uint32_t*)(arm_r13 - 0x24), *(uint32_t*)(arm_r13 - 0x20), v2 * 0x97 + v4, v1) /* arguments inferred */;  /* 0x8009468 */
    draw_website_line(arm_r0, v2, 0xff) /* arguments inferred */;  /* 0x800949e */
    if (*(uint32_t*)(arm_r13 - 0x2c) != 0 || v2 == 5) {  /* 0x8009468 */
        v5 = arm_r13 - 0x38;  /* 0x8009468 */
        v6 = 1;  /* 0x800958e */
        v7 = arm_r13 - 0x24;  /* 0x8009468 */
    } else {
        __opaque("ARM32 scalar effect is unsupported", memory);  /* 0x8009548 */
        v5 = unknown_arm_r13_8009548;  /* 0x8009548 */
        v6 = unknown_arm_r4_8009548;  /* 0x8009548 */
        v7 = unknown_arm_r5_8009548;  /* 0x8009548 */
    }
    *(uint16_t*)(v5 + 0x14) = 0xa;  /* 0x800954a */
    *(uint16_t*)(v5 + 0x16) = 0x113;  /* 0x800954a */
    *(uint16_t*)(v5 + 0x18) = 0xdc;  /* 0x800954a */
    *(uint16_t*)(v5 + 0x1a) = 0x1e;  /* 0x800954a */
    *(uint32_t*)v5 = 0xffffff;  /* 0x800954a */
    *(uint32_t*)(v5 + 4) = 0xff;  /* 0x800954a */
    draw_button(*(uint32_t*)v7, *(uint32_t*)(v7 + 4), (v6 != 0 ? g_80095a0 : g_80095a4), 0) /* arguments inferred */;  /* 0x800954a */
    while (true) {
        HAL_Delay(0xa) /* arguments inferred */;  /* 0x8009582 */
    }
}

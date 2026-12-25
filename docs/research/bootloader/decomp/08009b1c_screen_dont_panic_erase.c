// screen_dont_panic_erase @ 0x08009b1c — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 10, "recorded_instructions": 143, "rendered_instructions": 143, "rendered_exact": 133, "rendered_partial": 10, "rendered_opaque": 0, "structured_diamonds": 3, "structured_loops": 1, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 10 calls with inferred arguments; 12 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t screen_dont_panic_erase() {
    uint16_t local_28, local_24, local_30, local_40, local_3c, local_38, local_34, local_2c;
    uint32_t local_48, local_44;
    extern uint32_t g_8009cec, g_8009cd8, g_8009cdc, g_8009ce0, g_8009cf0, g_8009ce4, g_8009ce8;
    uint32_t v10;
    local_48 = font_get(1) /* arguments inferred */;  /* 0x8009b1c */
    lcd_clear(0xff) /* arguments inferred */;  /* 0x8009b2a */
    uint32_t v1 = g_8009cec;  /* 0x8009b30 */
    *(uint32_t*)(v1 + 0x10) = 0xff;  /* 0x8009b30 */
    *(uint16_t*)(arm_r13 - 0x26) = 0x29;  /* 0x8009b1c */
    local_28 = 0xa;  /* 0x8009b1c */
    local_24 = 0xdc;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x22) = 0x12;  /* 0x8009b1c */
    draw_string(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), g_8009cd8, local_48, /*?*/ 0xff, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x8009b1c */
    local_30 = 0xa;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x2e) = *(uint16_t*)(arm_r13 - 0x26) = 0x45;  /* 0x8009b1c */
    local_28 = 0xe6;  /* 0x8009b1c */
    draw_header_rule(*(uint32_t*)(arm_r13 - 0x30), *(uint32_t*)(arm_r13 - 0x28), 0x45) /* arguments inferred */;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x26) = 0x4b;  /* 0x8009b1c */
    local_28 = 0xa;  /* 0x8009b1c */
    local_24 = 0xdc;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x22) = 0x96;  /* 0x8009b1c */
    draw_string(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), g_8009cdc, local_48, /*?*/ 0xff, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x8009b1c */
    local_40 = 0xa;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x3a) = 0x1e;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x3e) = 0x113;  /* 0x8009b1c */
    local_3c = 0x64;  /* 0x8009b1c */
    draw_button(*(uint32_t*)(arm_r13 - 0x40), *(uint32_t*)(arm_r13 - 0x3c), g_8009ce0, 0, /*?*/ 0xffffff, /*?*/ 0xff) /* arguments inferred */;  /* 0x8009b1c */
    local_38 = 0x82;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x32) = 0x1e;  /* 0x8009b1c */
    *(uint16_t*)(arm_r13 - 0x36) = 0x113;  /* 0x8009b1c */
    local_34 = 0x64;  /* 0x8009b1c */
    uint32_t v2 = g_8009cf0;  /* 0x8009bea */
    uint32_t v3 = g_8009ce4;  /* 0x8009bf4 */
    draw_button(*(uint32_t*)(arm_r13 - 0x38), *(uint32_t*)(arm_r13 - 0x34), g_8009ce8, 0xffffff, /*?*/ v2, /*?*/ 0xff) /* arguments inferred */;  /* 0x8009b1c */
    *(uint32_t*)(v1 + 8) = 1;  /* 0x8009b30 */
    local_48 = *(uint32_t*)(v3 + 0x838) != 0 ? 1 : *(uint32_t*)(v3 + 0x838);  /* 0x8009b1c */
    *(uint32_t*)(v1 + 4) = 0;  /* 0x8009b30 */
    *(uint32_t*)(v3 + 0x834) = 0;  /* 0x8009bf4 */
    local_44 = 0x12d;  /* 0x8009b1c */
    uint32_t v4 = 0;  /* 0x8009c0c */
    do {
        uint32_t v5 = *(uint32_t*)(v3 + 0x834);  /* 0x8009bf4 */
        if (v5 != v4) {  /* 0x8009c26 */
            local_30 = 0xa;  /* 0x8009b1c */
            *(uint16_t*)(arm_r13 - 0x2a) = 0x1e;  /* 0x8009b1c */
            bool v6 = v5 != 0;  /* 0x8009c26 */
            bool v7 = v5 == 0;  /* 0x8009c26 */
            uint32_t v8 = v7 ? 0xffffff : (v6 ? v2 : 0xa);  /* 0x8009bea */
            *(uint16_t*)(arm_r13 - 0x2e) = 0x113;  /* 0x8009b1c */
            local_2c = 0x64;  /* 0x8009b1c */
            draw_button(*(uint32_t*)(arm_r13 - 0x30), *(uint32_t*)(arm_r13 - 0x2c), g_8009ce0, (v7 ? 0 : (v6 ? 0xffffff : v8)), /*?*/ v8, /*?*/ 0xff) /* arguments inferred */;  /* 0x8009b1c */
            local_28 = 0x82;  /* 0x8009b1c */
            uint32_t v9 = v6 ? 0xffffff : (v7 ? v2 : 0x82);  /* 0x8009bea */
            *(uint16_t*)(arm_r13 - 0x22) = 0x1e;  /* 0x8009b1c */
            *(uint16_t*)(arm_r13 - 0x26) = 0x113;  /* 0x8009b1c */
            local_24 = 0x64;  /* 0x8009b1c */
            draw_button(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), g_8009ce8, (v6 ? 0 : (v7 ? 0xffffff : v9)), /*?*/ v9, /*?*/ 0xff) /* arguments inferred */;  /* 0x8009b1c */
            v4 = v5;  /* 0x8009c26 */
        }
        if (*(uint32_t*)(v3 + 0x838) != 0) {  /* 0x8009bf4 */
            if (local_48 == 0) return v4 != 0 ? 1 : v4;  /* 0x8009b1c */
        } else {
            local_48 = *(uint32_t*)(v3 + 0x838);  /* 0x8009b1c */
        }
        HAL_Delay(0x64) /* arguments inferred */;  /* 0x8009cb0 */
        v10 = local_44;  /* 0x8009b1c */
        local_44 = v10 - 1;  /* 0x8009b1c */
    } while (v10 != 1);  /* 0x8009cb6 */
    return 1;  /* 0x8009cbe */
}

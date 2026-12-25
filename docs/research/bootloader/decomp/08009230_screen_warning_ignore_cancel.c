// screen_warning_ignore_cancel @ 0x08009230 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 14, "recorded_instructions": 177, "rendered_instructions": 177, "rendered_exact": 164, "rendered_partial": 13, "rendered_opaque": 0, "structured_diamonds": 5, "structured_loops": 1, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 13 calls with inferred arguments; a callee given a frame address touches only the object there; 12 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t screen_warning_ignore_cancel(uint32_t arm_r0) {
    uint16_t local_3c, local_38, local_44, local_54, local_50, local_4c, local_48, local_40;
    uint32_t local_60, local_34, local_5c;
    extern uint32_t g_8009450, g_8009440, g_8009444, g_8009448, g_8009460, g_800944c, g_8009464, g_8009454, g_8009458, g_800945c;
    uint32_t v5;
    uint32_t v1 = font_get(1) /* arguments inferred */;  /* 0x8009238 */
    uint32_t v2 = __result_arm_r1();  /* 0x800923a */
    uint32_t v3 = g_8009450;  /* 0x800923e */
    lcd_clear(v3) /* arguments inferred */;  /* 0x800923e */
    uint32_t v4 = g_8009440;  /* 0x800924e */
    local_34 = 0;  /* 0x8009230 */
    *(uint32_t*)(v4 + 0x10) = v3;  /* 0x800923e */
    memset(arm_r13 - 0x30, 0, 0x10, v4) /* arguments inferred */;  /* 0x8009230 */
    sprintf(&local_34, 0x14, g_8009448, g_8009444, /*?*/ arm_r0, /*?*/ v2) /* arguments inferred */;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x3a) = 0x29;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x36) = 0x12;  /* 0x8009230 */
    local_3c = 0xa;  /* 0x8009230 */
    local_38 = 0xdc;  /* 0x8009230 */
    draw_string(*(uint32_t*)(arm_r13 - 0x3c), *(uint32_t*)(arm_r13 - 0x38), &local_34, v1, /*?*/ v3, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x8009230 */
    local_44 = 0xa;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x42) = 0x45;  /* 0x8009230 */
    local_3c = 0xe6;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x3a) = 0x45;  /* 0x8009230 */
    draw_header_rule(*(uint32_t*)(arm_r13 - 0x44), *(uint32_t*)(arm_r13 - 0x3c), 0xe6, 0x45) /* arguments inferred */;  /* 0x8009230 */
    if (v2 == 6) {  /* 0x800923a */
        *(uint16_t*)(arm_r13 - 0x3a) = 0x4b;  /* 0x8009230 */
        *(uint16_t*)(arm_r13 - 0x36) = 0x96;  /* 0x8009230 */
        v5 = g_800944c;  /* 0x80092da */
        local_3c = 0xa;  /* 0x8009230 */
        local_60 = v3;  /* 0x8009230 */
        local_5c = 0xffffff;  /* 0x8009230 */
        local_38 = 0xdc;  /* 0x8009230 */
    } else {
        if (v2 != 7) return 0;  /* 0x800923a */
        *(uint16_t*)(arm_r13 - 0x3a) = 0x4b;  /* 0x8009230 */
        *(uint16_t*)(arm_r13 - 0x36) = 0x96;  /* 0x8009230 */
        local_60 = v3;  /* 0x8009230 */
        local_5c = 0xffffff;  /* 0x8009230 */
        v5 = g_8009460;  /* 0x8009420 */
        local_3c = 0xa;  /* 0x8009230 */
        local_38 = 0xdc;  /* 0x8009230 */
    }
    uint32_t v6 = g_8009450;  /* 0x80092ee */
    draw_string(*(uint32_t*)(arm_r13 - 0x3c), *(uint32_t*)(arm_r13 - 0x38), v5, v1) /* arguments inferred */;  /* 0x8009230 */
    draw_website_line(arm_r0) /* arguments inferred */;  /* 0x80092fe */
    local_54 = 0xa;  /* 0x8009230 */
    local_50 = 0x64;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x4e) = 0x1e;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x52) = 0x113;  /* 0x8009230 */
    uint32_t v7 = g_8009464;  /* 0x800931c */
    draw_button(*(uint32_t*)(arm_r13 - 0x54), *(uint32_t*)(arm_r13 - 0x50), g_8009454, 0xffffff, /*?*/ v7, /*?*/ v6) /* arguments inferred */;  /* 0x8009230 */
    local_4c = 0x82;  /* 0x8009230 */
    local_48 = 0x64;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x46) = 0x1e;  /* 0x8009230 */
    *(uint16_t*)(arm_r13 - 0x4a) = 0x113;  /* 0x8009230 */
    uint32_t v8 = g_800945c;  /* 0x8009350 */
    draw_button(*(uint32_t*)(arm_r13 - 0x4c), *(uint32_t*)(arm_r13 - 0x48), g_8009458, 0, /*?*/ 0xffffff, /*?*/ v6) /* arguments inferred */;  /* 0x8009230 */
    uint32_t v9 = g_8009440;  /* 0x800935c */
    uint32_t v10 = *(uint32_t*)(v8 + 0x838);  /* 0x8009350 */
    *(uint32_t*)(v9 + 4) = 0;  /* 0x800935c */
    *(uint32_t*)(v9 + 8) = 1;  /* 0x800935c */
    *(uint32_t*)(v8 + 0x834) = 1;  /* 0x8009350 */
    uint32_t v11 = v10 != 0 ? 1 : v10;  /* 0x800935e */
    uint32_t v12 = 1;  /* 0x8009362 */
    while (true) {
        uint32_t v13 = *(uint32_t*)(v8 + 0x834);  /* 0x8009350 */
        if (v13 != v12) {  /* 0x8009376 */
            local_44 = 0xa;  /* 0x8009230 */
            *(uint16_t*)(arm_r13 - 0x3e) = 0x1e;  /* 0x8009230 */
            local_40 = 0x64;  /* 0x8009230 */
            bool v14 = v13 == 0;  /* 0x8009376 */
            bool v15 = v13 != 0;  /* 0x8009376 */
            uint32_t v16 = v15 ? v7 : (uint32_t)(v14 ? 0xffffff : 0x1e);  /* 0x800931c */
            *(uint16_t*)(arm_r13 - 0x42) = 0x113;  /* 0x8009230 */
            draw_button(*(uint32_t*)(arm_r13 - 0x44), *(uint32_t*)(arm_r13 - 0x40), g_8009454, (v14 ? 0 : (v15 ? 0xffffff : v16)), /*?*/ v16, /*?*/ v6) /* arguments inferred */;  /* 0x8009230 */
            local_3c = 0x82;  /* 0x8009230 */
            *(uint16_t*)(arm_r13 - 0x36) = 0x1e;  /* 0x8009230 */
            uint32_t v17 = v15 ? 0xffffff : (v14 ? v7 : 0x1e);  /* 0x800931c */
            local_38 = 0x64;  /* 0x8009230 */
            *(uint16_t*)(arm_r13 - 0x3a) = 0x113;  /* 0x8009230 */
            draw_button(*(uint32_t*)(arm_r13 - 0x3c), *(uint32_t*)(arm_r13 - 0x38), g_8009458, (v15 ? 0 : (v14 ? 0xffffff : v17)), /*?*/ v17, /*?*/ v6) /* arguments inferred */;  /* 0x8009230 */
            v12 = v13;  /* 0x8009376 */
        }
        if (*(uint32_t*)(v8 + 0x838) != 0) {  /* 0x8009350 */
            if (v11 != 1) return __count_leading_zeros_32(v12) >> 5;  /* 0x80092ca */
        } else {
            v11 = *(uint32_t*)(v8 + 0x838);  /* 0x8009350 */
        }
        HAL_Delay(0xa) /* arguments inferred */;  /* 0x8009402 */
    }
}

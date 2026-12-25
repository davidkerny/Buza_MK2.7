// screen_new_firmware @ 0x0800974c — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 22, "recorded_instructions": 251, "rendered_instructions": 251, "rendered_exact": 231, "rendered_partial": 19, "rendered_opaque": 1, "structured_diamonds": 10, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 19 calls with inferred arguments; 21 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t screen_new_firmware(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    extern uint32_t g_80099b8, g_80099bc, g_80099e4, g_80099c0, g_80099c4, g_80099c8, g_8009adc, g_8009ae0, g_80099cc, g_80099d0, g_80099d4, g_80099d8, g_80099dc, g_80099e8, g_80099e0;
    bool v18;
    uint32_t v9, v10;
    *(uint32_t*)(arm_r13 - 0x28) = arm_d8;  /* 0x800974c */
    *(uint32_t*)(arm_r13 - 0x24) = (uint32_t)(arm_d8 >> 32);  /* 0x800974c */
    uint32_t v1 = g_80099b8;  /* 0x8009756 */
    lcd_clear(0) /* arguments inferred */;  /* 0x8009758 */
    *(uint32_t*)(v1 + 0x10) = 0;  /* 0x8009756 */
    uint32_t v2 = font_get(1) /* arguments inferred */;  /* 0x8009766 */
    *(uint32_t*)(arm_r13 - 0x124) = 0;  /* 0x800974c */
    memset(arm_r13 - 0x120, 0, 0x2e) /* arguments inferred */;  /* 0x800974c */
    *(uint32_t*)(arm_r13 - 0xf0) = 0;  /* 0x800974c */
    memset(arm_r13 - 0xec, 0, 0xc4) /* arguments inferred */;  /* 0x800974c */
    uint8_t v3 = *(uint8_t*)(arm_r0 + 5);  /* 0x800978a */
    if (v3 == 0) {  /* 0x800978a */
        uint32_t v4 = *(uint8_t*)(arm_r0 + 2);  /* 0x8009996 */
        uint32_t v5 = *(uint8_t*)(arm_r0 + 1);  /* 0x800999a */
        sprintf(arm_r13 - 0x124, 0x32, g_80099e4, (uint32_t)*(uint8_t*)arm_r0, /*?*/ v5, /*?*/ v4) /* arguments inferred */;  /* 0x800974c */
    } else {
        *(uint32_t*)(arm_r13 - 0x130) = 0;  /* 0x800974c */
        *(uint16_t*)(arm_r13 - 0x12c) = 0;  /* 0x800974c */
        snprintf(arm_r13 - 0x130, arm_r0 + 5, 5, (uint32_t)v3) /* arguments inferred */;  /* 0x800974c */
        uint32_t v6 = *(uint16_t*)(arm_r0 + 3);  /* 0x80097ac */
        uint32_t v7 = *(uint8_t*)(arm_r0 + 2);  /* 0x80097b6 */
        uint32_t v8 = *(uint8_t*)(arm_r0 + 1);  /* 0x80097ba */
        sprintf(arm_r13 - 0x124, 0x32, g_80099bc, (uint32_t)*(uint8_t*)arm_r0, /*?*/ v8, /*?*/ v7, /*?*/ arm_r13 - 0x130, /*?*/ v6) /* arguments inferred */;  /* 0x800974c */
    }
    *(uint32_t*)(arm_r13 - 0x130) = *(uint32_t*)(arm_r13 - 0x12c) = 0;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x128) = 0;  /* 0x800974c */
    if (strlen(arm_r2) /* arguments inferred */ <= 9) {  /* 0x80097d6 */
        v9 = arm_r1 == 0 ? g_8009ae0 : g_8009adc;  /* 0x8009ac4 */
        v10 = arm_r2;
    } else {
        sprintf(arm_r13 - 0x130, 0xa, g_80099c0, arm_r2) /* arguments inferred */;  /* 0x800974c */
        v9 = arm_r1 == 0 ? g_80099c8 : g_80099c4;  /* 0x80097ec */
        v10 = arm_r13 - 0x130;  /* 0x800974c */
    }
    sprintf(arm_r13 - 0xf0, 0xc8, g_80099cc, v9, /*?*/ arm_r13 - 0x124, /*?*/ v10) /* arguments inferred */;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x136) = 0x29;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x134) = 0xe7;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x138) = 0xa;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x132) = 0x5a;  /* 0x800974c */
    draw_string(*(uint32_t*)(arm_r13 - 0x138), *(uint32_t*)(arm_r13 - 0x134), arm_r13 - 0xf0, v2, /*?*/ 0, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x138) = 0x10;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x136) = 0x94;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x132) = 0xc;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x134) = 0xce;  /* 0x800974c */
    draw_rounded_rect_aa(*(uint32_t*)(arm_r13 - 0x138), *(uint32_t*)(arm_r13 - 0x134), 0, g_80099d0, /*?*/ 6, /*?*/ 0xf, /*?*/ 0) /* arguments inferred */;  /* 0x800974c */
    draw_countdown(g_80099d4, 0x1e) /* arguments inferred */;  /* 0x800986c */
    *(uint16_t*)(arm_r13 - 0x158) = 0xa;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x156) = 0x113;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x154) = 0x64;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x152) = 0x1e;  /* 0x800974c */
    draw_button(*(uint32_t*)(arm_r13 - 0x158), *(uint32_t*)(arm_r13 - 0x154), g_80099d8, 0, /*?*/ g_80099d0, /*?*/ 0) /* arguments inferred */;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x150) = 0x82;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x14e) = 0x113;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x14c) = 0x64;  /* 0x800974c */
    *(uint16_t*)(arm_r13 - 0x14a) = 0x1e;  /* 0x800974c */
    uint32_t v11 = g_80099e8;  /* 0x80098c0 */
    draw_button(*(uint32_t*)(arm_r13 - 0x150), *(uint32_t*)(arm_r13 - 0x14c), g_80099e0, 0xffffff, /*?*/ g_80099dc, /*?*/ 0) /* arguments inferred */;  /* 0x800974c */
    *(uint32_t*)(v1 + 8) = 1;  /* 0x8009756 */
    uint32_t v12 = *(uint32_t*)(v11 + 0x838);  /* 0x80098c0 */
    *(uint32_t*)(v1 + 4) = 0;  /* 0x8009756 */
    *(uint32_t*)(arm_r13 - 0x160) = v12 != 0 ? 1 : v12;  /* 0x800974c */
    *(uint32_t*)(v11 + 0x834) = 0;  /* 0x8009808 */
    *(uint32_t*)(arm_r13 - 0x164) = 0x12c;  /* 0x800974c */
    *(uint32_t*)(arm_r13 - 0x15c) = 0x1e;  /* 0x800974c */
    bool v13 = *(uint32_t*)(v11 + 0x834) == 0;  /* 0x8009808 */
    if (!v13) {  /* 0x80098f2 */
        *(uint16_t*)(arm_r13 - 0x148) = 0xa;  /* 0x800974c */
        bool v14 = *(uint32_t*)(v11 + 0x834) != 0;  /* 0x8009808 */
        uint32_t v15 = v14 ? g_80099dc : g_80099d0;  /* 0x80098f2 */
        *(uint16_t*)(arm_r13 - 0x144) = 0x64;  /* 0x800974c */
        *(uint16_t*)(arm_r13 - 0x146) = 0x113;  /* 0x800974c */
        *(uint16_t*)(arm_r13 - 0x142) = 0x1e;  /* 0x800974c */
        draw_button(*(uint32_t*)(arm_r13 - 0x148), *(uint32_t*)(arm_r13 - 0x144), g_80099d8, (v14 ? 0xffffff : (v13 ? 0 : v15)), /*?*/ v15, /*?*/ 0) /* arguments inferred */;  /* 0x800974c */
        *(uint16_t*)(arm_r13 - 0x13c) = 0x64;  /* 0x800974c */
        *(uint16_t*)(arm_r13 - 0x140) = 0x82;  /* 0x800974c */
        *(uint16_t*)(arm_r13 - 0x13e) = 0x113;  /* 0x800974c */
        uint32_t v16 = v13 ? g_80099dc : g_80099d0;  /* 0x80098f2 */
        *(uint16_t*)(arm_r13 - 0x13a) = 0x1e;  /* 0x800974c */
        draw_button(*(uint32_t*)(arm_r13 - 0x140), *(uint32_t*)(arm_r13 - 0x13c), g_80099e0, (v13 ? 0xffffff : (v14 ? 0 : v16)), /*?*/ v16, /*?*/ 0) /* arguments inferred */;  /* 0x800974c */
    }
    uint32_t v17 = *(uint32_t*)(v11 + 0x838);  /* 0x80098c0 */
    if (v17 != 0) {  /* 0x8009972 */
        if (*(uint32_t*)(arm_r13 - 0x160) == 0) {  /* 0x800974c */
            v18 = 1;  /* 0x80099f4 */
            *(uint32_t*)(arm_r13 - 0x160) = v18;  /* 0x800974c */
        }
    } else if (*(uint32_t*)(arm_r13 - 0x160) != 0) {  /* 0x800974c */
        v18 = 0;  /* 0x8009808 */
        *(uint32_t*)(arm_r13 - 0x160) = v18;  /* 0x800974c */
    }
    if (*(uint32_t*)(v11 + 0x834) == 0 && (int32_t)v17 > 0xbb8) return 2;  /* 0x80098c0 */
    HAL_Delay(0x64) /* arguments inferred */;  /* 0x8009a0a */
    uint32_t v19 = *(uint32_t*)(arm_r13 - 0x164) / 0xa;  /* 0x800974c */
    if (*(uint32_t*)(arm_r13 - 0x15c) != v19) {  /* 0x800974c */
        draw_countdown(0, v19 & 0xff) /* arguments inferred */;  /* 0x8009a14 */
        *(uint32_t*)(arm_r13 - 0x15c) = v19 & 0xffff;  /* 0x800974c */
    }
    __unknown_continuation(); /* opaque memory: ARM32 control or predication effect is unsupported */  /* 0x8009a36 */
}

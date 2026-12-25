// draw_button @ 0x0800bd6a — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 9, "recorded_instructions": 94, "rendered_instructions": 94, "rendered_exact": 89, "rendered_partial": 5, "rendered_opaque": 0, "structured_diamonds": 3, "structured_loops": 1, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 5 calls with inferred arguments; 4 stores of stack arguments shown only as the arguments of their calls; saves of arm_r7 not shown
uint32_t draw_button(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2, uint32_t arm_r3, uint32_t stack_0, uint32_t stack_4) {
    uint16_t local_30, local_2c, local_24;
    uint32_t local_20, local_1c, local_18, local_14, local_10, local_c, local_8, local_4, local_38, local_34;
    *(uint32_t*)(arm_r13 - 0x24) = arm_r4;  /* 0x8009064 */
    local_20 = arm_r5;  /* 0x8009064 */
    local_1c = arm_r6;  /* 0x8009064 */
    local_14 = arm_r8;  /* 0x8009064 */
    local_10 = arm_r9;  /* 0x8009064 */
    local_c = arm_r10;  /* 0x8009064 */
    local_8 = arm_r11;  /* 0x8009064 */
    local_4 = arm_r14;  /* 0x8009064 */
    local_38 = arm_r0;  /* 0x800bd6a */
    local_34 = arm_r1;  /* 0x8009064 */
    uint32_t v1 = font_get(2) /* arguments inferred */;  /* 0x800bd76 */
    uint32_t v2 = strlen(arm_r2) /* arguments inferred */;  /* 0x800bd84 */
    *(uint16_t*)(arm_r13 - 0x2e) = 0x113;  /* 0x8009064 */
    *(uint16_t*)(arm_r13 - 0x2a) = 0x1e;  /* 0x8009064 */
    uint32_t v3 = stack_0;  /* 0x800bd9e */
    uint16_t v4 = (uint16_t)local_38;  /* 0x800bd6a */
    uint16_t v5 = (uint16_t)local_34;  /* 0x8009064 */
    local_30 = v4;  /* 0x8009064 */
    local_2c = v5;  /* 0x8009064 */
    uint32_t v6 = v2 * 0xc;  /* 0x800bd84 */
    draw_rounded_rect_aa(*(uint32_t*)(arm_r13 - 0x30), *(uint32_t*)(arm_r13 - 0x2c), stack_4, v3, /*?*/ 8, /*?*/ 0xf, /*?*/ 0) /* arguments inferred */;  /* 0x8009064 */
    stack_0 = v3;  /* 0x800bd9e */
    stack_4 = arm_r3;  /* 0x8009064 */
    *(uint16_t*)(arm_r13 - 0x2e) = 0x117;  /* 0x8009064 */
    *(uint16_t*)(arm_r13 - 0x2a) = 0x16;  /* 0x8009064 */
    local_30 = v4 + ((uint32_t)v5 >> 1) - (v6 >> 1);  /* 0x8009064 */
    local_2c = v6;  /* 0x8009064 */
    uint32_t v7 = *(uint32_t*)(arm_r13 - 0x2c);  /* 0x8009064 */
    uint32_t v8 = local_20;  /* 0x8009064 */
    uint32_t v9 = local_1c;  /* 0x8009064 */
    local_20 = *(uint32_t*)(arm_r13 - 0x24);  /* 0x8009064 */
    local_1c = v8;  /* 0x8009064 */
    local_18 = v9;  /* 0x8009064 */
    local_14 = local_14;  /* 0x8009064 */
    local_10 = local_10;  /* 0x8009064 */
    local_c = local_c;  /* 0x8009064 */
    local_8 = local_8;  /* 0x8009064 */
    local_4 = local_4;  /* 0x8009064 */
    *(uint32_t*)(arm_r13 - 0x30) = *(uint32_t*)(arm_r13 - 0x30);  /* 0x8009064 */
    *(uint32_t*)(arm_r13 - 0x2c) = v7;  /* 0x8009064 */
    uint32_t v10 = strlen(arm_r2, v7, arm_r2, v1) /* arguments inferred */;  /* 0x8009076 */
    uint32_t v11 = local_30;  /* 0x8009064 */
    uint32_t v12 = *(uint16_t*)(arm_r13 - 0x2e);  /* 0x8009064 */
    local_34 = v10;  /* 0x8009064 */
    uint32_t v13 = v11;  /* 0x800907a */
    uint32_t v14 = 0;  /* 0x8009088 */
    uint32_t v15 = v12;  /* 0x800907e */
    while ((int32_t)v14 < (int32_t)local_34) {  /* 0x8009064 */
        uint32_t v16 = *(uint8_t*)(arm_r2 + v14);  /* 0x800908a */
        if (v16 != 0xa) {  /* 0x8009090 */
            local_24 = v13;  /* 0x8009064 */
            *(uint16_t*)(arm_r13 - 0x22) = v15;  /* 0x8009064 */
            v10 = draw_glyph(*(uint32_t*)(arm_r13 - 0x24), v16, v1, stack_0, /*?*/ stack_4) /* arguments inferred */;  /* 0x8009064 */
            uint32_t v17 = *(uint8_t*)v1;  /* 0x80090c6 */
            v13 = v13 + v17;  /* 0x800908a */
            if ((int32_t)(v17 + v13) > (int32_t)(local_2c + v11)) return v10;  /* 0x8009064 */
        } else {
            uint32_t v18 = *(uint8_t*)(v1 + 1);  /* 0x8009098 */
            v15 = v15 + v18;  /* 0x800908a */
            if ((int32_t)(v18 + v15) > (int32_t)(*(uint16_t*)(arm_r13 - 0x2a) + v12)) return v10;  /* 0x8009064 */
            v13 = v11;  /* 0x800907a */
        }
        v14 = v14 + 1;  /* 0x800908a */
    }
    return v10;  /* 0x80090d8 */
}

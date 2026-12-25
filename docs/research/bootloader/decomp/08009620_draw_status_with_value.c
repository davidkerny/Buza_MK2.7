// draw_status_with_value @ 0x08009620 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 7, "recorded_instructions": 87, "rendered_instructions": 87, "rendered_exact": 81, "rendered_partial": 6, "rendered_opaque": 0, "structured_diamonds": 3, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 6 calls with inferred arguments; 2 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t draw_status_with_value(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    uint16_t local_28, local_24;
    uint32_t local_40, local_34, local_30, local_2c, local_3c;
    extern uint32_t g_8009718;
    uint32_t v7, v9;
    uint32_t v1 = font_get(3) /* arguments inferred */;  /* 0x8009628 */
    uint32_t v2 = *(uint8_t*)v1;  /* 0x800962c */
    uint32_t v3 = *(uint8_t*)(v1 + 1);  /* 0x800962c */
    local_34 = v3;  /* 0x8009620 */
    uint32_t v4 = text_extent(v2, v3) /* arguments inferred */;  /* 0x8009630 */
    uint32_t v5 = local_34;  /* 0x8009620 */
    local_30 = v4;  /* 0x8009620 */
    if (arm_r0 != 0) {  /* 0x800964a */
        local_34 = v5;  /* 0x8009620 */
        uint32_t v6 = text_extent(v2, v5, arm_r0) /* arguments inferred */;  /* 0x8009630 */
        local_24 = *(uint16_t*)arm_r2;  /* 0x8009620 */
        local_28 = 0x78 - (uint32_t)((int32_t)(*(uint16_t*)arm_r2 + (v4 & 0xffff)) >> 1);  /* 0x8009620 */
        *(uint16_t*)(arm_r13 - 0x26) = 0xb4;  /* 0x8009620 */
        *(uint16_t*)(arm_r13 - 0x22) = local_34;  /* 0x8009620 */
        v7 = v6 & 0xffff;  /* 0x80096a0 */
        local_2c = v6;  /* 0x8009620 */
        lcd_fill_rect(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), 0, 0xb4) /* arguments inferred */;  /* 0x8009620 */
        *(uint16_t*)(arm_r13 - 0x22) = *(uint8_t*)(v1 + 1);  /* 0x8009620 */
        *(uint16_t*)(arm_r13 - 0x26) = 0xb4;  /* 0x8009620 */
        local_28 = 0x78 - (uint32_t)((int32_t)(v7 + (v4 & 0xffff)) >> 1);  /* 0x8009620 */
        uint16_t v8 = v7;  /* 0x80096c4 */
        local_24 = v8;  /* 0x8009620 */
        draw_string(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), arm_r0, v1, /*?*/ 0, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x8009620 */
        *(uint16_t*)arm_r2 = v8;  /* 0x80096f6 */
        if (v7 == 0) {  /* 0x80096c4 */
            v7 = *(uint16_t*)arm_r2;  /* 0x8009650 */
            v9 = 0;  /* 0x8009654 */
        } else {
            v9 = v7;  /* 0x80096c4 */
        }
    } else {
        v7 = *(uint16_t*)arm_r2;  /* 0x8009650 */
        v9 = 0;  /* 0x8009654 */
    }
    uint32_t v10 = (0x78 - (((v7 + (v4 & 0xffff)) >> 1) & 0x7fff)) & 0xffff;  /* 0x800963e */
    if (v9 == 0) v9 = *(uint16_t*)arm_r2;  /* 0x8009656 */
    *(uint16_t*)(arm_r13 - 0x26) = 0xb4;  /* 0x8009620 */
    *(uint16_t*)(arm_r13 - 0x22) = *(uint8_t*)(v1 + 1);  /* 0x8009620 */
    local_40 = 0;  /* 0x8009620 */
    local_3c = g_8009718;  /* 0x8009620 */
    local_28 = (v10 + v9) & 0xffff;  /* 0x8009620 */
    local_24 = v4 & 0xffff;  /* 0x8009620 */
    return draw_string(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24)) /* arguments inferred */;  /* 0x8009620 */
}

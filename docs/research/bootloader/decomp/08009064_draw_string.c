// draw_string @ 0x08009064 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 8, "recorded_instructions": 47, "rendered_instructions": 47, "rendered_exact": 45, "rendered_partial": 2, "rendered_opaque": 0, "structured_diamonds": 3, "structured_loops": 1, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 2 calls with inferred arguments; 1 store of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t draw_string(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2, uint8_t *arm_r3, uint32_t stack_0, uint32_t stack_4) {
    uint16_t local_24;
    uint32_t local_34;
    *(uint32_t*)(arm_r13 - 0x30) = arm_r0;  /* 0x8009064 */
    *(uint32_t*)(arm_r13 - 0x2c) = arm_r1;  /* 0x8009064 */
    uint32_t v1 = strlen(arm_r2) /* arguments inferred */;  /* 0x8009076 */
    uint32_t v2 = *(uint16_t*)(arm_r13 - 0x30);  /* 0x8009064 */
    uint32_t v3 = *(uint16_t*)(arm_r13 - 0x2e);  /* 0x8009064 */
    local_34 = v1;  /* 0x8009064 */
    uint32_t v4 = v2;  /* 0x800907a */
    uint32_t v5 = 0;  /* 0x8009088 */
    uint32_t v6 = v3;  /* 0x800907e */
    while ((int32_t)v5 < (int32_t)local_34) {  /* 0x8009064 */
        uint32_t v7 = *(uint8_t*)(arm_r2 + v5);  /* 0x800908a */
        if (v7 != 0xa) {  /* 0x8009090 */
            local_24 = v4;  /* 0x8009064 */
            *(uint16_t*)(arm_r13 - 0x22) = v6;  /* 0x8009064 */
            v1 = draw_glyph(*(uint32_t*)(arm_r13 - 0x24), v7, arm_r3, *(uint32_t*)arm_r13, /*?*/ *(uint32_t*)(arm_r13 + 4)) /* arguments inferred */;  /* 0x8009064 */
            uint32_t v8 = *arm_r3;  /* 0x80090c6 */
            v4 = v4 + v8;  /* 0x800908a */
            if ((int32_t)(v8 + v4) > (int32_t)(*(uint16_t*)(arm_r13 - 0x2c) + v2)) return v1;  /* 0x8009064 */
        } else {
            uint32_t v9 = arm_r3[1];  /* 0x8009098 */
            v6 = v6 + v9;  /* 0x800908a */
            if ((int32_t)(v9 + v6) > (int32_t)(*(uint16_t*)(arm_r13 - 0x2a) + v3)) return v1;  /* 0x8009064 */
            v4 = v2;  /* 0x800907a */
        }
        v5 = v5 + 1;  /* 0x800908a */
    }
    return v1;  /* 0x80090d8 */
}

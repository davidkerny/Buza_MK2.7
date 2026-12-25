// linebuf_fill_rect @ 0x080046d4 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 7, "recorded_instructions": 33, "rendered_instructions": 33, "rendered_exact": 32, "rendered_partial": 1, "rendered_opaque": 0, "structured_diamonds": 1, "structured_loops": 2, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 1 call with inferred arguments; 2 stores overwritten before any read not shown; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r14 not shown
uint32_t linebuf_fill_rect(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2, uint32_t arm_r3) {
    uint32_t local_18;
    extern uint32_t g_8004734;
    uint32_t v9, v10;
    local_18 = arm_r2;  /* 0x80046d4 */
    *(uint32_t*)(arm_r13 - 0x20) = arm_r0;  /* 0x80046d4 */
    *(uint32_t*)(arm_r13 - 0x1c) = arm_r1;  /* 0x80046d4 */
    uint32_t v1 = *(uint16_t*)(arm_r13 - 0x1e);  /* 0x80046d4 */
    uint32_t v2 = rgb888_to_rgb565_be(arm_r3, arm_r2 * v1 + *(uint16_t*)(arm_r13 - 0x20), v1) /* arguments inferred */;  /* 0x80046d4 */
    uint32_t v3 = __result_arm_r1();  /* 0x80046ee */
    int32_t v4 = *(uint16_t*)(arm_r13 - 0x1a);  /* 0x80046d4 */
    int32_t v5 = *(uint16_t*)(arm_r13 - 0x1c);  /* 0x80046d4 */
    uint32_t v6 = (v3 << 1) + g_8004734;  /* 0x80046ee */
    uint32_t v7 = 0;  /* 0x80046fe */
    uint32_t v8 = 0;  /* 0x80046fe */
    while (v4 > (int32_t)v7) {  /* 0x80046f4 */
        v9 = v6 + (v8 << 1);  /* 0x8004706 */
        v10 = 0;  /* 0x8004710 */
        while (true) {
            uint32_t v11 = v9 + 2;  /* 0x8004712 */
            if (v5 <= (int32_t)v10) break;  /* 0x80046f8 */
            *(uint8_t*)v9 = v2;  /* 0x80046ee */
            *(uint8_t*)(v9 + 1) = (v2 >> 8) & 0xff;  /* 0x80046ee */
            v10 = v10 + 1;  /* 0x8004712 */
            v9 = v11;  /* 0x8004714 */
        }
        v7 = v7 + 1;  /* 0x8004708 */
        v8 = v8 + arm_r2;  /* 0x8004708 */
    }
    return v2;  /* 0x80046ee */
}

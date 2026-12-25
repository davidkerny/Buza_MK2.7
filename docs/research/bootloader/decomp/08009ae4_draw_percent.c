// draw_percent @ 0x08009ae4 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 1, "recorded_instructions": 19, "rendered_instructions": 19, "rendered_exact": 17, "rendered_partial": 2, "rendered_opaque": 0, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 2 calls with inferred arguments; 1 store overwritten before any read not shown; saves of arm_r4, arm_r14 not shown
uint32_t draw_percent(uint32_t arm_r0, uint32_t arm_r1) {
    extern uint32_t g_8009b14, g_8009b18;
    *(uint32_t*)(arm_r13 - 0xc) = arm_r1;  /* 0x8009ae4 */
    *(uint32_t*)(arm_r13 - 0x10) = 0;  /* 0x8009ae4 */
    *(uint8_t*)(arm_r13 - 0xc) = 0;  /* 0x8009ae4 */
    sprintf(arm_r13 - 0x10, 5, g_8009b14, (arm_r1 >= 0x64 ? 0x64 : arm_r1)) /* arguments inferred */;  /* 0x8009ae4 */
    return draw_status_with_value(arm_r0, arm_r13 - 0x10, g_8009b18) /* arguments inferred */;  /* 0x8009ae4 */
}

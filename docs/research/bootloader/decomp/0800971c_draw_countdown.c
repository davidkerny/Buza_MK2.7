// draw_countdown @ 0x0800971c — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 1, "recorded_instructions": 16, "rendered_instructions": 16, "rendered_exact": 14, "rendered_partial": 2, "rendered_opaque": 0, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 2 calls with inferred arguments; 1 store overwritten before any read not shown; saves of arm_r4, arm_r14 not shown
uint32_t draw_countdown(uint32_t arm_r0, uint32_t arm_r1) {
    extern uint32_t g_8009744, g_8009748;
    *(uint32_t*)(arm_r13 - 0xc) = arm_r1;  /* 0x800971c */
    *(uint32_t*)(arm_r13 - 0x10) = 0;  /* 0x800971c */
    *(uint8_t*)(arm_r13 - 0xc) = 0;  /* 0x800971c */
    sprintf(arm_r13 - 0x10, 5, g_8009744, arm_r1) /* arguments inferred */;  /* 0x800971c */
    return draw_status_with_value(arm_r0, arm_r13 - 0x10, g_8009748) /* arguments inferred */;  /* 0x800971c */
}

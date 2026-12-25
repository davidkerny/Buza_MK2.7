// font_get @ 0x0800861c — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 1, "recorded_instructions": 5, "rendered_instructions": 5, "rendered_exact": 5, "rendered_partial": 0, "rendered_opaque": 0, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
uint32_t font_get(uint32_t arm_r0) {
    extern uint32_t g_800862c;
    return *(uint32_t*)(arm_r0 * 6 + g_800862c + 0x23c);  /* 0x800861c */
}

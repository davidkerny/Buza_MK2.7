// rgb888_to_rgb565_be @ 0x080046b6 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 1, "recorded_instructions": 10, "rendered_instructions": 10, "rendered_exact": 10, "rendered_partial": 0, "rendered_opaque": 0, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
uint32_t rgb888_to_rgb565_be(uint32_t arm_r0) {
    extern uint32_t g_80046d0;
    return __byte_swap_lane_bits16_32((g_80046d0 & (arm_r0 << 8)) | (((arm_r0 >> 0x13) & 0x1f) | ((arm_r0 >> 5) & 0x7e0))) & 0xffff;  /* 0x80046b6 */
}

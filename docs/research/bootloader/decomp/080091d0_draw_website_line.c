// draw_website_line @ 0x080091d0 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 1, "recorded_instructions": 34, "rendered_instructions": 34, "rendered_exact": 30, "rendered_partial": 4, "rendered_opaque": 0, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 4 calls with inferred arguments; a callee given a frame address touches only the object there; 3 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r14 not shown
uint32_t draw_website_line(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    uint16_t local_38, local_34;
    uint32_t local_30;
    extern uint32_t g_800922c;
    uint32_t v1 = font_get(1) /* arguments inferred */;  /* 0x80091d8 */
    uint32_t v2 = __result_arm_r1();  /* 0x80091da */
    local_30 = 0;  /* 0x80091d0 */
    memset(arm_r13 - 0x2c, 0, 0x1a) /* arguments inferred */;  /* 0x80091d0 */
    sprintf(&local_30, 0x1e, g_800922c, arm_r0, /*?*/ v2) /* arguments inferred */;  /* 0x80091d0 */
    local_38 = 0xa;  /* 0x80091d0 */
    *(uint16_t*)(arm_r13 - 0x36) = local_34 = 0xdc;  /* 0x80091d0 */
    *(uint16_t*)(arm_r13 - 0x32) = 0x28;  /* 0x80091d0 */
    return draw_string(*(uint32_t*)(arm_r13 - 0x38), *(uint32_t*)(arm_r13 - 0x34), &local_30, v1, /*?*/ arm_r2, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x80091d0 */
}

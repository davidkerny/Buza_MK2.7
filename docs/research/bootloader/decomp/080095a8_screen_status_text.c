// screen_status_text @ 0x080095a8 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 1, "recorded_instructions": 39, "rendered_instructions": 39, "rendered_exact": 35, "rendered_partial": 4, "rendered_opaque": 0, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 4 calls with inferred arguments; 2 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r14 not shown
uint32_t screen_status_text(uint32_t arm_r0) {
    uint16_t local_28, local_24;
    uint32_t local_2c;
    uint32_t v1 = font_get(3) /* arguments inferred */;  /* 0x80095b0 */
    uint8_t v2 = *(uint8_t*)(v1 + 1);  /* 0x80095b2 */
    uint32_t v3 = text_extent((uint32_t)*(uint8_t*)v1, (uint32_t)v2, arm_r0) /* arguments inferred */;  /* 0x80095b2 */
    local_28 = 0;  /* 0x80095a8 */
    *(uint16_t*)(arm_r13 - 0x26) = 0xb4;  /* 0x80095a8 */
    local_24 = 0xf0;  /* 0x80095a8 */
    *(uint16_t*)(arm_r13 - 0x22) = v2;  /* 0x80095a8 */
    local_2c = v3;  /* 0x80095a8 */
    lcd_fill_rect(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), 0, 0xf0) /* arguments inferred */;  /* 0x80095a8 */
    local_28 = 0x78 - ((v3 & 0xffff) >> 1);  /* 0x80095a8 */
    *(uint16_t*)(arm_r13 - 0x26) = 0xb4;  /* 0x80095a8 */
    local_24 = v3 & 0xffff;  /* 0x80095a8 */
    *(uint16_t*)(arm_r13 - 0x22) = *(uint8_t*)(v1 + 1);  /* 0x80095a8 */
    return draw_string(*(uint32_t*)(arm_r13 - 0x28), *(uint32_t*)(arm_r13 - 0x24), arm_r0, v1, /*?*/ 0, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x80095a8 */
}

// lcd_raset @ 0x08008734 — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 1, "recorded_instructions": 13, "rendered_instructions": 13, "rendered_exact": 11, "rendered_partial": 1, "rendered_opaque": 1, "structured_diamonds": 0, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 1 call with inferred arguments; 1 store of stack arguments shown only as the arguments of their calls; saves of arm_r14 not shown
void lcd_raset(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    *(uint32_t*)(arm_r13 - 0xc) = arm_r1;  /* 0x8008734 */
    *(uint32_t*)(arm_r13 - 8) = arm_r2;  /* 0x8008734 */
    *(uint8_t*)(arm_r13 - 0xc) = arm_r0 >> 8;  /* 0x8008734 */
    *(uint8_t*)(arm_r13 - 0xb) = arm_r0;  /* 0x8008734 */
    *(uint8_t*)(arm_r13 - 9) = arm_r1;  /* 0x8008734 */
    *(uint8_t*)(arm_r13 - 0xa) = arm_r1 >> 8;  /* 0x8008734 */
    lcd_cmd(0x2b, arm_r13 - 0xc, 4, arm_r1 >> 8, /*?*/ arm_r0) /* arguments inferred */;  /* 0x8008734 */
    __unknown_continuation(); /* opaque memory: ARM32 control or predication effect is unsupported */  /* 0x8008758 */
}

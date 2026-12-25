// progress_bar @ 0x08008b6c — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 6, "recorded_instructions": 47, "rendered_instructions": 47, "rendered_exact": 44, "rendered_partial": 2, "rendered_opaque": 1, "structured_diamonds": 4, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 1 call with inferred arguments; 3 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r14 not shown
void progress_bar(uint32_t arm_r0, uint32_t arm_r1) {
    extern uint32_t g_8008c78;
    *(uint32_t*)(arm_r13 - 0x24) = arm_d8;  /* 0x8008b6c */
    *(uint32_t*)(arm_r13 - 0x20) = (uint32_t)(arm_d8 >> 32);  /* 0x8008b6c */
    uint16_t v1 = *(uint16_t*)arm_r0;  /* 0x8008b76 */
    if (v1 != 0) {  /* 0x8008b76 */
        if (*(uint16_t*)arm_r0 >= arm_r1) return;  /* 0x8008b80 */
        __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x8008bd6 */
        __unknown_continuation(); /* opaque memory: ARM32 control or predication effect is unsupported */  /* 0x8008bee */
    }
    *(uint16_t*)(arm_r13 - 0x30) = 0x10;  /* 0x8008b6c */
    *(uint16_t*)(arm_r13 - 0x2e) = 0x94;  /* 0x8008b6c */
    *(uint16_t*)(arm_r13 - 0x2c) = 0xce;  /* 0x8008b6c */
    *(uint16_t*)(arm_r13 - 0x2a) = 0xc;  /* 0x8008b6c */
    draw_rounded_rect_aa(*(uint32_t*)(arm_r13 - 0x30), *(uint32_t*)(arm_r13 - 0x2c), (uint32_t)v1, g_8008c78, /*?*/ 6, /*?*/ 0xf, /*?*/ (uint32_t)v1) /* arguments inferred */;  /* 0x8008b6c */
    if (arm_r1 == 0) return;  /* 0x8008b8c */
    if (*(uint16_t*)arm_r0 < arm_r1) {  /* 0x8008b80 */
        __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x8008bd6 */
        __unknown_continuation(); /* opaque memory: ARM32 control or predication effect is unsupported */  /* 0x8008bee */
    }
}  /* 0x8008b8c */

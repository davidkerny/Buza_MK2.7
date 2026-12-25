// lcd_cmd @ 0x08008690 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 11, "recorded_instructions": 45, "rendered_instructions": 45, "rendered_exact": 41, "rendered_partial": 4, "rendered_opaque": 0, "structured_diamonds": 7, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 4 calls with inferred arguments; a callee given a frame address touches only the object there; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r14 not shown
uint32_t lcd_cmd(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    uint32_t local_20;
    extern uint32_t g_8008700, g_8008704, g_8008708, g_8008648, g_800864c;
    uint8_t v3;
    local_20 = arm_r0;  /* 0x8008690 */
    *(uint32_t*)(arm_r13 - 0x1c) = arm_r1;  /* 0x8008690 */
    *(uint32_t*)(arm_r13 - 0x18) = arm_r2;  /* 0x8008690 */
    uint32_t v1 = g_8008700 + 0x504;  /* 0x8008694 */
    bool v2 = (*(uint8_t*)v1 & 1) == 0;  /* 0x8008696 */
    if (v2) {  /* 0x800869a */
        v3 = arm_r0;
    } else {
        v3 = lcd_cs_low();  /* 0x80086a4 */
    }
    uint32_t v4 = *(uint8_t*)v1;  /* 0x8008696 */
    if ((int32_t)(v4 << 0x1e) < 0) {  /* 0x80086a8 */
        *(uint32_t*)(g_8008704 + 0x18) = 0x8000000;  /* 0x80086b0 */
        *(uint8_t*)v1 = v4 & 0xfd;  /* 0x8008696 */
    }
    *(uint8_t*)(arm_r13 - 0x19) = v3;  /* 0x8008690 */
    uint32_t v5 = HAL_SPI_Transmit(g_8008708, arm_r13 - 0x19, 1, 0xffffffff) /* arguments inferred */;  /* 0x8008690 */
    if (arm_r1 != 0 && arm_r2 != 0) {  /* 0x80086d4 */
        lcd_rs_data();  /* 0x80086d8 */
        v5 = HAL_SPI_Transmit(g_8008708, arm_r1, arm_r2, 0xffffffff) /* arguments inferred */;  /* 0x80086dc */
    }
    if (v2) return v5;  /* 0x800869a */
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v6 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v6 = *(uint8_t*)v6 | 1;  /* 0x800863a */
    return v5;  /* 0x8008646 */
}

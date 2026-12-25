// lcd_send_linebuf @ 0x0800cb2c — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 8, "recorded_instructions": 28, "rendered_instructions": 28, "rendered_exact": 25, "rendered_partial": 3, "rendered_opaque": 0, "structured_diamonds": 3, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 3 calls with inferred arguments; saves of arm_r4, arm_r5, arm_r6, arm_r14 not shown
uint32_t lcd_send_linebuf(uint32_t arm_r0) {
    extern uint32_t g_800cb64, g_800cb68, g_800cb6c, g_8008648, g_800864c;
    uint32_t v1 = g_800cb64;  /* 0x800cb2e */
    bool v2 = (*(uint8_t*)v1 & 1) == 0;  /* 0x800cb2e */
    if (!v2) lcd_cs_low();  /* 0x800cb32 */
    if ((int32_t)((uint32_t)*(uint8_t*)v1 << 0x1e) >= 0) lcd_rs_data();  /* 0x800cb2e */
    uint32_t v3 = HAL_SPI_Transmit(g_800cb6c, g_800cb68, arm_r0, 0xffffffff) /* arguments inferred */;  /* 0x800cb48 */
    if (v2) return v3;  /* 0x800cb32 */
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v4 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v4 = *(uint8_t*)v4 | 1;  /* 0x800863a */
    return v3;  /* 0x8008646 */
}

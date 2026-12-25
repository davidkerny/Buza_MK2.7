// draw_rounded_rect_aa @ 0x08008902 — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 27, "recorded_instructions": 216, "rendered_instructions": 216, "rendered_exact": 205, "rendered_partial": 9, "rendered_opaque": 2, "structured_diamonds": 12, "structured_loops": 4, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 9 calls with inferred arguments; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
void draw_rounded_rect_aa(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2, uint32_t arm_r3, uint32_t stack_0, uint32_t stack_4) {
    extern uint32_t g_8008b68;
    uint32_t v3, v10, v11, v15, v16, v18, v19;
    *(uint32_t*)(arm_r13 - 0x30) = arm_d8;  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x2c) = (uint32_t)(arm_d8 >> 32);  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x28) = arm_d9;  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x24) = (uint32_t)(arm_d9 >> 32);  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x60) = arm_r0;  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x5c) = arm_r1;  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x84) = arm_r2;  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x80) = *(uint8_t*)(arm_r13 + 4);  /* 0x8008902 */
    if (*(uint16_t*)(arm_r13 - 0x5c) == 0) return;  /* 0x8008902 */
    uint16_t v1 = *(uint16_t*)(arm_r13 - 0x5a);  /* 0x8008902 */
    if (v1 == 0) return;  /* 0x800892e */
    uint32_t v2 = *(uint16_t*)(arm_r13 - 0x60);  /* 0x8008902 */
    *(uint32_t*)(arm_r13 - 0x7c) = v2;  /* 0x8008902 */
    if (v2 > 0xef || *(uint16_t*)(arm_r13 - 0x5e) >= 0x140) return;  /* 0x8008902 */
    v3 = (v1 <= 0xf) ? 1 : (v1 & 0xf) != 0 ? 1 : (uint32_t)v1 & 0xf;  /* 0x800892e */
    *(uint32_t*)(arm_r13 - 0x64) = ((uint32_t)v1 >> 4) + v3;  /* 0x8008902 */
    __opaque("ARM32 scalar effect is unsupported", memory);  /* 0x8008966 */
    *(uint32_t*)(unknown_arm_r13_8008966 + 0x1c) = unknown_arm_r3_8008966;  /* 0x8008966 */
    *(uint32_t*)(unknown_arm_r13_8008966 + 8) = 0;  /* 0x8008966 */
    *(uint32_t*)(unknown_arm_r13_8008966 + 0x18) = unknown_arm_r8_8008966 & 0xffff;  /* 0x8008966 */
    *(uint32_t*)(unknown_arm_r13_8008966 + 0x28) = unknown_arm_r4_8008966 - unknown_arm_r8_8008966;  /* 0x8008966 */
    while (true) {
        uint32_t v4 = *(uint16_t*)(unknown_arm_r13_8008966 + 8);  /* 0x8008966 */
        uint32_t v5 = (unknown_arm_r6_8008966 + (((v4 << 0xc) - v4) << 4)) & 0xffff;  /* 0x8008966 */
        if (*(uint32_t*)(unknown_arm_r13_8008966 + 8) == *(uint32_t*)(unknown_arm_r13_8008966 + 0x2c)) break;  /* 0x8008966 */
        uint32_t v6 = (v4 << 4) & 0xffff;  /* 0x800899c */
        *(uint32_t*)(unknown_arm_r13_8008966 + 0x20) = v6;  /* 0x8008966 */
        uint32_t v7 = ((unknown_arm_r6_8008966 - v6) & 0xffff) >= 0x10 ? 0x10 : v5;  /* 0x8008966 */
        *(uint16_t*)(unknown_arm_r13_8008966 + 0x38) = *(uint16_t*)(unknown_arm_r13_8008966 + 0x3a) = 0;  /* 0x8008966 */
        *(uint16_t*)(unknown_arm_r13_8008966 + 0x3c) = (uint16_t)unknown_arm_r4_8008966;  /* 0x8008966 */
        *(uint16_t*)(unknown_arm_r13_8008966 + 0x3e) = v7;  /* 0x8008966 */
        linebuf_fill_rect(*(uint32_t*)(unknown_arm_r13_8008966 + 0x38), *(uint32_t*)(unknown_arm_r13_8008966 + 0x3c)) /* arguments inferred */;  /* 0x8008966 */
        *(uint32_t*)unknown_arm_r13_8008966 = 0;  /* 0x8008966 */
        *(uint32_t*)(unknown_arm_r13_8008966 + 0x24) = unknown_arm_r6_8008966 - unknown_arm_r8_8008966;  /* 0x8008966 */
        while ((int32_t)v7 > (int32_t)*(uint32_t*)unknown_arm_r13_8008966) {  /* 0x8008966 */
            *(uint32_t*)(unknown_arm_r13_8008966 + 4) = *(uint16_t*)unknown_arm_r13_8008966;  /* 0x8008966 */
            uint32_t v8 = (*(uint32_t*)(unknown_arm_r13_8008966 + 0x20) + (*(uint32_t*)unknown_arm_r13_8008966 & 0xffff)) & 0xffff;  /* 0x8008966 */
            if (*(uint32_t*)(unknown_arm_r13_8008966 + 0x18) <= v8) {  /* 0x8008966 */
                if ((int32_t)*(uint32_t*)(unknown_arm_r13_8008966 + 0x24) <= (int32_t)v8) {  /* 0x8008966 */
                    uint32_t v9 = v8 - *(uint32_t*)(unknown_arm_r13_8008966 + 0x24);  /* 0x8008966 */
                    v10 = 0;  /* 0x8008aa0 */
                    v11 = 0;  /* 0x8008aa0 */
                    do {
                        uint32_t v12 = v10 * v10 + v9 * v9;  /* 0x8008a9e */
                        v10 = v10 + 1;  /* 0x8008aa6 */
                        v11 = (int32_t)v12 < (int32_t)*(uint32_t*)(unknown_arm_r13_8008966 + 0x1c) ? v11 + 1 : v11;  /* 0x8008966 */
                    } while ((int32_t)unknown_arm_r8_8008966 > (int32_t)v10);  /* 0x8008966 */
                    if (v11 != 0) {  /* 0x8008ab4 */
                        uint32_t v13 = v11 & 0xffff;  /* 0x8008ab4 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x50) = v13 + *(uint32_t*)(unknown_arm_r13_8008966 + 0x28);  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x52) = *(uint32_t*)(unknown_arm_r13_8008966 + 4);  /* 0x8008966 */
                        uint16_t v14 = (*(uint32_t*)(unknown_arm_r13_8008966 + 0x18) - v13) & 0xffff;  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x54) = v14;  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x56) = 1;  /* 0x8008966 */
                        linebuf_fill_rect(*(uint32_t*)(unknown_arm_r13_8008966 + 0x50), *(uint32_t*)(unknown_arm_r13_8008966 + 0x54)) /* arguments inferred */;  /* 0x8008966 */
                        if ((int32_t)(*(uint32_t*)(unknown_arm_r13_8008966 + 0x10) << 0x1e) < 0) {  /* 0x8008966 */
                            *(uint16_t*)(unknown_arm_r13_8008966 + 0x58) = 0;  /* 0x8008966 */
                            *(uint16_t*)(unknown_arm_r13_8008966 + 0x5a) = *(uint32_t*)(unknown_arm_r13_8008966 + 4);  /* 0x8008966 */
                            *(uint16_t*)(unknown_arm_r13_8008966 + 0x5c) = v14;  /* 0x8008966 */
                            *(uint16_t*)(unknown_arm_r13_8008966 + 0x5e) = 1;  /* 0x8008966 */
                            v15 = *(uint32_t*)(unknown_arm_r13_8008966 + 0x58);  /* 0x8008966 */
                            v16 = *(uint32_t*)(unknown_arm_r13_8008966 + 0x5c);  /* 0x8008966 */
                            linebuf_fill_rect(v15, v16) /* arguments inferred */;  /* 0x8008a88 */
                        }
                    }
                }
            } else {
                uint32_t v17 = unknown_arm_r8_8008966 - 1 - v8;  /* 0x8008966 */
                v18 = 0;  /* 0x8008a16 */
                v19 = 0;  /* 0x8008a16 */
                do {
                    uint32_t v20 = v18 * v18 + v17 * v17;  /* 0x8008a14 */
                    v18 = v18 + 1;  /* 0x8008a1c */
                    v19 = (int32_t)v20 < (int32_t)*(uint32_t*)(unknown_arm_r13_8008966 + 0x1c) ? v19 + 1 : v19;  /* 0x8008966 */
                } while ((int32_t)unknown_arm_r8_8008966 > (int32_t)v18);  /* 0x8008966 */
                if (v19 != 0) {  /* 0x8008a2a */
                    uint32_t v21 = v19 & 0xffff;  /* 0x8008a2a */
                    *(uint16_t*)(unknown_arm_r13_8008966 + 0x40) = v21 + *(uint32_t*)(unknown_arm_r13_8008966 + 0x28);  /* 0x8008966 */
                    *(uint16_t*)(unknown_arm_r13_8008966 + 0x42) = *(uint32_t*)(unknown_arm_r13_8008966 + 4);  /* 0x8008966 */
                    uint16_t v22 = (*(uint32_t*)(unknown_arm_r13_8008966 + 0x18) - v21) & 0xffff;  /* 0x8008966 */
                    *(uint16_t*)(unknown_arm_r13_8008966 + 0x44) = v22;  /* 0x8008966 */
                    *(uint16_t*)(unknown_arm_r13_8008966 + 0x46) = 1;  /* 0x8008966 */
                    linebuf_fill_rect(*(uint32_t*)(unknown_arm_r13_8008966 + 0x40), *(uint32_t*)(unknown_arm_r13_8008966 + 0x44)) /* arguments inferred */;  /* 0x8008966 */
                    if ((int32_t)(*(uint32_t*)(unknown_arm_r13_8008966 + 0x10) << 0x1f) < 0) {  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x48) = 0;  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x4a) = *(uint32_t*)(unknown_arm_r13_8008966 + 4);  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x4c) = v22;  /* 0x8008966 */
                        *(uint16_t*)(unknown_arm_r13_8008966 + 0x4e) = 1;  /* 0x8008966 */
                        v15 = *(uint32_t*)(unknown_arm_r13_8008966 + 0x48);  /* 0x8008966 */
                        v16 = *(uint32_t*)(unknown_arm_r13_8008966 + 0x4c);  /* 0x8008966 */
                        linebuf_fill_rect(v15, v16) /* arguments inferred */;  /* 0x8008a88 */
                    }
                }
            }
            *(uint32_t*)unknown_arm_r13_8008966 = *(uint32_t*)unknown_arm_r13_8008966 + 1;  /* 0x8008966 */
        }
        lcd_cs_low();  /* 0x8008b18 */
        lcd_caset(*(uint32_t*)(unknown_arm_r13_8008966 + 0x14), (*(uint32_t*)(unknown_arm_r13_8008966 + 0x14) + unknown_arm_r4_8008966 - 1) & 0xffff) /* arguments inferred */;  /* 0x8008966 */
        lcd_raset(/* unknown arguments */);  /* 0x8008b34 */
        __opaque("ARM32 scalar effect is unsupported", memory);  /* 0x8008b38 */
        lcd_cmd(0x2c, g_8008b68, (unknown_arm_r2_8008b38 << 1) & 0xffff) /* arguments inferred */;  /* 0x8008b38 */
        lcd_cs_high();  /* 0x8008b48 */
        *(uint32_t*)(unknown_arm_r13_8008b38 + 8) = *(uint32_t*)(unknown_arm_r13_8008b38 + 8) + 1;  /* 0x8008b38 */
    }
}  /* 0x8008b62 */

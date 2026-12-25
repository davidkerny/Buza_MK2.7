// draw_glyph @ 0x08008e80 — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 35, "recorded_instructions": 285, "rendered_instructions": 285, "rendered_exact": 268, "rendered_partial": 16, "rendered_opaque": 1, "structured_diamonds": 10, "structured_loops": 6, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 14 calls with inferred arguments
uint32_t draw_glyph(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2, uint32_t arm_r3, uint32_t stack_0) {
    extern uint32_t g_8009060, g_80088d0, g_8008648, g_800864c;
    uint16_t v46;
    uint32_t v17, v19, v20, v24, v25, v29, v37, v38, v39, v40, v41, v42, v43, v45, v47;
    *(uint32_t*)(arm_r13 - 0x20) = arm_r4;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x1c) = arm_r5;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x18) = arm_r6;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x14) = arm_r8;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x10) = arm_r9;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0xc) = arm_r10;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 8) = arm_r11;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 4) = arm_r14;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x44) = arm_r0;  /* 0x8008e80 */
    *(uint32_t*)(arm_r13 - 0x6c) = arm_r0 & 0xffff;  /* 0x8008e80 */
    *(uint32_t*)(arm_r13 - 0x68) = arm_r0 >> 0x10;  /* 0x8008e80 */
    uint32_t v1 = *(uint8_t*)arm_r2;  /* 0x8008e94 */
    *(uint32_t*)(arm_r13 - 0x70) = *(uint32_t*)(arm_r13 - 0x64) = v1;  /* 0x8008e80 */
    uint8_t v2 = *(uint8_t*)(arm_r2 + 1);  /* 0x8008e9a */
    uint32_t v3 = v2;  /* 0x8008e9a */
    *(uint32_t*)(arm_r13 - 0x58) = v3;  /* 0x8008e80 */
    uint32_t v4 = *(uint8_t*)(arm_r2 + 0xb);  /* 0x8008ea0 */
    uint32_t v5 = *(uint32_t*)arm_r13;  /* 0x8008ea2 */
    if (v4 > arm_r1 || *(uint8_t*)(arm_r2 + 0xc) < arm_r1) {  /* 0x8008ea0 */
        *(uint16_t*)(arm_r13 - 0x40) = *(uint32_t*)(arm_r13 - 0x6c);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x3e) = *(uint32_t*)(arm_r13 - 0x68);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x3c) = *(uint32_t*)(arm_r13 - 0x64);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x3a) = v2;  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x20) = *(uint32_t*)(arm_r13 - 0x20);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x1c) = *(uint32_t*)(arm_r13 - 0x1c);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x18) = *(uint32_t*)(arm_r13 - 0x18);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x14) = *(uint32_t*)(arm_r13 - 0x14);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x10) = *(uint32_t*)(arm_r13 - 0x10);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0xc) = *(uint32_t*)(arm_r13 - 0xc);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 8) = *(uint32_t*)(arm_r13 - 8);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 4) = *(uint32_t*)(arm_r13 - 4);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x40) = *(uint32_t*)(arm_r13 - 0x40);  /* 0x80087ac */
        *(uint32_t*)(arm_r13 - 0x3c) = *(uint32_t*)(arm_r13 - 0x3c);  /* 0x80087ac */
        uint32_t v6 = *(uint16_t*)(arm_r13 - 0x3a);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x38) = *(uint16_t*)(arm_r13 - 0x40);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x2c) = *(uint16_t*)(arm_r13 - 0x3e);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x36) = *(uint16_t*)(arm_r13 - 0x40) + (uint32_t)*(uint16_t*)(arm_r13 - 0x3c);  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x2a) = *(uint16_t*)(arm_r13 - 0x3e) + v6;  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x32) = 0xf0;  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x26) = 0x140;  /* 0x80087ac */
        *(uint16_t*)(arm_r13 - 0x34) = *(uint16_t*)(arm_r13 - 0x30) = *(uint16_t*)(arm_r13 - 0x2e) = *(uint16_t*)(arm_r13 - 0x28) = *(uint16_t*)(arm_r13 - 0x24) = *(uint16_t*)(arm_r13 - 0x22) = 0;  /* 0x80087ac */
        rect_clip(arm_r13 - 0x38, v6, 0xf0, 0x140) /* arguments inferred */;  /* 0x80087ac */
        uint32_t v7 = rect_clip(arm_r13 - 0x2c) /* arguments inferred */;  /* 0x80087ac */
        uint32_t v8 = *(uint16_t*)(arm_r13 - 0x30);  /* 0x80087ac */
        uint32_t v9 = *(uint16_t*)(arm_r13 - 0x2e);  /* 0x80087ac */
        uint32_t v10 = *(uint16_t*)(arm_r13 - 0x24);  /* 0x80087ac */
        uint32_t v11 = *(uint16_t*)(arm_r13 - 0x22);  /* 0x80087ac */
        uint32_t v12 = (v9 - v8) & 0xffff;  /* 0x8008814 */
        if (v12 == 0) return v7;  /* 0x8008810 */
        uint32_t v13 = (v11 - v10) & 0xffff;  /* 0x800881c */
        if (v13 == 0) return v7;  /* 0x8008810 */
        uint16_t v14 = rgb888_to_rgb565_be(arm_r3, v9) /* arguments inferred */;  /* 0x8008818 */
        uint32_t v15 = v13 * v12;  /* 0x8008828 */
        uint32_t v16 = (v15 << 1) / 0x1e00;  /* 0x800883e */
        v17 = g_80088d0;  /* 0x8008850 */
        uint32_t v18 = v16 * 0x1e00;  /* 0x8008844 */
        if ((v15 << 1) < 0x1e00) {  /* 0x800883e */
            v19 = v15 & 0xffff;  /* 0x800883e */
            while (true) {
                v19 = (v19 - 1) & 0xffff;  /* 0x8008876 */
                if (v19 == 0xffff) break;  /* 0x8008872 */
                *(uint16_t*)v17 = v14;  /* 0x800883a */
                v17 = v17 + 2;  /* 0x8008876 */
            }
        } else {
            v20 = 0;  /* 0x80087d6 */
            while (true) {
                uint32_t v21 = v17 + v20;  /* 0x8008850 */
                uint32_t v22 = v20 + 2;  /* 0x8008860 */
                if (v20 == 0x1e00) break;  /* 0x800885c */
                *(uint16_t*)v21 = v14;  /* 0x800883a */
                v20 = v22;  /* 0x8008864 */
            }
        }
        lcd_cs_low();  /* 0x8008886 */
        uint32_t v23 = __result_arm_r1();  /* 0x8008886 */
        lcd_caset(v8, v23 & 0xffff) /* arguments inferred */;  /* 0x8008814 */
        lcd_raset(v10, (v11 - 1) & 0xffff) /* arguments inferred */;  /* 0x800881c */
        v24 = lcd_cmd(0x2c, 0, 0) /* arguments inferred */;  /* 0x800889c */
        v25 = 0;  /* 0x80088a6 */
        while ((int32_t)v25 < (int32_t)v16) {  /* 0x800884c */
            v24 = lcd_send_linebuf(0x1e00) /* arguments inferred */;  /* 0x80088ac */
            v25 = v25 + 1;  /* 0x80088a8 */
        }
        if ((v15 << 1) != v18) v24 = lcd_send_linebuf(((v15 << 1) - v18) & 0xffff) /* arguments inferred */;  /* 0x800883e */
    } else {
        uint32_t v26 = *(uint8_t*)(arm_r2 + 2);  /* 0x8008eb2 */
        *(uint32_t*)(arm_r13 - 0x5c) = v26;  /* 0x8008e80 */
        uint32_t v27 = zw_arm_udiv32(v26 << 3, *(uint32_t*)(arm_r13 - 0x70));  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x60) = (__shift_left32(1, v27 & 0xff & 0xff) - 1) & 0xff;  /* 0x8008e80 */
        uint32_t v28 = *(uint32_t*)(arm_r2 + 7);  /* 0x8008ece */
        *(uint32_t*)(arm_r13 - 0x74) = v27 & 0xff;  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x54) = *(uint32_t*)(arm_r13 - 0x5c) * v3 * (arm_r1 - v4) + v28;  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x50) = (arm_r3 >> 8) & 0xff;  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x4c) = (v5 >> 8) & 0xff;  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x48) = v5 >> 0x10;  /* 0x8008e80 */
        v29 = 0;  /* 0x8008ef2 */
        while ((int32_t)*(uint32_t*)(arm_r13 - 0x60) >= (int32_t)v29) {  /* 0x8008e80 */
            uint32_t v30 = zw_arm_udiv32((v29 << 8) - v29, *(uint32_t*)(arm_r13 - 0x60));  /* 0x8008e80 */
            uint32_t v31 = 0xff - (v30 & 0xff);  /* 0x8008f88 */
            uint32_t v32 = (*(uint32_t*)(arm_r13 - 0x50) * v31 + (v30 & 0xff) * *(uint32_t*)(arm_r13 - 0x4c)) / 0xff;  /* 0x8008e80 */
            uint32_t v33 = ((arm_r3 >> 0x10) * v31 + (v30 & 0xff) * *(uint32_t*)(arm_r13 - 0x48)) / 0xff;  /* 0x8008e80 */
            uint32_t v34 = (v32 << 8) & 0xffff;  /* 0x8008f9c */
            uint32_t v35 = (v30 & 0xff) * (v5 & 0xff);  /* 0x8008ea2 */
            uint32_t v36 = (v31 * (arm_r3 & 0xff) + v35) / 0xff;  /* 0x8008ef6 */
            *(uint16_t*)(arm_r13 - 0x40 + v29 * 2) = rgb888_to_rgb565_be(((v33 << 0x10) & 0xff0000) | v34 | (v36 & 0xff), v35, v36 & 0xff, v34) /* arguments inferred */;  /* 0x8008e80 */
            v29 = v29 + 1;  /* 0x8008f00 */
        }
        v37 = g_8009060;  /* 0x8008f0a */
        v38 = zw_arm_udiv32(8, *(uint32_t*)(arm_r13 - 0x74));  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x50) = *(uint32_t*)(arm_r13 - 0x70) << 1;  /* 0x8008e80 */
        *(uint32_t*)(arm_r13 - 0x4c) = 8 - *(uint32_t*)(arm_r13 - 0x74);  /* 0x8008e80 */
        v39 = arm_r2;
        v40 = 0;  /* 0x8008f18 */
        v41 = arm_r13 - 0x78;  /* 0x8008e80 */
        v42 = 0;  /* 0x8008f18 */
        while ((int32_t)*(uint32_t*)(v41 + 0x20) > (int32_t)v40) {  /* 0x8008f28 */
            v43 = 0;  /* 0x8008f32 */
            while ((int32_t)*(uint32_t*)(v41 + 8) > (int32_t)v43) {  /* 0x8008f36 */
                uint32_t v44 = zw_arm_udiv32(v43, v38);  /* 0x8008f36 */
                v45 = *(uint32_t*)(v39 + 3);  /* 0x8008f36 */
                if (v43 == v38 * v44) {  /* 0x8008f36 */
                    __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x8008f56 */
                    __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x8008f5a */
                    v39 = unknown_arm_r4_8008f5a;  /* 0x8008f5a */
                    v37 = unknown_arm_r8_8008f5a;  /* 0x8008f5a */
                    v45 = unknown_arm_r9_8008f5a;  /* 0x8008f5a */
                    v3 = unknown_arm_r11_8008f5a;  /* 0x8008f5a */
                    v40 = unknown_arm_r14_8008f5a;  /* 0x8008f5a */
                    v41 = unknown_arm_r13_8008f5a;  /* 0x8008f5a */
                    v43 = unknown_arm_r1_8008f5a;  /* 0x8008f5a */
                    v42 = unknown_arm_r3_8008f5a;  /* 0x8008f5a */
                    v38 = unknown_arm_r12_8008f5a;  /* 0x8008f5a */
                }
                if ((v45 & 2) == 0) {  /* 0x8008f5e */
                    v46 = *(uint16_t*)(v41 + 0x58 + (__shift_arithmetic_right32(v42, *(uint32_t*)(v41 + 0x2c) & 0xff) << 1) - 0x20);  /* 0x8008f5e */
                    v47 = __shift_left32(v42, *(uint32_t*)(v41 + 4) & 0xff);  /* 0x8008f5e */
                } else {
                    v46 = *(uint16_t*)(v41 + 0x58 + ((*(uint32_t*)(v41 + 0x18) & v42) << 1) - 0x20);  /* 0x8008f5e */
                    v47 = __shift_arithmetic_right32(v42, *(uint32_t*)(v41 + 4) & 0xff);  /* 0x8008f5e */
                }
                *(uint16_t*)(v37 + v43 * 2) = v46;  /* 0x8008f5e */
                v42 = v47 & 0xff;  /* 0x8008f76 */
                v43 = v43 + 1;  /* 0x8008f5e */
            }
            v37 = v37 + *(uint32_t*)(v41 + 0x28);  /* 0x8008f36 */
            v40 = v40 + 1;  /* 0x8008f36 */
        }
        lcd_cs_low();  /* 0x8008ffa */
        uint32_t v48 = v41 + 0xc;  /* 0x8008f28 */
        lcd_caset(*(uint32_t*)v48, (*(uint32_t*)v48 - 1 + *(uint32_t*)(v41 + 0x14)) & 0xffff) /* arguments inferred */;  /* 0x8008f28 */
        uint32_t v49 = *(uint32_t*)(v41 + 0x10);  /* 0x8008f28 */
        lcd_raset(v49, (v49 - 1 + v3) & 0xffff) /* arguments inferred */;  /* 0x8008f28 */
        __opaque("ARM32 scalar effect is unsupported", memory);  /* 0x8009020 */
        v24 = lcd_cmd(0x2c) /* arguments inferred */;  /* 0x8009028 */
    }
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v50 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v50 = *(uint8_t*)v50 | 1;  /* 0x800863a */
    return v24;  /* 0x8008630 */
}

// main @ 0x08009cf4 — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 206, "recorded_instructions": 1604, "rendered_instructions": 1604, "rendered_exact": 1495, "rendered_partial": 108, "rendered_opaque": 1, "structured_diamonds": 79, "structured_loops": 12, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 71 calls with inferred arguments; 5 stores overwritten before any read not shown; saves of arm_r11, arm_r14 not shown
void main() {
    extern uint16_t g_800ab4a;
    extern uint32_t g_8009de8, g_8009dec, g_8009df0, g_8009df4, g_8009df8, g_800a084, g_800a088, g_8009dfc, g_8009e00, g_8009e04, g_800a08c, g_800a16c, g_800a170, g_800a174, g_800a178, g_800a184, g_800a17c, g_800a180, g_800a090, g_800a094, g_800a098, g_800a5a4, g_800a5a8, g_800a568, g_800a56c, g_800a570, g_800a574, g_800a578, g_800a57c, g_800aba0, g_800aba4, g_800a580, g_800a590, g_800a594, g_800a598, g_800a59c, g_800a5a0, g_800a8b0, g_800a8b4, g_800a8b8, g_800a8c0, g_800a8c4, g_800aba8, g_800a8c8, g_800a8cc, g_800a8d0, g_800a8d4, g_800a8dc, g_800a8e0, g_800aea8, g_800aeac, g_800abbc, g_800abc0, g_800abac, g_800abb0, g_800abb4, g_800abc4;
    uint32_t v12, v18, v19, v21, v44, v66, v69, v78, v85, v87, v94, v95, v97, v99, v100, v101, v115, v121, v122, v135, v136;
    uint64_t v20;
    flags_t v67;
    uint32_t v1 = g_8009de8;  /* 0x8009cf4 */
    uint32_t v2 = g_8009dec;  /* 0x8009cf6 */
    uint32_t v3 = *(uint32_t*)v1 | 0x200;  /* 0x8009cf4 */
    *(uint32_t*)v1 = v3;  /* 0x8009cf4 */
    *(uint32_t*)v1 = *(uint32_t*)v1 | 0x400;  /* 0x8009cf4 */
    *(uint32_t*)v1 = *(uint32_t*)v1 | 0x100;  /* 0x8009cf4 */
    uint32_t v4 = ((*(uint32_t*)(v2 + 0xc) & 0xfffff8ff) << 0x10) >> 0x10;  /* 0x8009cf6 */
    uint32_t v5 = g_8009df0 | v4;  /* 0x8009d16 */
    *(uint32_t*)(v2 + 0xc) = v5;  /* 0x8009cf6 */
    HAL_InitTick_TIM6(0, v2, v4, v5) /* arguments inferred */;  /* 0x8009cf6 */
    uint32_t v6 = g_8009df4;  /* 0x8009d2e */
    *(uint32_t*)(arm_r13 - 0x2e0) = 0;  /* 0x8009cfe */
    *(uint32_t*)(v6 + 0x44) = *(uint32_t*)(v6 + 0x44) | 0x4000;  /* 0x8009d2e */
    *(uint32_t*)(arm_r13 - 0x2e0) = *(uint32_t*)(v6 + 0x44) & 0x4000;  /* 0x8009cfe */
    *(uint32_t*)(arm_r13 - 0x2e4) = 0;  /* 0x8009cfe */
    *(uint32_t*)(v6 + 0x40) = *(uint32_t*)(v6 + 0x40) | 0x10000000;  /* 0x8009d2e */
    *(uint32_t*)(arm_r13 - 0x2e4) = *(uint32_t*)(v6 + 0x40) & 0x10000000;  /* 0x8009cfe */
    *(uint32_t*)(arm_r13 - 0x2e8) = 0;  /* 0x8009cfe */
    *(uint32_t*)(v6 + 0x40) = *(uint32_t*)(v6 + 0x40) | 0x10000000;  /* 0x8009d2e */
    *(uint32_t*)(arm_r13 - 0x2e8) = *(uint32_t*)(v6 + 0x40) & 0x10000000;  /* 0x8009cfe */
    *(uint32_t*)(arm_r13 - 0x2ec) = 0;  /* 0x8009cfe */
    uint32_t v7 = g_8009df8;  /* 0x8009d70 */
    *(uint32_t*)v7 = *(uint32_t*)v7 | 0x4000;  /* 0x8009d70 */
    *(uint32_t*)(arm_r13 - 0x2ec) = *(uint32_t*)v7 & 0x4000;  /* 0x8009cfe */
    if ((*(uint32_t*)(v6 + 8) & 0xc) != 4) {  /* 0x8009d2e */
        if ((*(uint32_t*)(v6 + 8) & 0xc) == 8) {  /* 0x8009d2e */
            if ((int32_t)(*(uint32_t*)(v6 + 4) << 9) >= 0) goto L_8009e08;  /* 0x8009d2e */
            goto L_8009da2;  /* 0x8009da0 */
        }
    L_8009e08:
        uint32_t v8 = g_800a084;  /* 0x8009e0a */
        *(uint32_t*)v6 = *(uint32_t*)v6 | 0x10000;  /* 0x8009d2e */
        uint32_t v9 = g_800a088 + 0x55c;  /* 0x8009e12 */
        uint32_t v10 = *(uint32_t*)v9;  /* 0x8009e14 */
        while (true) {
            if ((int32_t)(*(uint32_t*)v8 << 0xe) < 0) goto L_8009da2;  /* 0x8009e0a */
            if (*(uint32_t*)v9 - v10 > 0x64) break;  /* 0x8009e14 */
        }
    L_8009e28:
        uint32_t v11 = g_800a08c;  /* 0x8009e28 */
        if ((*(uint32_t*)v11 & 0xf) <= 4) {  /* 0x8009e28 */
            *(uint8_t*)v11 = 5;  /* 0x8009e28 */
            if ((*(uint32_t*)v11 & 0xf) == 5) goto L_8009e36;  /* 0x8009e28 */
            v12 = arm_r13 - 0x340;  /* 0x8009cfe */
        } else {
        L_8009e36:
            uint32_t v13 = g_800a084;  /* 0x8009e36 */
            *(uint32_t*)(v13 + 8) = *(uint32_t*)(v13 + 8) | 0x1c00;  /* 0x8009e36 */
            *(uint32_t*)(v13 + 8) = *(uint32_t*)(v13 + 8) | 0xe000;  /* 0x8009e36 */
            *(uint32_t*)(v13 + 8) = *(uint32_t*)(v13 + 8) & 0xffffff0f;  /* 0x8009e36 */
            if ((int32_t)(*(uint32_t*)v13 << 6) < 0) {  /* 0x8009e36 */
                uint32_t v14 = g_800a16c;  /* 0x800a0a2 */
                *(uint32_t*)(v13 + 8) = (*(uint32_t*)(v13 + 8) & 0xfffffffc) | 2;  /* 0x8009e36 */
                uint32_t v15 = v14 + 0x55c;  /* 0x800a0a2 */
                uint32_t v16 = *(uint32_t*)v15;  /* 0x800a0ae */
                while (true) {
                    if ((*(uint32_t*)(v13 + 8) & 0xc) == 8) {  /* 0x8009e36 */
                        uint32_t v17 = g_800a170;  /* 0x800a0c0 */
                        if ((*(uint32_t*)v17 & 0xf) > 5) {  /* 0x800a0c0 */
                            *(uint8_t*)v17 = 5;  /* 0x800a0c0 */
                            if ((*(uint32_t*)v17 & 0xf) == 5) {  /* 0x800a0c0 */
                                *(uint32_t*)(v13 + 8) = (*(uint32_t*)(v13 + 8) & 0xffffe3ff) | 0x1400;  /* 0x8009e36 */
                                *(uint32_t*)(v13 + 8) = (*(uint32_t*)(v13 + 8) & 0xffff1fff) | 0x8000;  /* 0x8009e36 */
                                v18 = *(uint32_t*)(v13 + 8) & 0xc;  /* 0x8009e36 */
                                if (v18 == 4) {  /* 0x800a0e6 */
                                    v19 = g_800a184;  /* 0x800a166 */
                                    v12 = arm_r13 - 0x340;  /* 0x8009cfe */
                                } else if (v18 == 8) {  /* 0x800a0e6 */
                                    __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a13c */
                                    __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a13e */
                                    v20 = ((unknown_arm_r1_800a13e >> 6) & 0x1ff) * (uint64_t)unknown_arm_r0_800a13e;  /* 0x800a13e */
                                    v21 = sub_0800dfb4((uint32_t)v20, (uint32_t)(v20 >> 0x20), unknown_arm_r2_800a13e & 0x3f, (__arm_cond_ne(unknown_nzcv_800a13e) ? 0 : unknown_arm_r3_800a13e)) /* arguments inferred */;  /* 0x800a13e */
                                    v19 = v21 / ((((*(uint32_t*)(g_800a178 + 4) >> 0x10) & 3) + 1) << 1);  /* 0x800a150 */
                                    v12 = unknown_arm_r13_800a13e;  /* 0x800a13e */
                                } else {
                                    v19 = g_800a174;  /* 0x800a0f2 */
                                    v12 = arm_r13 - 0x340;  /* 0x8009cfe */
                                }
                                *(uint32_t*)(g_800a180) = __shift_right32(v19, (uint32_t)*(uint8_t*)(g_800a17c + ((*(uint32_t*)(g_800a178 + 8) >> 4) & 0xf) + 0xbca));  /* 0x800a0f4 */
                                HAL_InitTick_TIM6(0x10) /* arguments inferred */;  /* 0x800a10a */
                                break;  /* 0x800a12e */
                            }
                            v12 = arm_r13 - 0x340;  /* 0x8009cfe */
                            break;  /* 0x800a12a */
                        }
                        *(uint32_t*)(v13 + 8) = (*(uint32_t*)(v13 + 8) & 0xffffe3ff) | 0x1400;  /* 0x8009e36 */
                        *(uint32_t*)(v13 + 8) = (*(uint32_t*)(v13 + 8) & 0xffff1fff) | 0x8000;  /* 0x8009e36 */
                        v18 = *(uint32_t*)(v13 + 8) & 0xc;  /* 0x8009e36 */
                        if (v18 == 4) {  /* 0x800a0e6 */
                            v19 = g_800a184;  /* 0x800a166 */
                            v12 = arm_r13 - 0x340;  /* 0x8009cfe */
                            *(uint32_t*)(g_800a180) = __shift_right32(v19, (uint32_t)*(uint8_t*)(g_800a17c + ((*(uint32_t*)(g_800a178 + 8) >> 4) & 0xf) + 0xbca));  /* 0x800a0f4 */
                            HAL_InitTick_TIM6(0x10) /* arguments inferred */;  /* 0x800a10a */
                            break;  /* 0x800a168 */
                        }
                        if (v18 == 8) {  /* 0x800a0e6 */
                            __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a13c */
                            __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a13e */
                            v20 = ((unknown_arm_r1_800a13e >> 6) & 0x1ff) * (uint64_t)unknown_arm_r0_800a13e;  /* 0x800a13e */
                            v21 = sub_0800dfb4((uint32_t)v20, (uint32_t)(v20 >> 0x20), unknown_arm_r2_800a13e & 0x3f, (__arm_cond_ne(unknown_nzcv_800a13e) ? 0 : unknown_arm_r3_800a13e)) /* arguments inferred */;  /* 0x800a13e */
                            v19 = v21 / ((((*(uint32_t*)(g_800a178 + 4) >> 0x10) & 3) + 1) << 1);  /* 0x800a150 */
                            v12 = unknown_arm_r13_800a13e;  /* 0x800a13e */
                            *(uint32_t*)(g_800a180) = __shift_right32(v19, (uint32_t)*(uint8_t*)(g_800a17c + ((*(uint32_t*)(g_800a178 + 8) >> 4) & 0xf) + 0xbca));  /* 0x800a0f4 */
                            HAL_InitTick_TIM6(0x10) /* arguments inferred */;  /* 0x800a10a */
                            break;  /* 0x800a164 */
                        }
                        v19 = g_800a174;  /* 0x800a0f2 */
                        v12 = arm_r13 - 0x340;  /* 0x8009cfe */
                        *(uint32_t*)(g_800a180) = __shift_right32(v19, (uint32_t)*(uint8_t*)(g_800a17c + ((*(uint32_t*)(g_800a178 + 8) >> 4) & 0xf) + 0xbca));  /* 0x800a0f4 */
                        HAL_InitTick_TIM6(0x10) /* arguments inferred */;  /* 0x800a10a */
                        break;  /* 0x800a0f2 */
                    }
                    if (*(uint32_t*)v15 - v16 > 0x1388) {  /* 0x800a0ae */
                        v12 = arm_r13 - 0x340;  /* 0x8009cfe */
                        break;  /* 0x800a11c */
                    }
                }
            } else {
                v12 = arm_r13 - 0x340;  /* 0x8009cfe */
            }
        }
        uint32_t v22 = v12 + 0xd0;  /* 0x8009e58 */
        uint32_t v23 = v12 + 0xd4;  /* 0x8009e58 */
        *(uint32_t*)v22 = 0;  /* 0x8009e58 */
        *(uint32_t*)v23 = 0;  /* 0x8009e58 */
        uint32_t v24 = v12 + 0x50;  /* 0x8009e58 */
        uint32_t v25 = g_800a084;  /* 0x8009e5e */
        *(uint32_t*)v24 = 0;  /* 0x8009e58 */
        *(uint32_t*)(v12 + 0xd8) = 0;  /* 0x8009e58 */
        uint32_t v26 = v25 + 0x30;  /* 0x8009e5e */
        uint32_t v27 = g_800a094;  /* 0x8009e68 */
        uint32_t v28 = g_800a090;  /* 0x8009e66 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 1;  /* 0x8009e64 */
        *(uint32_t*)v24 = *(uint32_t*)v26 & 1;  /* 0x8009e60 */
        uint32_t v29 = v12 + 0x4c;  /* 0x8009e58 */
        *(uint32_t*)v29 = 0;  /* 0x8009e58 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 2;  /* 0x8009e64 */
        *(uint32_t*)v29 = *(uint32_t*)v26 & 2;  /* 0x8009e64 */
        uint32_t v30 = v12 + 0x48;  /* 0x8009e58 */
        *(uint32_t*)v30 = 0;  /* 0x8009e58 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 4;  /* 0x8009e64 */
        *(uint32_t*)v30 = *(uint32_t*)v26 & 4;  /* 0x8009e64 */
        uint32_t v31 = v12 + 0x44;  /* 0x8009e58 */
        *(uint32_t*)v31 = 0;  /* 0x8009e58 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 8;  /* 0x8009e64 */
        *(uint32_t*)v31 = *(uint32_t*)v26 & 8;  /* 0x8009e64 */
        uint32_t v32 = v12 + 0x40;  /* 0x8009e58 */
        *(uint32_t*)v32 = 0;  /* 0x8009e58 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 0x10;  /* 0x8009e64 */
        *(uint32_t*)v32 = *(uint32_t*)v26 & 0x10;  /* 0x8009e64 */
        uint32_t v33 = v12 + 0x3c;  /* 0x8009e58 */
        *(uint32_t*)v33 = 0;  /* 0x8009e58 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 0x20;  /* 0x8009e64 */
        *(uint32_t*)v33 = *(uint32_t*)v26 & 0x20;  /* 0x8009e64 */
        uint32_t v34 = v12 + 0x38;  /* 0x8009e58 */
        *(uint32_t*)v34 = 0;  /* 0x8009e58 */
        *(uint32_t*)v26 = *(uint32_t*)v26 | 0x40;  /* 0x8009e64 */
        *(uint32_t*)v34 = *(uint32_t*)v26 & 0x40;  /* 0x8009e64 */
        uint32_t v35 = v12 + 0x34;  /* 0x8009e58 */
        *(uint32_t*)v35 = 0;  /* 0x8009e58 */
        uint32_t v36 = *(uint32_t*)v26 | 0x80;  /* 0x8009e64 */
        *(uint32_t*)v26 = v36;  /* 0x8009e64 */
        *(uint32_t*)v35 = *(uint32_t*)v26 & 0x80;  /* 0x8009e64 */
        uint32_t v37 = v12 + 0xc8;  /* 0x8009e58 */
        uint32_t v38 = v12 + 0xcc;  /* 0x8009e58 */
        *(uint32_t*)v37 = 0x20;  /* 0x8009f04 */
        *(uint32_t*)v38 = 1;  /* 0x8009f04 */
        uint32_t v39 = HAL_GPIO_Init(v28, v37, v36, 0x20) /* arguments inferred */;  /* 0x8009e66 */
        *(uint32_t*)v37 = 0x80;  /* 0x8009f04 */
        *(uint32_t*)v38 = 1;  /* 0x8009f04 */
        *(uint32_t*)v23 = 2;  /* 0x8009e5a */
        *(uint32_t*)v22 = 0;  /* 0x8009e58 */
        HAL_GPIO_Init(v39 - 0x400) /* arguments inferred */;  /* 0x8009f14 */
        uint32_t v40 = v12 + 0x108;  /* 0x8009e58 */
        uint32_t v41 = v12 + 0x10c;  /* 0x8009e58 */
        *(uint32_t*)v40 = 0x40;  /* 0x8009f32 */
        *(uint32_t*)v41 = 1;  /* 0x8009f08 */
        uint32_t v42 = v12 + 0x110;  /* 0x8009e58 */
        *(uint32_t*)v42 = 1;  /* 0x8009f08 */
        *(uint32_t*)(v12 + 0x114) = 0;  /* 0x8009e58 */
        *(uint32_t*)(v12 + 0x118) = 0;  /* 0x8009e58 */
        HAL_GPIO_Init(v27, v40) /* arguments inferred */;  /* 0x8009e68 */
        *(uint32_t*)(v27 + 0x18) = 0x400000;  /* 0x8009e68 */
        uint32_t v43 = *(uint8_t*)(g_800a098);  /* 0x8009f4c */
        *(uint32_t*)v12 = v43;  /* 0x8009e58 */
        memset(v41, 0, 0x10, v43) /* arguments inferred */;  /* 0x8009e58 */
        *(uint32_t*)v42 = 1;  /* 0x8009f08 */
        *(uint32_t*)v40 = 0x80;  /* 0x8009f18 */
        HAL_GPIO_Init(v27, v40) /* arguments inferred */;  /* 0x8009e68 */
        *(uint32_t*)(v27 + 0x18) = 0x80;  /* 0x8009e68 */
        v44 = 0xa;  /* 0x8009f68 */
        while (true) {
            HAL_Delay(1) /* arguments inferred */;  /* 0x8009f74 */
            if (v44 == 1) break;  /* 0x8009f72 */
            v44 = v44 - 1;  /* 0x8009f72 */
        }
        *(uint32_t*)(v27 + 0x18) = 0x800000;  /* 0x8009e68 */
        do {
            __opaque("ARM32 scalar effect is unsupported", memory);  /* 0x8009f9e */
            if (!__arm_cond_ne(unknown_nzcv_8009f9e)) {  /* 0x8009f9e */
                uint32_t v45 = (unknown_arm_r3_8009f9e & 0xfffffffc) + 0x40013808;  /* 0x8009f9e */
                uint32_t v46 = ((unknown_arm_r3_8009f9e & 3) << 2) & 0xff;  /* 0x8009f9e */
                uint32_t v47 = __shift_left32(unknown_arm_r12_8009f9e, v46);  /* 0x8009f9e */
                uint32_t v48 = unknown_arm_r2_8009f9e ^ 0xffffffff;  /* 0x8009f9e */
                if ((*(uint32_t*)v45 & v47) == __shift_left32(unknown_arm_r14_8009f9e, v46)) {  /* 0x8009f9e */
                    *(uint32_t*)unknown_arm_r1_8009f9e = *(uint32_t*)unknown_arm_r1_8009f9e & v48;  /* 0x8009f9e */
                    *(uint32_t*)(unknown_arm_r1_8009f9e + 4) = *(uint32_t*)(unknown_arm_r1_8009f9e + 4) & v48;  /* 0x8009f9e */
                    *(uint32_t*)(unknown_arm_r1_8009f9e + 8) = *(uint32_t*)(unknown_arm_r1_8009f9e + 8) & v48;  /* 0x8009f9e */
                    *(uint32_t*)(unknown_arm_r1_8009f9e + 0xc) = *(uint32_t*)(unknown_arm_r1_8009f9e + 0xc) & v48;  /* 0x8009f9e */
                    *(uint32_t*)v45 = *(uint32_t*)v45 & (v47 ^ 0xffffffff);  /* 0x8009fa8 */
                }
                uint32_t v49 = __shift_left32(unknown_arm_r8_8009f9e, (unknown_arm_r3_8009f9e << 1) & 0xff) ^ 0xffffffff;  /* 0x8009f9e */
                *(uint32_t*)unknown_arm_r6_8009f9e = *(uint32_t*)unknown_arm_r6_8009f9e & v49;  /* 0x8009f9e */
                uint32_t v50 = ((unknown_arm_r3_8009f9e >> 3) << 2) + 0x40020820;  /* 0x8009f9e */
                *(uint32_t*)v50 = *(uint32_t*)v50 & (__shift_left32(unknown_arm_r12_8009f9e, ((unknown_arm_r3_8009f9e & 7) << 2) & 0xff) ^ 0xffffffff);  /* 0x8009f9e */
                *(uint32_t*)(unknown_arm_r6_8009f9e + 0xc) = *(uint32_t*)(unknown_arm_r6_8009f9e + 0xc) & v49;  /* 0x8009f9e */
                *(uint32_t*)(unknown_arm_r6_8009f9e + 4) = v48 & *(uint32_t*)(unknown_arm_r6_8009f9e + 4);  /* 0x8009f9e */
                *(uint32_t*)(unknown_arm_r6_8009f9e + 8) = *(uint32_t*)(unknown_arm_r6_8009f9e + 8) & v49;  /* 0x8009f9e */
            }
        } while (unknown_arm_r3_8009f9e != 0xf);  /* 0x8009f9e */
        if (unknown_arm_r4_8009f9e == 0xa && *(uint32_t*)unknown_arm_r13_8009f9e == 0xff) {  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r6_8009f9e + 0x18) = 0x40;  /* 0x8009f9e */
            HAL_RCC_DeInit(/* unknown arguments */);  /* 0x800a04e */
            uint32_t v51 = rcc_reset_all_peripherals();  /* 0x800a052 */
            __disable_irq();  /* 0x800a056 */
            jump_to_app(v51) /* arguments inferred */;  /* 0x800a052 */
            while (true) {
            }
        }
        gpio_init_pin(0x11, 1, 0, 2) /* arguments inferred */;  /* 0x800a188 */
        gpio_init_pin(0x10, 1, 0, 2) /* arguments inferred */;  /* 0x800a194 */
        gpio_init_pin(0x4b, 1, 0, 2) /* arguments inferred */;  /* 0x800a1a0 */
        gpio_init_pin(0x49, 1, 0, 2) /* arguments inferred */;  /* 0x800a1ac */
        gpio_init_pin(0x33, 1, 0, 2) /* arguments inferred */;  /* 0x800a1b8 */
        gpio_init_pin(0x3e, 1, 0, 2) /* arguments inferred */;  /* 0x800a1c4 */
        gpio_init_pin(0x32, 1, 0, 2) /* arguments inferred */;  /* 0x800a1d0 */
        uint32_t v52 = g_800a5a4;  /* 0x800a1dc */
        uint32_t v53 = g_800a568;  /* 0x800a1e4 */
        uint32_t v54 = g_800a5a8;  /* 0x800a1e0 */
        gpio_init_pin(0x3a, 1, 0, 2) /* arguments inferred */;  /* 0x800a1e6 */
        *(uint32_t*)(v52 + 0x18) = 0x10000;  /* 0x800a1dc */
        uint32_t v55 = g_800a56c;  /* 0x800a202 */
        uint32_t v56 = v54 + 0x18;  /* 0x800a1e0 */
        *(uint32_t*)v56 = 0x200;  /* 0x800a208 */
        *(uint32_t*)(v55 + 0x18) = 0x400;  /* 0x800a202 */
        *(uint32_t*)(v53 + 0xb20) = v55 - 0x1d400;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0xb28) = 0x8000;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0xb24) = 0x104;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0xb38) = 0x200;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0xb4c) = 0xa;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0xb2c) = *(uint32_t*)(v53 + 0xb30) = *(uint32_t*)(v53 + 0xb34) = *(uint32_t*)(v53 + 0xb3c) = *(uint32_t*)(v53 + 0xb40) = *(uint32_t*)(v53 + 0xb44) = *(uint32_t*)(v53 + 0xb48) = 0;  /* 0x800a1e4 */
        spi_init_lcd_xflash(v53 + 0xb20, 0x104, 0xa, 4) /* arguments inferred */;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x560) = g_800a570;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x578) = 0x200;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x58c) = 0xa;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x564) = 0x104;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x568) = *(uint32_t*)(v53 + 0x56c) = *(uint32_t*)(v53 + 0x570) = *(uint32_t*)(v53 + 0x574) = *(uint32_t*)(v53 + 0x57c) = *(uint32_t*)(v53 + 0x580) = *(uint32_t*)(v53 + 0x584) = *(uint32_t*)(v53 + 0x588) = 0;  /* 0x800a1e4 */
        spi_init_lcd_xflash(v53 + 0x560, 0x104, 0xa) /* arguments inferred */;  /* 0x800a1e4 */
        uint32_t v57 = g_800a574;  /* 0x800a2b4 */
        *(uint32_t*)(v53 + 0x518) = 0x4000;  /* 0x800a1e4 */
        uint8_t v58 = *(uint8_t*)(v53 + 0x545);  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x508) = v57;  /* 0x800a1e4 */
        uint32_t v59 = g_800a578;  /* 0x800a2c2 */
        *(uint32_t*)(v53 + 0x50c) = v59;  /* 0x800a1e4 */
        *(uint32_t*)(v53 + 0x510) = *(uint32_t*)(v53 + 0x514) = *(uint32_t*)(v53 + 0x51c) = *(uint32_t*)(v53 + 0x520) = *(uint32_t*)(v53 + 0x524) = *(uint32_t*)(v53 + 0x528) = 0;  /* 0x800a1e4 */
        if (v58 == 0) {  /* 0x800a2ba */
            uint32_t v60 = g_800a57c;  /* 0x800a2e6 */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x68) = v58;  /* 0x8009f9e */
            *(uint8_t*)(v53 + 0x544) = v58;  /* 0x800a1e4 */
            *(uint32_t*)(v60 + 0x30) = *(uint32_t*)(v60 + 0x30) | 2;  /* 0x800a2e6 */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x68) = *(uint32_t*)(v60 + 0x30) & 2;  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x108) = 0x300;  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x10c) = 0x12;  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x110) = 1;  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x114) = 3;  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x118) = 4;  /* 0x8009f9e */
            HAL_GPIO_Init(v52, unknown_arm_r13_8009f9e + 0x108, v59, 4) /* arguments inferred */;  /* 0x8009f9e */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x64) = v58;  /* 0x8009f9e */
            *(uint32_t*)(v60 + 0x40) = *(uint32_t*)(v60 + 0x40) | 0x200000;  /* 0x800a2e6 */
            *(uint32_t*)(unknown_arm_r13_8009f9e + 0x64) = *(uint32_t*)(v60 + 0x40) & 0x200000;  /* 0x8009f9e */
        }
        uint32_t v61 = *(uint32_t*)(v53 + 0x508);  /* 0x800a1e4 */
        *(uint8_t*)(v53 + 0x545) = 0x24;  /* 0x800a1e4 */
        *(uint32_t*)v61 = *(uint32_t*)v61 & 0xfffffffe;  /* 0x800a336 */
        *(uint32_t*)v61 = *(uint32_t*)v61 | 0x8000;  /* 0x800a336 */
        *(uint32_t*)v61 = *(uint32_t*)v61 & 0xffff7fff;  /* 0x800a336 */
        __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a376 */
        __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a378 */
        uint32_t v62 = __shift_right32(unknown_arm_r3_800a378, unknown_arm_r12_800a378 & 0xff);  /* 0x800a378 */
        if ((v62 <= unknown_arm_r0_800a378 ? 1 : (v62 > unknown_arm_r0_800a378 ? 0 : unknown_arm_r0_800a378)) == 0) {  /* 0x800a378 */
            uint32_t v63 = zw_arm_udiv32(v62, g_800aba0);  /* 0x800a37a */
            *(uint32_t*)(unknown_arm_r2_800a378 + 4) = (*(uint32_t*)(unknown_arm_r2_800a378 + 4) & 0xffffffc0) | v63;  /* 0x800a378 */
            __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x800a924 */
            *(uint32_t*)(unknown_arm_r2_800a924 + 0x20) = unknown_arm_r12_800a924 | (unknown_arm_r0_800a924 + 1);  /* 0x800a924 */
            uint32_t v64 = *(uint32_t*)(unknown_arm_r2_800a924 + 0x1c) & 0xffff30ff & 0xffffff00;  /* 0x800a924 */
            if (unknown_arm_r9_800a924 > g_800aba4) {  /* 0x800a924 */
                bool v65 = *(uint32_t*)(unknown_arm_r4_800a924 + 0x510) != 0;  /* 0x800a924 */
                if (v65) {  /* 0x800a9c2 */
                    v66 = zw_arm_udiv32(unknown_arm_r3_800a924 - 1, unknown_arm_r9_800a924 * 0x19);  /* 0x800a924 */
                    v67 = __flags_arm32_add_add32(v66 << 0x14, 0x100000);  /* 0x800a9fe */
                } else {
                    uint32_t v68 = zw_arm_udiv32(unknown_arm_r3_800a924 - 1, unknown_arm_r9_800a924 + (unknown_arm_r9_800a924 << 1));  /* 0x800a924 */
                    v66 = v68 << 0x14;  /* 0x800a9cc */
                    v67 = __flags_arm32_add_add32(v66, 0x100000);  /* 0x800a9d0 */
                }
                if ((__arm_cond_eq(v67) ? 1 : (__arm_cond_ne(v67) ? 0 : v66)) != 0) {  /* 0x800a9d6 */
                    v69 = 1;  /* 0x800aa26 */
                } else if (v65) {  /* 0x800a9c2 */
                    v69 = ((zw_arm_udiv32(unknown_arm_r3_800a924 - 1, unknown_arm_r9_800a924 * 0x19) + 1) & 0xfff) | 0xc000;  /* 0x800a924 */
                } else {
                    v69 = ((zw_arm_udiv32(unknown_arm_r3_800a924 - 1, unknown_arm_r9_800a924 + (unknown_arm_r9_800a924 << 1)) + 1) & 0xfff) | 0x8000;  /* 0x800a924 */
                }
            } else {
                uint32_t v70 = zw_arm_udiv32(unknown_arm_r3_800a924 - 1, unknown_arm_r9_800a924 << 1);  /* 0x800a924 */
                v69 = (((v70 + 1) & 0xffc) == 0) ? 4 : (v70 + 1) & 0xfff;  /* 0x800a948 */
            }
            *(uint32_t*)(unknown_arm_r2_800a924 + 0x1c) = v69 | v64;  /* 0x800a924 */
            *(uint32_t*)unknown_arm_r2_800a924 = *(uint32_t*)(unknown_arm_r4_800a924 + 0x524) | *(uint32_t*)(unknown_arm_r4_800a924 + 0x528) | (*(uint32_t*)unknown_arm_r2_800a924 & 0xffffff3f);  /* 0x800a924 */
            *(uint32_t*)(unknown_arm_r2_800a924 + 8) = *(uint32_t*)(unknown_arm_r4_800a924 + 0x518) | *(uint32_t*)(unknown_arm_r4_800a924 + 0x514) | (*(uint32_t*)(unknown_arm_r2_800a924 + 8) & 0xffff7cff & 0xffffff00);  /* 0x800a924 */
            *(uint32_t*)(unknown_arm_r2_800a924 + 0xc) = *(uint32_t*)(unknown_arm_r4_800a924 + 0x51c) | *(uint32_t*)(unknown_arm_r4_800a924 + 0x520) | (*(uint32_t*)(unknown_arm_r2_800a924 + 0xc) & 0xffffff00);  /* 0x800a924 */
            *(uint32_t*)unknown_arm_r2_800a924 = *(uint32_t*)unknown_arm_r2_800a924 | 1;  /* 0x800a924 */
            *(uint32_t*)(unknown_arm_r4_800a924 + 0x548) = 0;  /* 0x800a924 */
            *(uint8_t*)(unknown_arm_r4_800a924 + 0x545) = 0x20;  /* 0x800a924 */
            *(uint32_t*)(unknown_arm_r4_800a924 + 0x538) = 0;  /* 0x800a924 */
            *(uint8_t*)(unknown_arm_r4_800a924 + 0x546) = 0;  /* 0x800a924 */
        }
        *(uint32_t*)(unknown_arm_r4_800a378 + 0x830) = *(uint32_t*)(g_800a580 + 0xbda);  /* 0x800a378 */
        gpio_init_pin(0x4f, 0, 1, 0) /* arguments inferred */;  /* 0x800a396 */
        gpio_init_pin(0x4d, 0, 1, 0) /* arguments inferred */;  /* 0x800a3a2 */
        gpio_init_pin(0x4c, 0, 1, 0) /* arguments inferred */;  /* 0x800a3ae */
        uint32_t v71 = g_800a590;  /* 0x800a3ca */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x114) = 2;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x108) = 0x200;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x10c) = 1;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x118) = *(uint32_t*)(unknown_arm_r13_800a378 + 0x110) = 0;  /* 0x800a378 */
        uint32_t v72 = HAL_GPIO_Init(v71, unknown_arm_r13_800a378 + 0x108, 2, 0x200) /* arguments inferred */;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x114) = 2;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x108) = 0x800;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x10c) = 1;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x118) = *(uint32_t*)(unknown_arm_r13_800a378 + 0x110) = 0;  /* 0x800a378 */
        uint32_t v73 = HAL_GPIO_Init(v72 + 0x400) /* arguments inferred */;  /* 0x800a3da */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x108) = 0x100;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x10c) = 1;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0x110) = *(uint32_t*)(unknown_arm_r13_800a378 + 0x114) = *(uint32_t*)(unknown_arm_r13_800a378 + 0x118) = 0;  /* 0x800a378 */
        HAL_GPIO_Init(v73 - 0x400) /* arguments inferred */;  /* 0x800a3f6 */
        *(uint8_t*)(unknown_arm_r4_800a378 + 0x504) = *(uint8_t*)(unknown_arm_r4_800a378 + 0x504) & 0xf8;  /* 0x800a378 */
        lcd_rst_high();  /* 0x800a41e */
        lcd_cs_high();  /* 0x800a422 */
        lcd_rs_data();  /* 0x800a426 */
        *(uint32_t*)(unknown_arm_r6_800a378 + 0x18) = 0x1000000;  /* 0x800a378 */
        *(uint8_t*)(unknown_arm_r4_800a378 + 0x504) = *(uint8_t*)(unknown_arm_r4_800a378 + 0x504) & 0xfb;  /* 0x800a378 */
        delay_ms_systick(0xf) /* arguments inferred */;  /* 0x800a434 */
        lcd_rst_high();  /* 0x800a442 */
        delay_ms_systick(0x78) /* arguments inferred */;  /* 0x800a446 */
        lcd_cmd(0x11, 0, 0) /* arguments inferred */;  /* 0x800a3ba */
        delay_ms_systick(0x78) /* arguments inferred */;  /* 0x800a456 */
        *(uint8_t*)(unknown_arm_r13_800a378 + 0x1f) = 0xc0;  /* 0x800a378 */
        lcd_cmd(0x36, unknown_arm_r13_800a378 + 0x1f, 1, 0xc0) /* arguments inferred */;  /* 0x800a378 */
        *(uint8_t*)(unknown_arm_r13_800a378 + 0x1e) = 5;  /* 0x800a378 */
        lcd_cmd(0x3a, unknown_arm_r13_800a378 + 0x1e, 1, 5) /* arguments inferred */;  /* 0x800a378 */
        lcd_cmd(0x29, 0, 0) /* arguments inferred */;  /* 0x800a3ba */
        delay_ms_systick(0xa) /* arguments inferred */;  /* 0x800a48a */
        lcd_clear(0) /* arguments inferred */;  /* 0x800a3ba */
        *(uint32_t*)(unknown_arm_r5_800a378 + 0x10) = 0;  /* 0x800a378 */
        draw_splash(1) /* arguments inferred */;  /* 0x800a3be */
        uint8_t v74 = *(uint8_t*)(unknown_arm_r4_800a378 + 0x4e1);  /* 0x800a378 */
        if (v74 == 0) {  /* 0x800a4a0 */
            uint32_t v75 = g_800a594;  /* 0x800a4ae */
            *(uint8_t*)(unknown_arm_r4_800a378 + 0xb7f) = v74;  /* 0x800a378 */
            *(uint8_t*)((uint32_t)*(uint8_t*)(unknown_arm_r4_800a378 + 0x4e1) + unknown_arm_r4_800a378 + 0x4d8) = v74;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + ((uint32_t)*(uint8_t*)(unknown_arm_r4_800a378 + 0x4e1) << 2) + 0x4dc) = v75;  /* 0x800a378 */
            *(uint8_t*)((uint32_t)*(uint8_t*)(unknown_arm_r4_800a378 + 0x4e1) + unknown_arm_r4_800a378 + 0x4e0) = v74;  /* 0x800a378 */
            uint32_t v76 = *(uint8_t*)(unknown_arm_r4_800a378 + 0x4e1);  /* 0x800a378 */
            *(uint8_t*)(unknown_arm_r4_800a378 + 0xb7c) = v76 + 0x30;  /* 0x800a378 */
            *(uint8_t*)(unknown_arm_r4_800a378 + 0xb7d) = 0x3a;  /* 0x800a378 */
            *(uint8_t*)(unknown_arm_r4_800a378 + 0x4e1) = (v76 + 1) & 0xff;  /* 0x800a378 */
            *(uint8_t*)(unknown_arm_r4_800a378 + 0xb7e) = 0x2f;  /* 0x800a378 */
        }
        *(uint32_t*)(unknown_arm_r8_800a378 + 0x18) = 0x20;  /* 0x800a378 */
        HAL_Delay(0x12c) /* arguments inferred */;  /* 0x800a4f6 */
        *(uint32_t*)(unknown_arm_r8_800a378 + 0x18) = 0x200000;  /* 0x800a378 */
        uint32_t v77 = HAL_Delay(0x32) /* arguments inferred */;  /* 0x800a506 */
        *(uint8_t*)(unknown_arm_r4_800a378 + 0x4cc) = 0;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r4_800a378 + 0x47c) = *(uint32_t*)(unknown_arm_r4_800a378 + 0x480) = 0;  /* 0x800a378 */
        v78 = usb_fatfs_state_reset(v77) /* arguments inferred */;  /* 0x800a50a */
        *(uint32_t*)(unknown_arm_r4_800a378 + 0x4d4) = g_800a598;  /* 0x800a378 */
        uint8_t v79 = *(uint8_t*)(unknown_arm_r4_800a378 + 0x4cc);  /* 0x800a378 */
        *(uint8_t*)(unknown_arm_r4_800a378 + 0x420) = *(uint8_t*)(unknown_arm_r4_800a378 + 0x423) = *(uint8_t*)(unknown_arm_r4_800a378 + 0x421) = *(uint8_t*)(unknown_arm_r4_800a378 + 0x422) = 0;  /* 0x800a378 */
        if (v79 == 0) {  /* 0x800a524 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x4d0) = g_800a59c;  /* 0x800a378 */
            uint32_t v80 = g_800a5a0;  /* 0x800a546 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x850) = v79;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x85c) = v79;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x860) = v79;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x86c) = v79;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x874) = v79;  /* 0x800a378 */
            uint8_t v81 = *(uint8_t*)(unknown_arm_r4_800a378 + 0xaf9);  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x840) = v80;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x84c) = 1;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0xb00) = unknown_arm_r4_800a378;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x848) = 0xc;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x858) = 2;  /* 0x800a378 */
            if (v81 == 0) {  /* 0x800a55c */
                uint32_t v82 = g_800a8b0;  /* 0x800a5c6 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x70) = v81;  /* 0x800a378 */
                *(uint8_t*)(unknown_arm_r4_800a378 + 0xaf8) = v81;  /* 0x800a378 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x110) = v81;  /* 0x800a378 */
                uint32_t v83 = v82 + 0x30;  /* 0x800a5c6 */
                uint32_t v84 = g_800a8b4;  /* 0x800a5d2 */
                *(uint32_t*)v83 = *(uint32_t*)v83 | 2;  /* 0x800a5b2 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x70) = *(uint32_t*)v83 & 2;  /* 0x800a378 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x108) = 0xc000;  /* 0x800a378 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x10c) = 2;  /* 0x800a378 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x114) = 3;  /* 0x800a378 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x118) = 0xc;  /* 0x800a378 */
                HAL_GPIO_Init(v84, unknown_arm_r13_800a378 + 0x108, 0xc, 3) /* arguments inferred */;  /* 0x800a378 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x6c) = v81;  /* 0x800a378 */
                *(uint32_t*)v83 = *(uint32_t*)v83 | 0x20000000;  /* 0x800a5d0 */
                *(uint32_t*)(unknown_arm_r13_800a378 + 0x6c) = *(uint32_t*)v83 & 0x20000000;  /* 0x800a378 */
                HAL_NVIC_SetPriority(0x4d, (uint32_t)v81) /* arguments inferred */;  /* 0x800a55c */
                *(uint32_t*)(g_800a8b8 + 8) = 0x2000;  /* 0x800a610 */
            }
            *(uint8_t*)(unknown_arm_r4_800a378 + 0xaf9) = 3;  /* 0x800a378 */
            __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a62c */
            *(uint32_t*)(unknown_arm_r5_800a62c + 8) = *(uint32_t*)(unknown_arm_r5_800a62c + 8) & 0xfffffffe;  /* 0x800a62c */
            v85 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x850);  /* 0x800a62c */
            if (*(uint32_t*)(unknown_arm_r4_800a62c + 0x858) != 1) {  /* 0x800a62c */
                uint32_t v86 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x868);  /* 0x800a62c */
                *(uint32_t*)(unknown_arm_r5_800a62c + 0xc) = *(uint32_t*)(unknown_arm_r5_800a62c + 0xc) | 0x40;  /* 0x800a62c */
                USB_CoreReset_or_FlushRx(/* unknown arguments */);  /* 0x800aa38 */
                v87 = (v86 != 0) ? *(uint32_t*)(unknown_arm_r5_800a62c + 0x38) & 0xfffeffff : *(uint32_t*)(unknown_arm_r5_800a62c + 0x38) | 0x10000;  /* 0x800a62c */
                *(uint32_t*)(unknown_arm_r5_800a62c + 0x38) = v87;  /* 0x800a62c */
            } else {
                *(uint32_t*)(unknown_arm_r5_800a62c + 0x38) = *(uint32_t*)(unknown_arm_r5_800a62c + 0x38) & 0xfffeffff;  /* 0x800a62c */
                *(uint32_t*)(unknown_arm_r5_800a62c + 0xc) = *(uint32_t*)(unknown_arm_r5_800a62c + 0xc) & 0xffbdffff & 0xffffffbf;  /* 0x800a62c */
                *(uint32_t*)(unknown_arm_r5_800a62c + 0xc) = *(uint32_t*)(unknown_arm_r5_800a62c + 0xc) & 0xffcfffff;  /* 0x800a62c */
                __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x800a66a */
                __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x800a670 */
                USB_CoreReset_or_FlushRx(/* unknown arguments */);  /* 0x800a674 */
                v85 = unknown_arm_r6_800a670;  /* 0x800a670 */
            }
            if (v85 == 1) {  /* 0x800a678 */
                *(uint32_t*)(unknown_arm_r5_800a62c + 8) = *(uint32_t*)(unknown_arm_r5_800a62c + 8) | 6;  /* 0x800a62c */
                *(uint32_t*)(unknown_arm_r5_800a62c + 8) = *(uint32_t*)(unknown_arm_r5_800a62c + 8) | 0x20;  /* 0x800a62c */
            }
            uint32_t v88 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x840) + 0xc;  /* 0x800a62c */
            *(uint32_t*)v88 = *(uint32_t*)v88 & 0x9fffffff;  /* 0x800a690 */
            *(uint32_t*)v88 = *(uint32_t*)v88 | 0x20000000;  /* 0x800a690 */
            HAL_Delay(0x32) /* arguments inferred */;  /* 0x800a6a0 */
            uint32_t v89 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x840);  /* 0x800a62c */
            uint32_t v90 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x848);  /* 0x800a62c */
            uint32_t v91 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x84c);  /* 0x800a62c */
            uint32_t v92 = *(uint32_t*)(unknown_arm_r4_800a62c + 0x850);  /* 0x800a62c */
            *(uint32_t*)(v89 + 0xe00) = 0;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x38) = *(uint32_t*)(v89 + 0x38) | 0x200000;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x38) = *(uint32_t*)(v89 + 0x38) & 0xfff7ffff;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x38) = *(uint32_t*)(v89 + 0x38) & 0xfffbffff;  /* 0x800a6a6 */
            uint32_t v93 = *(uint32_t*)(v89 + 0x400);  /* 0x800a6a6 */
            v94 = ((*(uint32_t*)(v89 + 0x3c) & 0x100) == 0 || v91 != 1) ? v93 & 0xfffffffb : v93 | 4;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x400) = v94;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x10) = 0x420;  /* 0x800a6a6 */
            v95 = g_800a8c0;  /* 0x800a6f6 */
            while (true) {
                uint32_t v96 = v95 - 1;  /* 0x800a6f8 */
                if (v95 == 1 || (int32_t)(*(uint32_t*)(v89 + 0x10) << 0x1a) >= 0) break;  /* 0x800a6a6 */
                v95 = v96;  /* 0x800a6f8 */
            }
            *(uint32_t*)(v89 + 0x10) = 0x10;  /* 0x800a6a6 */
            v97 = g_800a8c0;  /* 0x800a706 */
            while (true) {
                uint32_t v98 = v97 - 1;  /* 0x800a708 */
                if (v97 == 1 || (int32_t)(*(uint32_t*)(v89 + 0x10) << 0x1b) >= 0) break;  /* 0x800a6a6 */
                v97 = v98;  /* 0x800a708 */
            }
            v99 = v89 + 0x500;  /* 0x800a6a6 */
            v100 = 0;  /* 0x800a712 */
            while (v90 != v100) {  /* 0x800a6aa */
                *(uint32_t*)(v99 + 8) = 0xffffffff;  /* 0x800a718 */
                v100 = v100 + 1;  /* 0x800a71e */
                *(uint32_t*)(v99 + 0xc) = 0;  /* 0x800a712 */
                v99 = v99 + 0x20;  /* 0x800a71e */
            }
            USB_DriveVbus_on(v89, v90, v99, v100) /* arguments inferred */;  /* 0x800a6a6 */
            v78 = HAL_Delay(0xc8) /* arguments inferred */;  /* 0x800a72a */
            *(uint32_t*)(v89 + 0x18) = 0;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x14) = 0xffffffff;  /* 0x800a6a6 */
            if ((int32_t)(*(uint32_t*)(v89 + 0x3c) << 0x17) >= 0) {  /* 0x800a6a6 */
                *(uint32_t*)(v89 + 0x24) = 0x80;  /* 0x800a6a6 */
                *(uint32_t*)(v89 + 0x28) = 0x600080;  /* 0x800a6a6 */
                v101 = g_800aba8;  /* 0x800aa6e */
            } else {
                *(uint32_t*)(v89 + 0x24) = 0x200;  /* 0x800a6a6 */
                *(uint32_t*)(v89 + 0x28) = 0x1000200;  /* 0x800a6a6 */
                v101 = g_800a8c4;  /* 0x800a74e */
            }
            *(uint32_t*)(v89 + 0x100) = v101;  /* 0x800a6a6 */
            if (v92 == 0) *(uint32_t*)(v89 + 0x18) = *(uint32_t*)(v89 + 0x18) | 0x10;  /* 0x800a6a6 */
            *(uint32_t*)(v89 + 0x18) = g_800a8c8 | *(uint32_t*)(v89 + 0x18);  /* 0x800a6a6 */
            *(uint8_t*)(unknown_arm_r4_800a62c + 0xaf9) = 1;  /* 0x800a62c */
            *(uint32_t*)(unknown_arm_r4_800a62c + 0x4c4) = *(uint32_t*)(*(uint32_t*)(unknown_arm_r4_800a62c + 0x840) + 0x408) & 0xffff;  /* 0x800a62c */
        }
        if (*(uint32_t*)(unknown_arm_r4_800a378 + 0x480) == 0) {  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x480) = 1;  /* 0x800a378 */
            *(uint32_t*)(unknown_arm_r4_800a378 + 0x478) = g_800a8cc;  /* 0x800a378 */
        }
        HAL_HCD_Start(v78) /* arguments inferred */;  /* 0x800a77c */
        HAL_Delay(0xc8) /* arguments inferred */;  /* 0x800a792 */
        uint8_t v102 = *(uint8_t*)(unknown_arm_r4_800a378 + 0xb0d);  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r4_800a378 + 0xb08) = g_800a8d0;  /* 0x800a378 */
        if (v102 == 0) {  /* 0x800a798 */
            *(uint32_t*)(unknown_arm_r13_800a378 + 0x74) = v102;  /* 0x800a378 */
            *(uint8_t*)(unknown_arm_r4_800a378 + 0xb0c) = v102;  /* 0x800a378 */
            uint32_t v103 = g_800a8b0 + 0x34;  /* 0x800a7ae */
            *(uint32_t*)v103 = *(uint32_t*)v103 | 0x40;  /* 0x800a7b0 */
            *(uint32_t*)(unknown_arm_r13_800a378 + 0x74) = *(uint32_t*)v103 & 0x40;  /* 0x800a378 */
        }
        uint32_t v104 = g_800a8d0;  /* 0x800a7c2 */
        uint32_t v105 = g_800a8d4;  /* 0x800a7c4 */
        *(uint8_t*)(unknown_arm_r4_800a378 + 0xb0d) = 2;  /* 0x800a378 */
        *(uint32_t*)v104 = *(uint32_t*)v104 | 4;  /* 0x800a7c2 */
        *(uint8_t*)(unknown_arm_r4_800a378 + 0xb0d) = 1;  /* 0x800a378 */
        uint32_t v106 = *(uint32_t*)(v105 + 4);  /* 0x800a7c4 */
        uint32_t v107 = *(uint32_t*)(v105 + 8);  /* 0x800a7c4 */
        uint32_t v108 = *(uint32_t*)(v105 + 0xc);  /* 0x800a7c4 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0xb0) = *(uint32_t*)v105;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0xb4) = v106;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0xb8) = v107;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0xbc) = v108;  /* 0x800a378 */
        uint32_t v109 = *(uint32_t*)(v105 + 0x14);  /* 0x800a7c4 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0xc0) = *(uint32_t*)(v105 + 0x10);  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r13_800a378 + 0xc4) = v109;  /* 0x800a378 */
        *(uint32_t*)(unknown_arm_r4_800a378 + 0xb10) = 0;  /* 0x800a378 */
        *(uint8_t*)(unknown_arm_r13_800a378 + 0x1b) = *(uint8_t*)(unknown_arm_r13_800a378 + 0x1d) = *(uint8_t*)(unknown_arm_r13_800a378 + 0x1c) = *(uint8_t*)(unknown_arm_r13_800a378 + 0x10a) = 0;  /* 0x800a378 */
        __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a808 */
        __opaque("Thumb IT predicated memory effects are unsupported", memory);  /* 0x800a80a */
        *(uint8_t*)(unknown_arm_r13_800a80a + 0x108) = 4;  /* 0x800a80a */
        *(uint8_t*)(unknown_arm_r13_800a80a + 0x109) = 0xb;  /* 0x800a80a */
        HAL_I2C_Master_Transmit(unknown_arm_r13_800a80a + 0x108, 2) /* arguments inferred */;  /* 0x800a80a */
        if (*(uint8_t*)(unknown_arm_r4_800a80a + 0x545) == 0x20) {  /* 0x800a80a */
            uint32_t v110 = i2c_wait_flag(g_800a8dc, 1, 0x19, *(uint32_t*)(unknown_arm_r4_800a80a + 0x55c)) /* arguments inferred */;  /* 0x800a80a */
            uint32_t v111 = __result_arm_r1();  /* 0x800a838 */
            if (v110 == 0 && *(uint8_t*)(unknown_arm_r4_800a80a + 0x544) != v111) {  /* 0x800a80a */
                *(uint8_t*)(unknown_arm_r4_800a80a + 0x544) = v111;  /* 0x800a80a */
                __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x800a85a */
                __opaque("Thumb IT predicated instruction effects are unsupported", memory);  /* 0x800a85e */
                *(uint32_t*)unknown_arm_r3_800a85e = *(uint32_t*)unknown_arm_r3_800a85e & 0xfffff7ff;  /* 0x800a85e */
                *(uint8_t*)(unknown_arm_r4_800a85e + 0x545) = 0x22;  /* 0x800a85e */
                *(uint8_t*)(unknown_arm_r4_800a85e + 0x546) = 0x10;  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r4_800a85e + 0x548) = 0;  /* 0x800a85e */
                *(uint16_t*)(unknown_arm_r4_800a85e + 0x532) = 1;  /* 0x800a85e */
                *(uint16_t*)(unknown_arm_r4_800a85e + 0x530) = *(uint16_t*)(unknown_arm_r4_800a85e + 0x532);  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r4_800a85e + 0x534) = g_800a8e0;  /* 0x800a85e */
                uint32_t v112 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x534);  /* 0x800a85e */
                uint32_t v113 = *(uint32_t*)unknown_arm_r3_800a85e;  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) = unknown_arm_r11_800a85e;  /* 0x800a85e */
                *(uint32_t*)unknown_arm_r3_800a85e = v113 | 0x400;  /* 0x800a85e */
                if (v112 == 8 || v112 == 1 || v112 == 0xffff0000 || *(uint32_t*)(unknown_arm_r4_800a85e + 0x538) == 0x11) *(uint32_t*)unknown_arm_r3_800a85e = *(uint32_t*)unknown_arm_r3_800a85e | 0x100;  /* 0x800a85e */
                uint32_t v114 = i2c_wait_flag(0x10001, 0, 0xffffffff) /* arguments inferred */;  /* 0x800aa7e */
                v115 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                if (v114 == 0) {  /* 0x800aa88 */
                    if (*(uint32_t*)(unknown_arm_r4_800a85e + 0x518) == 0x4000) {  /* 0x800a85e */
                        v121 = 0xa7;  /* 0x800ab6c */
                        goto L_800ab6e;  /* 0x800ab6c */
                    }
                    uint32_t v116 = g_800aea8;  /* 0x800abca */
                    *(uint32_t*)(v115 + 0x10) = 0xf0;  /* 0x800aa8c */
                    if (i2c_wait_busy(v116) /* arguments inferred */ == 0) {  /* 0x800abca */
                        uint32_t v117 = g_800aeac;  /* 0x800abde */
                        *(uint32_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x508) + 0x10) = 0xa7;  /* 0x800a85e */
                        uint32_t v118 = i2c_wait_busy(v117) /* arguments inferred */;  /* 0x800abde */
                        if (v118 == 0) {  /* 0x800abe6 */
                            uint32_t v119 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                            *(uint32_t*)(unknown_arm_r13_800a85e + 0x88) = v118;  /* 0x800a85e */
                            *(uint32_t*)(unknown_arm_r13_800a85e + 0x88) = *(uint32_t*)(v119 + 0x14);  /* 0x800a85e */
                            *(uint32_t*)(unknown_arm_r13_800a85e + 0x88) = *(uint32_t*)(v119 + 0x18);  /* 0x800a85e */
                            *(uint32_t*)v119 = *(uint32_t*)v119 | 0x100;  /* 0x800abf2 */
                            uint32_t v120 = i2c_wait_flag(0x10001, v118, 0xffffffff) /* arguments inferred */;  /* 0x800abe6 */
                            v115 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                            if (v120 == 0) {  /* 0x800ac14 */
                                v121 = 0xf1;  /* 0x800ac22 */
                                goto L_800ab6e;  /* 0x800ac24 */
                            }
                            if ((int32_t)(*(uint32_t*)v115 << 0x17) < 0) *(uint32_t*)(unknown_arm_r4_800a85e + 0x548) = 0x200;  /* 0x800a85e */
                        }
                    }
                } else if ((int32_t)(*(uint32_t*)v115 << 0x17) < 0) {  /* 0x800aa94 */
                    *(uint32_t*)(unknown_arm_r4_800a85e + 0x548) = 0x200;  /* 0x800a85e */
                }
            }
        }
    L_800aaa2:
        v122 = data_exchange_get_fw_update_flag();  /* 0x800aaa6 */
        if (v122 == 0) v122 = unknown_arm_r2_800aaa6 == 0xaa ? 0xaa : v122;  /* 0x800aaa6 */
        *(uint8_t*)(unknown_arm_r13_800a80a + 0x1c) = v122;  /* 0x800a80a */
        uint32_t v123 = *(uint8_t*)(unknown_arm_r13_800a80a + 0x1c);  /* 0x800a80a */
        if (v123 == 0xbb) v122 = strncpy(unknown_arm_r13_800a80a + 0xb9, g_800abac, 0xd, v123) /* arguments inferred */;  /* 0x800a80a */
        *(uint32_t*)(unknown_arm_r13_800a80a + 0x9c) = g_800abb0;  /* 0x800a80a */
        *(uint16_t*)(unknown_arm_r13_800a80a + 0xa0) = 0x102;  /* 0x800a80a */
        *(uint8_t*)(unknown_arm_r13_800a80a + 0xa2) = 0;  /* 0x800a80a */
        *(uint8_t*)(unknown_arm_r4_800a80a + 0x83c) = 0;  /* 0x800a80a */
        *(uint32_t*)(unknown_arm_r13_800a80a + 0x30) = *(uint32_t*)(unknown_arm_r4_800a80a + 0x55c);  /* 0x800a80a */
        do {
            v122 = USBH_Process(v122) /* arguments inferred */;  /* 0x800aaee */
            *(uint32_t*)(unknown_arm_r13_800a80a + 0x2c) = *(uint32_t*)(unknown_arm_r4_800a80a + 0x55c);  /* 0x800a80a */
            if (*(uint32_t*)(unknown_arm_r13_800a80a + 0x2c) - *(uint32_t*)(unknown_arm_r13_800a80a + 0x30) > 0x1388) break;  /* 0x800a80a */
        } while (*(uint8_t*)(unknown_arm_r4_800a80a + 0x5b8) != 2);  /* 0x800a80a */
        if (*(uint32_t*)(g_800abb4 + 4) == 0) v122 = probe_pa13_swdio(v122) /* arguments inferred */;  /* 0x800aaee */
        *(uint32_t*)(unknown_arm_r13_800a80a + 0x28) = *(uint32_t*)(unknown_arm_r4_800a80a + 0x55c);  /* 0x800a80a */
        USBH_Process(v122) /* arguments inferred */;  /* 0x800ab1a */
        *(uint32_t*)(unknown_arm_r13_800a80a + 8) = *(uint8_t*)(g_800abc4 + 0x83c);  /* 0x800a80a */
        *(uint16_t*)(unknown_arm_r13_800a80a + 0x20) = 0;  /* 0x800a80a */
        __jump_indirect(((uint32_t)g_800ab4a << 1) + 0x800ab4a);  /* 0x800ab22 */
    }
L_8009da2:
    uint32_t v124 = g_8009df4;  /* 0x8009da2 */
    if ((*(uint32_t*)(v124 + 8) & 0xc) != 8) {  /* 0x8009da2 */
        *(uint32_t*)(g_8009dfc + 0x60) = 0;  /* 0x8009db0 */
        uint32_t v125 = g_8009e00 + 0x55c;  /* 0x8009db6 */
        uint32_t v126 = *(uint32_t*)v125;  /* 0x8009db8 */
        while (true) {
            if ((int32_t)(*(uint32_t*)v124 << 6) >= 0) {  /* 0x8009da2 */
                *(uint32_t*)(v124 + 4) = g_8009e04;  /* 0x8009da2 */
                *(uint32_t*)(g_8009dfc + 0x60) = 1;  /* 0x8009dc8 */
                uint32_t v127 = *(uint32_t*)v125;  /* 0x8009db8 */
                uint32_t v128 = g_8009df4;  /* 0x8009dd2 */
                while ((int32_t)(*(uint32_t*)v128 << 6) >= 0) {  /* 0x8009dd2 */
                    if (*(uint32_t*)v125 - v127 > 2) break;  /* 0x8009db8 */
                }
                break;  /* 0x8009dd8 */
            }
            if (*(uint32_t*)v125 - v126 > 2) break;  /* 0x8009db8 */
        }
    }
    goto L_8009e28;  /* 0x8009dac */
L_800ab6e:
    uint32_t v129 = g_800abbc;  /* 0x800ab6e */
    *(uint32_t*)(v115 + 0x10) = v121;  /* 0x800ab6e */
    uint32_t v130 = i2c_wait_busy(v129) /* arguments inferred */;  /* 0x800ab6e */
    if (v130 == 0) {  /* 0x800ab74 */
        uint16_t v131 = *(uint16_t*)(unknown_arm_r4_800a85e + 0x530);  /* 0x800a85e */
        uint32_t v132 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
        if (v131 != 0) {  /* 0x800ab7c */
            if (v131 != 1) {  /* 0x800ab7c */
                if (v131 != 2) {  /* 0x800ab7c */
                    *(uint32_t*)v132 = *(uint32_t*)v132 | 0x400;  /* 0x800ab80 */
                    *(uint32_t*)(unknown_arm_r13_800a85e + 0x78) = v130;  /* 0x800a85e */
                    *(uint32_t*)(unknown_arm_r13_800a85e + 0x78) = *(uint32_t*)(v132 + 0x14);  /* 0x800a85e */
                    *(uint32_t*)(unknown_arm_r13_800a85e + 0x78) = *(uint32_t*)(v132 + 0x18);  /* 0x800a85e */
                } else {
                    *(uint32_t*)v132 = *(uint32_t*)v132 & 0xfffffbff;  /* 0x800ab80 */
                    *(uint32_t*)v132 = *(uint32_t*)v132 | 0x800;  /* 0x800ab80 */
                    *(uint32_t*)(unknown_arm_r13_800a85e + 0x7c) = v130;  /* 0x800a85e */
                    *(uint32_t*)(unknown_arm_r13_800a85e + 0x7c) = *(uint32_t*)(v132 + 0x14);  /* 0x800a85e */
                    *(uint32_t*)(unknown_arm_r13_800a85e + 0x7c) = *(uint32_t*)(v132 + 0x18);  /* 0x800a85e */
                }
            } else {
                *(uint32_t*)v132 = *(uint32_t*)v132 & 0xfffffbff;  /* 0x800ab80 */
                *(uint32_t*)(unknown_arm_r13_800a85e + 0x80) = v130;  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r13_800a85e + 0x80) = *(uint32_t*)(v132 + 0x14);  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r13_800a85e + 0x80) = *(uint32_t*)(v132 + 0x18);  /* 0x800a85e */
                *(uint32_t*)v132 = *(uint32_t*)v132 | 0x200;  /* 0x800ab80 */
            }
        } else {
            *(uint32_t*)(unknown_arm_r13_800a85e + 0x84) = v131;  /* 0x800a85e */
            *(uint32_t*)(unknown_arm_r13_800a85e + 0x84) = *(uint32_t*)(v132 + 0x14);  /* 0x800a85e */
            *(uint32_t*)(unknown_arm_r13_800a85e + 0x84) = *(uint32_t*)(v132 + 0x18);  /* 0x800a85e */
            *(uint32_t*)v132 = *(uint32_t*)v132 | 0x200;  /* 0x800ab80 */
        }
        uint32_t v133 = g_800abc0;  /* 0x800ab9c */
        while (true) {
            uint16_t v134 = *(uint16_t*)(unknown_arm_r4_800a85e + 0x530);  /* 0x800a85e */
            if (v134 == 0) {  /* 0x800ad9a */
                *(uint8_t*)(unknown_arm_r4_800a85e + 0x545) = 0x20;  /* 0x800a85e */
                *(uint8_t*)(unknown_arm_r4_800a85e + 0x544) = v134;  /* 0x800a85e */
                *(uint8_t*)(unknown_arm_r4_800a85e + 0x546) = v134;  /* 0x800a85e */
                break;  /* 0x800adb2 */
            }
            if (v134 > 3) {  /* 0x800ac76 */
                if (i2c_wait_rxne(/* unknown arguments */) != 0) break;  /* 0x800ad5a */
                *(uint8_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x52c)) = *(uint32_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x508) + 0x10);  /* 0x800a85e */
                v135 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c);  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) = v135 + 1;  /* 0x800a85e */
                *(uint16_t*)(unknown_arm_r4_800a85e + 0x530) = (uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x530) - 1;  /* 0x800a85e */
                *(uint16_t*)(unknown_arm_r4_800a85e + 0x532) = ((uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x532) - 1) & 0xffff;  /* 0x800a85e */
                v136 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                if ((int32_t)(*(uint32_t*)(v136 + 0x14) << 0x1d) >= 0) continue;  /* 0x800ad90 */
                *(uint8_t*)(v135 + 1) = *(uint32_t*)(v136 + 0x10);  /* 0x800ad0a */
            } else if (v134 != 1) {  /* 0x800ac7a */
                if (v134 != 2) {  /* 0x800acb8 */
                    if (i2c_wait_flag(v133, 0, 0xffffffff) /* arguments inferred */ != 0) break;  /* 0x800ab9c */
                    uint32_t v137 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                    *(uint32_t*)v137 = *(uint32_t*)v137 & 0xfffffbff;  /* 0x800ad1a */
                    *(uint8_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x52c)) = *(uint32_t*)(v137 + 0x10);  /* 0x800a85e */
                    *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) = *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) + 1;  /* 0x800a85e */
                    *(uint16_t*)(unknown_arm_r4_800a85e + 0x530) = (uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x530) - 1;  /* 0x800a85e */
                    *(uint16_t*)(unknown_arm_r4_800a85e + 0x532) = ((uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x532) - 1) & 0xffff;  /* 0x800a85e */
                }
                if (i2c_wait_flag(v133) /* arguments inferred */ != 0) break;  /* 0x800ab9c */
                uint32_t v138 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                *(uint32_t*)v138 = *(uint32_t*)v138 | 0x200;  /* 0x800acd2 */
                *(uint8_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x52c)) = *(uint32_t*)(v138 + 0x10);  /* 0x800a85e */
                v135 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c);  /* 0x800a85e */
                *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) = v135 + 1;  /* 0x800a85e */
                *(uint16_t*)(unknown_arm_r4_800a85e + 0x530) = (uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x530) - 1;  /* 0x800a85e */
                *(uint16_t*)(unknown_arm_r4_800a85e + 0x532) = ((uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x532) - 1) & 0xffff;  /* 0x800a85e */
                v136 = *(uint32_t*)(unknown_arm_r4_800a85e + 0x508);  /* 0x800a85e */
                *(uint8_t*)(v135 + 1) = *(uint32_t*)(v136 + 0x10);  /* 0x800ad0a */
            } else {
                if (i2c_wait_rxne(/* unknown arguments */) != 0) break;  /* 0x800ac80 */
                *(uint8_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x52c)) = *(uint32_t*)(*(uint32_t*)(unknown_arm_r4_800a85e + 0x508) + 0x10);  /* 0x800a85e */
            }
            *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) = *(uint32_t*)(unknown_arm_r4_800a85e + 0x52c) + 1;  /* 0x800a85e */
            *(uint16_t*)(unknown_arm_r4_800a85e + 0x530) = (uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x530) - 1;  /* 0x800a85e */
            *(uint16_t*)(unknown_arm_r4_800a85e + 0x532) = ((uint32_t)*(uint16_t*)(unknown_arm_r4_800a85e + 0x532) - 1) & 0xffff;  /* 0x800a85e */
        }
    }
    goto L_800aaa2;  /* 0x800ab7a */
}

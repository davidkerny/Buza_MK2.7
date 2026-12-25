// verify_app_in_flash @ 0x08008c80 — zword 0.2.4 decompile-id, status partial, coverage {"blocks": 24, "recorded_instructions": 155, "rendered_instructions": 155, "rendered_exact": 141, "rendered_partial": 13, "rendered_opaque": 1, "structured_diamonds": 11, "structured_loops": 5, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 13 calls with inferred arguments; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t verify_app_in_flash(uint32_t arm_r0, uint8_t *arm_r1) {
    extern uint32_t g_8008e50, g_8008e54, g_8008e58, g_8008e5c, g_8008e60, g_8008e64, g_8008e68, g_8008e6c, g_8008e70, g_8008e7c;
    uint8_t v5;
    uint32_t v6, v15, v16, v25;
    *(uint32_t*)(arm_r13 - 0x28) = arm_d8;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x24) = (uint32_t)(arm_d8 >> 32);  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x520) = arm_r0;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x4f4) = 0;  /* 0x8008c80 */
    memset(arm_r13 - 0x4f0, 0, 0x1c) /* arguments inferred */;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x428) = 0;  /* 0x8008c80 */
    memset(arm_r13 - 0x424, 0, 0x3fc) /* arguments inferred */;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x4d4) = 0;  /* 0x8008c80 */
    memset(arm_r13 - 0x4d0, 0, 0x3c) /* arguments inferred */;  /* 0x8008c80 */
    *(uint16_t*)(arm_r13 - 0x516) = 0;  /* 0x8008c80 */
    progress_bar(arm_r13 - 0x516, 0, 0) /* arguments inferred */;  /* 0x8008c80 */
    uint32_t v1 = g_8008e50;  /* 0x8008cc8 */
    uint32_t v2 = g_8008e54;  /* 0x8008cca */
    uint32_t v3 = 0;  /* 0x8008c8c */
    uint32_t v4 = arm_r13 - 0x4f4;  /* 0x8008c80 */
    while (true) {
        v5 = *(uint8_t*)v1;  /* 0x8008cd2 */
        v1 = v1 + 1;  /* 0x8008cd2 */
        *(uint8_t*)v4 = v5;  /* 0x8008cd2 */
        v3 = (v5 == 0xff ? v3 + 1 : v3) & 0xff;  /* 0x8008cd2 */
        if (v1 == v2) break;  /* 0x8008cca */
        v4 = v4 + 1;  /* 0x8008cd2 */
    }
    if (v3 == 0x20) {  /* 0x8008ce4 */
        v6 = app_flash_is_blank();  /* 0x8008cec */
        if (v6 != 0) return 0xc;  /* 0x8008cec */
        progress_bar(arm_r13 - 0x516, 0x67, 0x3e8) /* arguments inferred */;  /* 0x8008c80 */
        return v6;  /* 0x8008d06 */
    }
    memset(arm_r13 - 0x494, 0, 0x6c, (uint32_t)v5) /* arguments inferred */;  /* 0x8008c80 */
    uint32_t v7 = g_8008e58;  /* 0x8008d1e */
    uint32_t v8 = g_8008e64;  /* 0x8008d24 */
    *(uint32_t*)(arm_r13 - 0x48c) = g_8008e5c;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x488) = v7;  /* 0x8008c80 */
    uint32_t v9 = g_8008e68;  /* 0x8008d2a */
    *(uint32_t*)(arm_r13 - 0x484) = g_8008e60;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x480) = v9;  /* 0x8008c80 */
    uint32_t v10 = g_8008e6c;  /* 0x8008d30 */
    *(uint32_t*)(arm_r13 - 0x47c) = v8;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x478) = v10;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x474) = g_8008e70;  /* 0x8008c80 */
    *(uint32_t*)(arm_r13 - 0x470) = g_8008e70 + 0x3c5cf36e;  /* 0x8008c80 */
    uint32_t v11 = *(uint32_t*)(g_8008e50 + 0x20);  /* 0x8008d48 */
    if (v11 >= 0xe0000) {  /* 0x8008d4a */
        sha256_ctx_zero(arm_r13 - 0x494, g_8008e60, g_8008e5c, g_8008e50) /* arguments inferred */;  /* 0x8008c80 */
        return 8;  /* 0x8008d10 */
    }
    uint32_t v12 = v11 + 0x1e0;  /* 0x8008d4a */
    uint32_t v13 = 0xa;  /* 0x8008d6a */
    while (true) {
        uint32_t v14 = v12 >= 0x400 ? 0x400 : v12;  /* 0x8008d6e */
        v6 = v12 - v14;  /* 0x8008d6e */
        v15 = v1 + v14;  /* 0x8008d6e */
        v16 = arm_r13 - 0x428;  /* 0x8008c80 */
        while (true) {
            uint8_t v17 = *(uint8_t*)v1;  /* 0x8008d84 */
            v1 = v1 + 1;  /* 0x8008d84 */
            *(uint8_t*)v16 = v17;  /* 0x8008d84 */
            if (v1 == v15) break;  /* 0x8008d82 */
            v16 = v16 + 1;  /* 0x8008d84 */
        }
        *(uint32_t*)(arm_r13 - 0x51c) = v12;  /* 0x8008c80 */
        mbedtls_sha256_update(arm_r13 - 0x494, arm_r13 - 0x428, v14, v12) /* arguments inferred */;  /* 0x8008c80 */
        memset(arm_r13 - 0x428, 0, 0x400) /* arguments inferred */;  /* 0x8008c80 */
        if (v13 == 0) __unknown_continuation(); /* opaque memory: ARM32 control or predication effect is unsupported */  /* 0x8008d6e */
        v13 = (v13 - 1) & 0xff;  /* 0x8008d6e */
        if (v12 == v14) break;  /* 0x8008d6e */
        v12 = v6;  /* 0x8008d7e */
        v1 = v15;  /* 0x8008d82 */
    }
    mbedtls_sha256_finish(arm_r13 - 0x494, arm_r13 - 0x514) /* arguments inferred */;  /* 0x8008c80 */
    sha256_ctx_zero(arm_r13 - 0x494) /* arguments inferred */;  /* 0x8008c80 */
    uint32_t v18 = arm_r13 - 0x4d4;  /* 0x8008c80 */
    uint32_t v19 = v6;  /* 0x8008d7e */
    while (true) {
        *(uint8_t*)v18 = *(uint8_t*)(v15 + v19);  /* 0x8008d82 */
        if (v19 == 0x3f) break;  /* 0x8008e04 */
        v18 = v18 + 1;  /* 0x8008e04 */
        v19 = v19 + 1;  /* 0x8008e04 */
    }
    uint32_t v20 = arm_r13 - 0x4f4;  /* 0x8008c80 */
    uint32_t v21 = arm_r13 - 0x514;  /* 0x8008c80 */
    uint32_t v22 = 0;  /* 0x8008e12 */
    while (true) {
        uint32_t v23 = *(uint8_t*)v20;  /* 0x8008e14 */
        v20 = v20 + 1;  /* 0x8008e14 */
        uint32_t v24 = *(uint8_t*)v21;  /* 0x8008e14 */
        v21 = v21 + 1;  /* 0x8008e14 */
        if (v23 != v24) return 8;  /* 0x8008d10 */
        v25 = v22 + 1;  /* 0x8008e14 */
        if (v22 == 0x1f) break;  /* 0x8008e14 */
        v22 = v25;  /* 0x8008e20 */
    }
    uint32_t v26 = uECC_verify(arm_r13 - 0x514, arm_r13 - 0x4d4, g_8008e7c, v25) /* arguments inferred */;  /* 0x8008c80 */
    *arm_r1 = v26 & 0xff;  /* 0x8008e2c */
    if ((*(uint32_t*)(arm_r13 - 0x520) | (v26 & 0xff)) != 0) return v6;  /* 0x8008c80 */
    return 8;  /* 0x8008d10 */
}

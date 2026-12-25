// clear_status_area @ 0x080088d4 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 18, "recorded_instructions": 121, "rendered_instructions": 121, "rendered_exact": 111, "rendered_partial": 10, "rendered_opaque": 0, "structured_diamonds": 6, "structured_loops": 3, "stack_accesses": 0, "output_limited": false}
struct s_80088d4_1 {
    uint16_t field_0;
    uint16_t field_2;
    uint16_t field_4;
    uint16_t field_6;
    uint16_t field_8;
    uint16_t field_a;
};
// assumes: aapcs32 at 10 calls with inferred arguments; a callee given a frame address touches only the object there; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r11 not shown
uint32_t clear_status_area(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    extern uint32_t g_80088d0, g_8008648, g_800864c;
    struct s_80088d4_1 local_38;
    uint32_t v17, v18;
    *(uint32_t*)(arm_r13 - 0x10) = arm_r0;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0xc) = arm_r1;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 8) = arm_r2;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 4) = arm_r14;  /* 0x80087ac */
    uint8_t v1 = *(uint8_t*)(font_get(1) /* arguments inferred */ + 1);  /* 0x80088d6 */
    *(uint16_t*)(arm_r13 - 0xe) = 0xb4;  /* 0x80088d4 */
    *(uint16_t*)(arm_r13 - 0xa) = v1;  /* 0x80088d4 */
    *(uint16_t*)(arm_r13 - 0x10) = 0;  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0xc) = 0xf0;  /* 0x80087ac */
    uint32_t v2 = *(uint32_t*)(arm_r13 - 0x10);  /* 0x80087ac */
    uint32_t v3 = *(uint32_t*)(arm_r13 - 0xc);  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x10) = arm_r9;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0xc) = arm_r10;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 4) = *(uint32_t*)(arm_r13 - 4);  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x40) = v2;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x3c) = v3;  /* 0x80087ac */
    uint32_t v4 = *(uint16_t*)(arm_r13 - 0x3a);  /* 0x80087ac */
    local_38.field_0 = *(uint16_t*)(arm_r13 - 0x40);  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0x2c) = *(uint16_t*)(arm_r13 - 0x3e);  /* 0x80087ac */
    local_38.field_2 = *(uint16_t*)(arm_r13 - 0x40) + (uint32_t)*(uint16_t*)(arm_r13 - 0x3c);  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0x2a) = *(uint16_t*)(arm_r13 - 0x3e) + v4;  /* 0x80087ac */
    local_38.field_6 = 0xf0;  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0x26) = 0x140;  /* 0x80087ac */
    local_38.field_4 = local_38.field_8 = local_38.field_a = *(uint16_t*)(arm_r13 - 0x28) = *(uint16_t*)(arm_r13 - 0x24) = *(uint16_t*)(arm_r13 - 0x22) = 0;  /* 0x80087ac */
    rect_clip(&local_38, v4, 0xf0, 0x140) /* arguments inferred */;  /* 0x80087ac */
    uint32_t v5 = rect_clip(arm_r13 - 0x2c) /* arguments inferred */;  /* 0x80087ac */
    uint32_t v6 = local_38.field_8;  /* 0x80087ac */
    uint32_t v7 = local_38.field_a;  /* 0x80087ac */
    uint32_t v8 = *(uint16_t*)(arm_r13 - 0x24);  /* 0x80087ac */
    uint32_t v9 = *(uint16_t*)(arm_r13 - 0x22);  /* 0x80087ac */
    uint32_t v10 = (v7 - v6) & 0xffff;  /* 0x8008814 */
    if (v10 == 0) return v5;  /* 0x8008810 */
    uint32_t v11 = (v9 - v8) & 0xffff;  /* 0x800881c */
    if (v11 == 0) return v5;  /* 0x8008810 */
    uint16_t v12 = rgb888_to_rgb565_be(0, v7) /* arguments inferred */;  /* 0x8008818 */
    uint32_t v13 = v11 * v10;  /* 0x8008828 */
    uint32_t v14 = (v13 << 1) / 0x1e00;  /* 0x800883e */
    uint32_t v15 = g_80088d0;  /* 0x8008850 */
    uint32_t v16 = v14 * 0x1e00;  /* 0x8008844 */
    if ((v13 << 1) < 0x1e00) {  /* 0x800883e */
        v17 = v13 & 0xffff;  /* 0x800883e */
        while (true) {
            v17 = (v17 - 1) & 0xffff;  /* 0x8008876 */
            if (v17 == 0xffff) break;  /* 0x8008872 */
            *(uint16_t*)v15 = v12;  /* 0x800883a */
            v15 = v15 + 2;  /* 0x8008876 */
        }
    } else {
        v18 = 0;  /* 0x80087d6 */
        while (true) {
            uint32_t v19 = v15 + v18;  /* 0x8008850 */
            uint32_t v20 = v18 + 2;  /* 0x8008860 */
            if (v18 == 0x1e00) break;  /* 0x800885c */
            *(uint16_t*)v19 = v12;  /* 0x800883a */
            v18 = v20;  /* 0x8008864 */
        }
    }
    lcd_cs_low();  /* 0x8008886 */
    uint32_t v21 = __result_arm_r1();  /* 0x8008886 */
    lcd_caset(v6, v21 & 0xffff) /* arguments inferred */;  /* 0x8008814 */
    lcd_raset(v8, (v9 - 1) & 0xffff) /* arguments inferred */;  /* 0x800881c */
    uint32_t v22 = lcd_cmd(0x2c, 0, 0) /* arguments inferred */;  /* 0x800889c */
    uint32_t v23 = 0;  /* 0x80088a6 */
    while ((int32_t)v23 < (int32_t)v14) {  /* 0x800884c */
        v22 = lcd_send_linebuf(0x1e00) /* arguments inferred */;  /* 0x80088ac */
        v23 = v23 + 1;  /* 0x80088a8 */
    }
    if ((v13 << 1) != v16) v22 = lcd_send_linebuf(((v13 << 1) - v16) & 0xffff) /* arguments inferred */;  /* 0x800883e */
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v24 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v24 = *(uint8_t*)v24 | 1;  /* 0x800863a */
    return v22;  /* 0x8008646 */
}

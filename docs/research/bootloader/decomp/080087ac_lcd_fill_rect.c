// lcd_fill_rect @ 0x080087ac — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 17, "recorded_instructions": 105, "rendered_instructions": 105, "rendered_exact": 96, "rendered_partial": 9, "rendered_opaque": 0, "structured_diamonds": 6, "structured_loops": 3, "stack_accesses": 0, "output_limited": false}
struct s_80087ac_1 {
    uint16_t field_0;
    uint16_t field_2;
    uint16_t field_4;
    uint16_t field_6;
    uint16_t field_8;
    uint16_t field_a;
};
struct s_80087ac_2 {
    uint16_t field_0;
    uint16_t field_2;
    uint16_t field_4;
    uint16_t field_6;
    uint16_t field_8;
    uint16_t field_a;
    uint8_t pad_c[0x20];
};
// assumes: aapcs32 at 9 calls with inferred arguments; a callee given a frame address touches only the object there; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10, arm_r11, arm_r14 not shown
uint32_t lcd_fill_rect(uint32_t arm_r0, uint32_t arm_r1, uint32_t arm_r2) {
    extern uint32_t g_80088d0, g_8008648, g_800864c;
    struct s_80087ac_1 local_38;
    struct s_80087ac_2 local_2c;
    uint32_t v14, v15;
    *(uint32_t*)(arm_r13 - 0x40) = arm_r0;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x3c) = arm_r1;  /* 0x80087ac */
    uint32_t v1 = *(uint16_t*)(arm_r13 - 0x3a);  /* 0x80087ac */
    local_38.field_0 = *(uint16_t*)(arm_r13 - 0x40);  /* 0x80087ac */
    local_2c.field_0 = *(uint16_t*)(arm_r13 - 0x3e);  /* 0x80087ac */
    local_38.field_2 = *(uint16_t*)(arm_r13 - 0x40) + (uint32_t)*(uint16_t*)(arm_r13 - 0x3c);  /* 0x80087ac */
    local_2c.field_2 = *(uint16_t*)(arm_r13 - 0x3e) + v1;  /* 0x80087ac */
    local_38.field_6 = 0xf0;  /* 0x80087ac */
    local_2c.field_6 = 0x140;  /* 0x80087ac */
    local_38.field_4 = local_38.field_8 = local_38.field_a = local_2c.field_4 = local_2c.field_8 = local_2c.field_a = 0;  /* 0x80087ac */
    rect_clip(&local_38, v1, 0xf0, 0x140) /* arguments inferred */;  /* 0x80087ac */
    uint32_t v2 = rect_clip(&local_2c) /* arguments inferred */;  /* 0x80087ac */
    uint32_t v3 = local_38.field_8;  /* 0x80087ac */
    uint32_t v4 = local_38.field_a;  /* 0x80087ac */
    uint32_t v5 = local_2c.field_8;  /* 0x80087ac */
    uint32_t v6 = local_2c.field_a;  /* 0x80087ac */
    uint32_t v7 = (v4 - v3) & 0xffff;  /* 0x8008814 */
    if (v7 == 0) return v2;  /* 0x8008810 */
    uint32_t v8 = (v6 - v5) & 0xffff;  /* 0x800881c */
    if (v8 == 0) return v2;  /* 0x8008810 */
    uint16_t v9 = rgb888_to_rgb565_be(arm_r2, v4) /* arguments inferred */;  /* 0x8008818 */
    uint32_t v10 = v8 * v7;  /* 0x8008828 */
    uint32_t v11 = (v10 << 1) / 0x1e00;  /* 0x800883e */
    uint32_t v12 = g_80088d0;  /* 0x8008850 */
    uint32_t v13 = v11 * 0x1e00;  /* 0x8008844 */
    if ((v10 << 1) < 0x1e00) {  /* 0x800883e */
        v14 = v10 & 0xffff;  /* 0x800883e */
        while (true) {
            v14 = (v14 - 1) & 0xffff;  /* 0x8008876 */
            if (v14 == 0xffff) break;  /* 0x8008872 */
            *(uint16_t*)v12 = v9;  /* 0x800883a */
            v12 = v12 + 2;  /* 0x8008876 */
        }
    } else {
        v15 = 0;  /* 0x80087d6 */
        while (true) {
            uint32_t v16 = v12 + v15;  /* 0x8008850 */
            uint32_t v17 = v15 + 2;  /* 0x8008860 */
            if (v15 == 0x1e00) break;  /* 0x800885c */
            *(uint16_t*)v16 = v9;  /* 0x800883a */
            v15 = v17;  /* 0x8008864 */
        }
    }
    lcd_cs_low();  /* 0x8008886 */
    uint32_t v18 = __result_arm_r1();  /* 0x8008886 */
    lcd_caset(v3, v18 & 0xffff) /* arguments inferred */;  /* 0x8008814 */
    lcd_raset(v5, (v6 - 1) & 0xffff) /* arguments inferred */;  /* 0x800881c */
    uint32_t v19 = lcd_cmd(0x2c, 0, 0) /* arguments inferred */;  /* 0x800889c */
    uint32_t v20 = 0;  /* 0x80088a6 */
    while ((int32_t)v20 < (int32_t)v11) {  /* 0x800884c */
        v19 = lcd_send_linebuf(0x1e00) /* arguments inferred */;  /* 0x80088ac */
        v20 = v20 + 1;  /* 0x80088a8 */
    }
    if ((v10 << 1) != v13) v19 = lcd_send_linebuf(((v10 << 1) - v13) & 0xffff) /* arguments inferred */;  /* 0x800883e */
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v21 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v21 = *(uint8_t*)v21 | 1;  /* 0x800863a */
    return v19;  /* 0x8008646 */
}

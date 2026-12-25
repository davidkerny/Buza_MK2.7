// draw_header_rule @ 0x0800bd3c — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 18, "recorded_instructions": 120, "rendered_instructions": 120, "rendered_exact": 111, "rendered_partial": 9, "rendered_opaque": 0, "structured_diamonds": 6, "structured_loops": 3, "stack_accesses": 0, "output_limited": false}
struct s_800bd3c_1 {
    uint16_t field_0;
    uint16_t field_2;
    uint16_t field_4;
    uint16_t field_6;
    uint16_t field_8;
    uint16_t field_a;
};
// assumes: aapcs32 at 9 calls with inferred arguments; a callee given a frame address touches only the object there; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r10 not shown
uint32_t draw_header_rule(uint32_t arm_r0, uint32_t arm_r1) {
    extern uint32_t g_80088d0, g_8008648, g_800864c;
    struct s_800bd3c_1 local_38;
    uint32_t v16, v17;
    *(uint16_t*)(arm_r13 - 8) = 0xa;  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 6) = 0x45;  /* 0x800bd3c */
    *(uint16_t*)(arm_r13 - 4) = 0xdc;  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 2) = 1;  /* 0x800bd3c */
    *(uint32_t*)(arm_r13 - 0x10) = arm_r1;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0xc) = arm_r0;  /* 0x80087ac */
    uint32_t v1 = *(uint32_t*)(arm_r13 - 8);  /* 0x80087ac */
    uint32_t v2 = *(uint32_t*)(arm_r13 - 4);  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 8) = arm_r11;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 4) = arm_r14;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x40) = v1;  /* 0x80087ac */
    *(uint32_t*)(arm_r13 - 0x3c) = v2;  /* 0x80087ac */
    uint32_t v3 = *(uint16_t*)(arm_r13 - 0x3a);  /* 0x80087ac */
    local_38.field_0 = *(uint16_t*)(arm_r13 - 0x40);  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0x2c) = *(uint16_t*)(arm_r13 - 0x3e);  /* 0x80087ac */
    local_38.field_2 = *(uint16_t*)(arm_r13 - 0x40) + (uint32_t)*(uint16_t*)(arm_r13 - 0x3c);  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0x2a) = *(uint16_t*)(arm_r13 - 0x3e) + v3;  /* 0x80087ac */
    local_38.field_6 = 0xf0;  /* 0x80087ac */
    *(uint16_t*)(arm_r13 - 0x26) = 0x140;  /* 0x80087ac */
    local_38.field_4 = local_38.field_8 = local_38.field_a = *(uint16_t*)(arm_r13 - 0x28) = *(uint16_t*)(arm_r13 - 0x24) = *(uint16_t*)(arm_r13 - 0x22) = 0;  /* 0x80087ac */
    rect_clip(&local_38, v3, 0xf0, 0x140) /* arguments inferred */;  /* 0x80087ac */
    uint32_t v4 = rect_clip(arm_r13 - 0x2c) /* arguments inferred */;  /* 0x80087ac */
    uint32_t v5 = local_38.field_8;  /* 0x80087ac */
    uint32_t v6 = local_38.field_a;  /* 0x80087ac */
    uint32_t v7 = *(uint16_t*)(arm_r13 - 0x24);  /* 0x80087ac */
    uint32_t v8 = *(uint16_t*)(arm_r13 - 0x22);  /* 0x80087ac */
    uint32_t v9 = (v6 - v5) & 0xffff;  /* 0x8008814 */
    if (v9 == 0) return v4;  /* 0x8008810 */
    uint32_t v10 = (v8 - v7) & 0xffff;  /* 0x800881c */
    if (v10 == 0) return v4;  /* 0x8008810 */
    uint16_t v11 = rgb888_to_rgb565_be(0xffffff, v6) /* arguments inferred */;  /* 0x8008818 */
    uint32_t v12 = v10 * v9;  /* 0x8008828 */
    uint32_t v13 = (v12 << 1) / 0x1e00;  /* 0x800883e */
    uint32_t v14 = g_80088d0;  /* 0x8008850 */
    uint32_t v15 = v13 * 0x1e00;  /* 0x8008844 */
    if ((v12 << 1) < 0x1e00) {  /* 0x800883e */
        v16 = v12 & 0xffff;  /* 0x800883e */
        while (true) {
            v16 = (v16 - 1) & 0xffff;  /* 0x8008876 */
            if (v16 == 0xffff) break;  /* 0x8008872 */
            *(uint16_t*)v14 = v11;  /* 0x800883a */
            v14 = v14 + 2;  /* 0x8008876 */
        }
    } else {
        v17 = 0;  /* 0x80087d6 */
        while (true) {
            uint32_t v18 = v14 + v17;  /* 0x8008850 */
            uint32_t v19 = v17 + 2;  /* 0x8008860 */
            if (v17 == 0x1e00) break;  /* 0x800885c */
            *(uint16_t*)v18 = v11;  /* 0x800883a */
            v17 = v19;  /* 0x8008864 */
        }
    }
    lcd_cs_low();  /* 0x8008886 */
    uint32_t v20 = __result_arm_r1();  /* 0x8008886 */
    lcd_caset(v5, v20 & 0xffff) /* arguments inferred */;  /* 0x8008814 */
    lcd_raset(v7, (v8 - 1) & 0xffff) /* arguments inferred */;  /* 0x800881c */
    uint32_t v21 = lcd_cmd(0x2c, 0, 0) /* arguments inferred */;  /* 0x800889c */
    uint32_t v22 = 0;  /* 0x80088a6 */
    while ((int32_t)v22 < (int32_t)v13) {  /* 0x800884c */
        v21 = lcd_send_linebuf(0x1e00) /* arguments inferred */;  /* 0x80088ac */
        v22 = v22 + 1;  /* 0x80088a8 */
    }
    if ((v12 << 1) != v15) v21 = lcd_send_linebuf(((v12 << 1) - v15) & 0xffff) /* arguments inferred */;  /* 0x800883e */
    *(uint32_t*)(g_8008648 + 0x18) = 0x200;  /* 0x8008630 */
    uint32_t v23 = g_800864c + 0x504;  /* 0x8008638 */
    *(uint8_t*)v23 = *(uint8_t*)v23 | 1;  /* 0x800863a */
    return v21;  /* 0x8008646 */
}

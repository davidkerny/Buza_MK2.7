// draw_splash @ 0x080090de — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 3, "recorded_instructions": 81, "rendered_instructions": 81, "rendered_exact": 71, "rendered_partial": 10, "rendered_opaque": 0, "structured_diamonds": 1, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 10 calls with inferred arguments; a callee given a frame address touches only the object there; 7 stores of stack arguments shown only as the arguments of their calls; saves of arm_r4, arm_r5, arm_r6, arm_r8, arm_r9, arm_r14 not shown
uint32_t draw_splash(uint32_t arm_r0) {
    uint32_t local_30, local_44;
    extern uint32_t g_80091c0, g_80091c4, g_80091c8, g_80091cc;
    local_30 = 0;  /* 0x80090de */
    memset(arm_r13 - 0x2c, 0, 0x13) /* arguments inferred */;  /* 0x80090de */
    uint32_t v1 = font_get(4) /* arguments inferred */;  /* 0x80090f4 */
    *(uint16_t*)(arm_r13 - 0x38) = 0x69;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x36) = 0x6e;  /* 0x80090de */
    local_44 = v1;  /* 0x80090de */
    uint32_t v2 = g_80091c4;  /* 0x8009116 */
    draw_glyph(*(uint32_t*)(arm_r13 - 0x38), 2, v1, 0, /*?*/ g_80091c0) /* arguments inferred */;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x36) = 0x5b;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x38) = 0x10;  /* 0x80090de */
    draw_glyph(*(uint32_t*)(arm_r13 - 0x38), 0, local_44, 0, /*?*/ v2) /* arguments inferred */;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x38) = 0x10;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x36) = 0x6e;  /* 0x80090de */
    draw_glyph(*(uint32_t*)(arm_r13 - 0x38), 1, local_44, 0, /*?*/ 0xffffff) /* arguments inferred */;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x3e) = 0;  /* 0x80090de */
    uint32_t v3 = progress_bar(arm_r13 - 0x3e, 0, 0) /* arguments inferred */;  /* 0x80090de */
    if (arm_r0 == 0) return v3;  /* 0x8009162 */
    uint32_t v4 = font_get(3) /* arguments inferred */;  /* 0x8009164 */
    uint32_t v5 = *(uint8_t*)(g_80091c8 + 2);  /* 0x800916a */
    uint32_t v6 = *(uint8_t*)(g_80091c8 + 1);  /* 0x800916a */
    sprintf(&local_30, 0x17, g_80091cc, (uint32_t)*(uint8_t*)(g_80091c8), /*?*/ v6, /*?*/ v5) /* arguments inferred */;  /* 0x80090de */
    uint32_t v7 = text_extent((uint32_t)*(uint8_t*)v4, (uint32_t)*(uint8_t*)(v4 + 1), &local_30) /* arguments inferred */;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x38) = 0x78 - ((v7 >> 1) & 0x7fff);  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x36) = 0xa5;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x32) = 0x14;  /* 0x80090de */
    *(uint16_t*)(arm_r13 - 0x34) = v7;  /* 0x80090de */
    return draw_string(*(uint32_t*)(arm_r13 - 0x38), *(uint32_t*)(arm_r13 - 0x34), &local_30, v4, /*?*/ 0, /*?*/ v2) /* arguments inferred */;  /* 0x80090de */
}

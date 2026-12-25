// text_extent @ 0x0800bff8 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 6, "recorded_instructions": 38, "rendered_instructions": 38, "rendered_exact": 37, "rendered_partial": 1, "rendered_opaque": 0, "structured_diamonds": 1, "structured_loops": 1, "stack_accesses": 0, "output_limited": false}
// assumes: aapcs32 at 1 call with inferred arguments; saves of arm_r4, arm_r5, arm_r6, arm_r7, arm_r14 not shown
uint32_t text_extent(uint32_t arm_r0, uint32_t arm_r1, uint8_t *arm_r2) {
    uint32_t local_20, local_1c, local_18;
    local_20 = arm_r0;  /* 0x800bff8 */
    local_1c = arm_r1;  /* 0x800bff8 */
    local_18 = (uint32_t)arm_r2;  /* 0x800bff8 */
    uint32_t v1 = strlen(arm_r2) /* arguments inferred */;  /* 0x800c002 */
    uint32_t v2 = 0;  /* 0x800c006 */
    uint32_t v3 = 0;  /* 0x800c006 */
    uint32_t v4 = 0;  /* 0x800c006 */
    uint8_t *v5 = arm_r2;
    uint32_t v6 = 0;  /* 0x800c006 */
    while (arm_r2 + v1 != v5) {  /* 0x800c002 */
        uint32_t v7 = *v5;  /* 0x800c010 */
        v5 = v5 + 1;  /* 0x800c010 */
        v6 = v6 + arm_r0;  /* 0x800c010 */
        if (v7 == 0xa) {  /* 0x800c03c */
            v3 = (int32_t)v3 < (int32_t)v6 ? v6 : v3;  /* 0x800c010 */
            v2 = v2 + arm_r1;  /* 0x800c010 */
            v6 = 0;  /* 0x800c04e */
        }
        v4 = arm_r1 + v2;  /* 0x800c050 */
    }
    uint32_t v8 = (int32_t)v6 < (int32_t)v3 ? v3 : v6;  /* 0x800c010 */
    uint32_t v9 = (v4 & 0xff & 0xff) << 0x10;  /* 0x800c010 */
    uint32_t v10 = ((v4 >> 8) & 0xff & 0xff) << 0x18;  /* 0x800c010 */
    return (((((v8 & 0xff & 0xff & 0xffff00ff) | (((v8 >> 8) & 0xff & 0xff) << 8)) & 0xff00ffff) | v9) & 0xffffff) | v10;  /* 0x800c018 */
}

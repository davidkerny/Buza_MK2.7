// rect_clip @ 0x08004738 — zword 0.2.4 decompile-id, status complete, coverage {"blocks": 8, "recorded_instructions": 23, "rendered_instructions": 23, "rendered_exact": 23, "rendered_partial": 0, "rendered_opaque": 0, "structured_diamonds": 3, "structured_loops": 0, "stack_accesses": 0, "output_limited": false}
void rect_clip(uint32_t arm_r0) {
    uint16_t v4;
    uint32_t v3, v5;
    uint16_t v1 = *(uint16_t*)arm_r0;  /* 0x8004738 */
    uint16_t v2 = *(uint16_t*)(arm_r0 + 4);  /* 0x800473a */
    if (v1 >= v2) {  /* 0x8004738 */
        v3 = *(uint16_t*)(arm_r0 + 6);  /* 0x800475a */
        if (v1 >= v3) {  /* 0x8004738 */
            *(uint16_t*)(arm_r0 + 8) = 0;  /* 0x8004752 */
            v4 = 0;  /* 0x8004752 */
        } else {
            *(uint16_t*)(arm_r0 + 8) = v1;  /* 0x8004738 */
            v5 = *(uint16_t*)(arm_r0 + 2);  /* 0x8004762 */
            v4 = v3 >= v5 ? v5 : v3;  /* 0x800474a */
        }
    } else {
        v3 = *(uint16_t*)(arm_r0 + 2);  /* 0x8004740 */
        if (v2 >= v3) {  /* 0x800473a */
            *(uint16_t*)(arm_r0 + 8) = 0;  /* 0x8004752 */
            v4 = 0;  /* 0x8004752 */
        } else {
            v5 = *(uint16_t*)(arm_r0 + 6);  /* 0x8004746 */
            *(uint16_t*)(arm_r0 + 8) = v2;  /* 0x800473a */
            v4 = v3 >= v5 ? v5 : v3;  /* 0x800474a */
        }
    }
    *(uint16_t*)(arm_r0 + 0xa) = v4;  /* 0x8004756 */
}  /* 0x8004758 */

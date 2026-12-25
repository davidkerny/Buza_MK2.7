| address | string / data | referenced from |
|---|---|---|
| `0x08012ee0` | [data] | HAL_InitTick_TIM6, ff_follow_path, ff_toupper_cp437, font_get, main |
| `0x08012f68` | [data] | bbf_verify_hash_and_signature, verify_app_in_flash |
| `0x08012f6c` | [data] | uECC_vli_equal |
| `0x0801301c` | [data] | mbedtls_sha256_process |
| `0x0801305c` | [data] | mbedtls_sha256_process |
| `0x0801313a` | 'No error' | screen_error |
| `0x08013ac0` | [data] | main |
| `0x08013ad4` | [data] | main |
| `0x0801d1c8` | [data] | sub_0800e3f8, sub_08010f9c, sub_0801100c |
| `0x0801d1cc` | [data] | ff_follow_path |
| `0x0801d1db` | [data] | bbf_find_first |
| `0x0801d1dd` | '*.bbf' | bbf_find_first |
| `0x0801d1e3` | 'Bootloader %d.%d.%d' | draw_splash |
| `0x0801d1ee` | '%d.%d.%d' | screen_new_firmware |
| `0x0801d1f7` | 'Website:\nprusa.io/%s%.2d' | draw_website_line |
| `0x0801d210` | 'Warning!' | screen_warning_ignore_cancel |
| `0x0801d219` | '%s #%s%.2d' | screen_warning_ignore_cancel |
| `0x0801d224` | 'Firmware signature\nverification failed!' | screen_warning_ignore_cancel |
| `0x0801d24c` | 'Firmware hash\nverification failed!' | screen_warning_ignore_cancel |
| `0x0801d26f` | 'IGNORE' | screen_warning_ignore_cancel |
| `0x0801d276` | 'CANCEL' | screen_warning_ignore_cancel |
| `0x0801d27d` | 'RESET' | screen_error |
| `0x0801d283` | 'CONTINUE' | screen_error |
| `0x0801d28c` | 'Error! #%s%.2d' | screen_error |
| `0x0801d29b` | '%3ds' | draw_countdown |
| `0x0801d2a0` | 'New firmware' | screen_new_firmware |
| `0x0801d2ad` | 'Firmware' | screen_new_firmware |
| `0x0801d2b6` | '%d.%d.%d-%s+%hd' | screen_new_firmware |
| `0x0801d2c6` | '%.6s...' | screen_new_firmware |
| `0x0801d2ce` | '%s\navailable.\nVersion: %s\nFile name: %s' | screen_new_firmware |
| `0x0801d2f6` | 'Waiting ...' | screen_new_firmware |
| `0x0801d302` | 'FLASH' | screen_new_firmware |
| `0x0801d308` | 'SKIP' | screen_new_firmware |
| `0x0801d30d` | '%3d%%' | draw_percent |
| `0x0801d313` | "DON'T PANIC" | screen_dont_panic_erase |
| `0x0801d31f` | 'This operation can\nnot be undone.\nCurrent configura-\ntion will ...' | screen_dont_panic_erase |
| `0x0801d387` | 'ERASE' | screen_dont_panic_erase |
| `0x0801d38d` | [data] | screen_dont_panic_erase |
| `0x0801d390` | '126' | main |
| `0x0801d394` | 'Erasing XFLASH & EEPROM' | main |
| `0x0801d3ac` | 'Verifying firmware' | main |
| `0x0801d3bf` | 'Flashing firmware...' | main |
| `0x0801d3d8` | 'INF' | _printf_float |
| `0x0801d3dc` | 'inf' | _printf_float |
| `0x0801d3dd` | [data] | _strtod_l |
| `0x0801d3e0` | 'NAN' | _printf_float |
| `0x0801d3e4` | 'nan' | _printf_float |
| `0x0801d3e5` | [data] | _strtod_l |
| `0x0801d3e8` | [data] | _dtoa_r, _printf_float |
| `0x0801d3e9` | [data] | _dtoa_r |
| `0x0801d3ea` | '0123456789ABCDEF' | _printf_i |
| `0x0801d3fb` | '0123456789abcdef' | _printf_i |
| `0x0801d40c` | 'e%ld' | _printf_i |
| `0x0801d414` | [data] | _strtod_l |
| `0x0801d428` | [data] | _strtod_l |
| `0x0801d440` | [data] | _strtod_l |
| `0x0801d469` | [data] | sub_080100d4 |
| `0x0801d569` | 'Infinity' | _dtoa_r |
| `0x0801d56c` | 'inity' | _strtod_l |
| `0x0801d572` | 'NaN' | _dtoa_r |
| `0x0801d576` | 'REENT malloc succeeded' | _dtoa_r, sub_08011818, sub_08011898, sub_08011c1c |
| `0x0801d58d` | '/mnt/workspace/workspace/GCC-10-pipeline/jenkins-GCC-10-pipeline-3...' | _dtoa_r |
| `0x0801d60b` | 'Balloc succeeded' | _dtoa_r, sub_080111a4, sub_080118dc, sub_08011968, sub_08011a9c, sub_08011ac8, sub_08011cd0, sub_08011de8, sub_08011ff4 |
| `0x0801d61c` | [data] | _svfiprintf_r, sub_0801276c, sub_08012b70, sub_08012c38 |
| `0x0801d63c` | [data] | _svfiprintf_r, sub_0801276c, sub_08012b70, sub_08012c38 |
| `0x0801d65c` | [data] | _svfiprintf_r, sub_0801276c, sub_08012b70, sub_08012c38 |
| `0x0801d67c` | '/mnt/workspace/workspace/GCC-10-pipeline/jenkins-GCC-10-pipeline-3...' | sub_080111a4 |
| `0x0801d704` | [data] | _strtod_l, sub_080111a4 |
| `0x0801d716` | '/mnt/workspace/workspace/GCC-10-pipeline/jenkins-GCC-10-pipeline-3...' | sub_08011818, sub_08011898, sub_080118dc, sub_08011968, sub_08011a9c, sub_08011ac8, sub_08011c1c, sub_08011cd0, sub_08011de8, sub_08011ff4 |
| `0x0801d798` | [data] | _dtoa_r, _strtod_l |
| `0x0801d7c0` | [data] | _dtoa_r, _strtod_l |
| `0x0801d888` | [data] | sub_08011c1c |
| `0x0801d894` | '#-0+ ' | _svfiprintf_r, _svfprintf_r |
| `0x0801d89a` | 'hlL' | _svfiprintf_r, _svfprintf_r |
| `0x0801d89e` | 'efgEFG' | _svfiprintf_r, _svfprintf_r |
| `0x0801d8a5` | ', function: ' | __assert_func |
| `0x0801d8b2` | 'assertion "%s" failed: file "%s", line %d%s%s\n' | __assert_func |
| `0x0801d8e0` | [data] | __assert_func, _printf_i, _strtod_l |
| `0x0801d8ec` | [data] | __libc_init_array |
| `0x0801d8f8` | [data] | __libc_init_array, memset |
| `0x0801d8fc` | [data] | memset |
| `0x0801d960` | [data] | sub_0800e3f8 |
| `0x0801fffa` | [data] | draw_splash |

# zword pseudocode of the MINI bootloader 2.6.0 LCD/UI functions

zword 0.2.4, raw Cortex-M view base 0x08000000, binary id `f0756d711894ddf1b00b4055f9bb49fcaf601c02c422100d31ee79f4292676a7`. Names come from `functions.csv`.

| addr | name | status | lines | unknowns | min confidence |
|---|---|---|---|---|---|
| 0x080046b6 | rgb888_to_rgb565_be | complete | 4 | 0 | high |
| 0x080046d4 | linebuf_fill_rect | complete | 32 | 0 | medium |
| 0x08004738 | rect_clip | complete | 28 | 0 | high |
| 0x0800861c | font_get | complete | 4 | 0 | high |
| 0x08008690 | lcd_cmd | complete | 32 | 0 | medium |
| 0x0800870c | lcd_caset | partial | 11 | 3 | low |
| 0x08008734 | lcd_raset | partial | 11 | 3 | low |
| 0x0800875c | lcd_clear | complete | 28 | 0 | medium |
| 0x080087ac | lcd_fill_rect | complete | 82 | 0 | medium |
| 0x080088d4 | clear_status_area | complete | 86 | 0 | medium |
| 0x08008902 | draw_rounded_rect_aa | partial | 109 | 4 | low |
| 0x08008b6c | progress_bar | partial | 22 | 4 | low |
| 0x08008e80 | draw_glyph | partial | 166 | 5 | low |
| 0x08009064 | draw_string | complete | 32 | 0 | low |
| 0x080090de | draw_splash | complete | 32 | 0 | low |
| 0x080091d0 | draw_website_line | complete | 15 | 0 | low |
| 0x08009230 | screen_warning_ignore_cancel | complete | 92 | 0 | low |
| 0x08009468 | screen_error | partial | 56 | 3 | low |
| 0x080095a8 | screen_status_text | complete | 19 | 0 | low |
| 0x08009620 | draw_status_with_value | complete | 50 | 0 | low |
| 0x0800971c | draw_countdown | complete | 9 | 0 | medium |
| 0x0800974c | screen_new_firmware | partial | 104 | 3 | low |
| 0x08009ae4 | draw_percent | complete | 9 | 0 | medium |
| 0x08009b1c | screen_dont_panic_erase | complete | 72 | 0 | low |
| 0x0800bd3c | draw_header_rule | complete | 82 | 0 | medium |
| 0x0800bd6a | draw_button | complete | 70 | 0 | low |
| 0x0800bff8 | text_extent | complete | 28 | 0 | medium |
| 0x0800cb2c | lcd_send_linebuf | complete | 14 | 0 | medium |
| 0x08008c80 | verify_app_in_flash | partial | 103 | 3 | medium |
| 0x08009cf4 | main | partial | 725 | 17 | low |

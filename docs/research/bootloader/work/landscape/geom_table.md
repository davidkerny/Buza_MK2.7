| function | addr | bytes | instruction | value | encoding | class |
|---|---|---|---|---|---|---|
| linebuf_fill_rect | 0x08004714 | 04f10204 | `add.w r4, r4, #2` | 2 | T2 32-bit modified-imm/imm12 | coord? |
| linebuf_fill_rect | 0x08004722 | 0132 | `adds r2, #1` | 1 | T1 16-bit imm8 | coord? |
| linebuf_fill_rect | 0x08004726 | 0135 | `adds r5, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_rst_high | 0x08004788 | 4ff48072 | `mov.w r2, #0x100` | 256 | T2 32-bit modified-imm/imm12 | coord? |
| font_get | 0x0800861e | 0622 | `movs r2, #6` | 6 | T1 16-bit imm8 | coord? |
| font_get | 0x0800862c | e02e | `cmp r6, #0xe0` | 224 | T1 16-bit imm8 | coord? |
| lcd_cmd | 0x080086ca | 0122 | `movs r2, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_caset | 0x08008710 | 0422 | `movs r2, #4` | 4 | T1 16-bit imm8 | coord? |
| lcd_caset | 0x08008720 | 2a20 | `movs r0, #0x2a` | 42 | T1 16-bit imm8 | coord? |
| lcd_caset | 0x08008730 | 5df804fb | `ldr pc, [sp], #4` | 4 | T2 32-bit modified-imm/imm12 | coord? |
| lcd_raset | 0x08008738 | 0422 | `movs r2, #4` | 4 | T1 16-bit imm8 | coord? |
| lcd_raset | 0x08008748 | 2b20 | `movs r0, #0x2b` | 43 | T1 16-bit imm8 | coord? |
| lcd_raset | 0x08008758 | 5df804fb | `ldr pc, [sp], #4` | 4 | T2 32-bit modified-imm/imm12 | coord? |
| lcd_clear | 0x08008766 | 0133 | `adds r3, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_clear | 0x0800876c | 22f8020b | `strh r0, [r2], #2` | 2 | T2 32-bit modified-imm/imm12 | coord? |
| lcd_clear | 0x08008776 | ef21 | `movs r1, #0xef` | 239 | T1 16-bit imm8 | SCREEN |
| lcd_clear | 0x0800877e | 40f23f11 | `movw r1, #0x13f` | 319 | T3 MOVW imm16 | SCREEN |
| lcd_clear | 0x0800878c | 2c20 | `movs r0, #0x2c` | 44 | T1 16-bit imm8 | coord? |
| lcd_clear | 0x08008792 | 1424 | `movs r4, #0x14` | 20 | T1 16-bit imm8 | coord? |
| lcd_clear | 0x0800879c | 013c | `subs r4, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_fill_rect | 0x080087e2 | f022 | `movs r2, #0xf0` | 240 | T1 16-bit imm8 | SCREEN |
| lcd_fill_rect | 0x080087e4 | 4ff4a073 | `mov.w r3, #0x140` | 320 | T2 32-bit modified-imm/imm12 | SCREEN |
| lcd_fill_rect | 0x08008864 | 0233 | `adds r3, #2` | 2 | T1 16-bit imm8 | coord? |
| lcd_fill_rect | 0x08008876 | 013b | `subs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_fill_rect | 0x0800887e | 22f8020b | `strh r0, [r2], #2` | 2 | T2 32-bit modified-imm/imm12 | coord? |
| lcd_fill_rect | 0x08008884 | 0139 | `subs r1, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_fill_rect | 0x08008892 | 691e | `subs r1, r5, #1` | 1 | T1 16-bit imm8 | coord? |
| lcd_fill_rect | 0x080088a0 | 2c20 | `movs r0, #0x2c` | 44 | T1 16-bit imm8 | coord? |
| lcd_fill_rect | 0x080088b4 | 0135 | `adds r5, #1` | 1 | T1 16-bit imm8 | coord? |
| clear_status_area | 0x080088d6 | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| clear_status_area | 0x080088dc | b421 | `movs r1, #0xb4` | 180 | T1 16-bit imm8 | coord? |
| clear_status_area | 0x080088e6 | f021 | `movs r1, #0xf0` | 240 | T1 16-bit imm8 | SCREEN |
| clear_status_area | 0x080088fc | 5df804eb | `ldr lr, [sp], #4` | 4 | T2 32-bit modified-imm/imm12 | coord? |
| draw_rounded_rect_aa | 0x0800893e | ef2b | `cmp r3, #0xef` | 239 | T1 16-bit imm8 | SCREEN |
| draw_rounded_rect_aa | 0x08008948 | baf5a07f | `cmp.w sl, #0x140` | 320 | T2 32-bit modified-imm/imm12 | SCREEN |
| draw_rounded_rect_aa | 0x08008950 | 0f2e | `cmp r6, #0xf` | 15 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x08008960 | 0123 | `movne r3, #1` | 1 | T1 16-bit | coord? |
| draw_rounded_rect_aa | 0x080089c0 | 102b | `cmp r3, #0x10` | 16 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x080089c8 | 4ff0100b | `movhs.w fp, #0x10` | 16 | T2 32-bit modified-imm/imm12 | coord? |
| draw_rounded_rect_aa | 0x08008a24 | 01f10101 | `add.w r1, r1, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_rounded_rect_aa | 0x08008a2a | 0132 | `addlt r2, #1` | 1 | T1 16-bit | coord? |
| draw_rounded_rect_aa | 0x08008a42 | 4ff00105 | `mov.w r5, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_rounded_rect_aa | 0x08008a8e | 0133 | `adds r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x08008a94 | 0123 | `movs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x08008aae | 01f10101 | `add.w r1, r1, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_rounded_rect_aa | 0x08008ab4 | 0132 | `addlt r2, #1` | 1 | T1 16-bit | coord? |
| draw_rounded_rect_aa | 0x08008ace | 4ff00105 | `mov.w r5, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_rounded_rect_aa | 0x08008b20 | 0139 | `subs r1, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x08008b42 | 2c20 | `movs r0, #0x2c` | 44 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x08008b4e | 0133 | `adds r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_rounded_rect_aa | 0x08008b52 | 0af11003 | `add.w r3, sl, #0x10` | 16 | T2 32-bit modified-imm/imm12 | coord? |
| progress_bar | 0x08008b90 | 1023 | `movs r3, #0x10` | 16 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008b96 | 9423 | `movs r3, #0x94` | 148 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008b9c | ce23 | `movs r3, #0xce` | 206 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008ba2 | 0c23 | `movs r3, #0xc` | 12 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008ba8 | 0f21 | `movs r1, #0xf` | 15 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008baa | 0623 | `movs r3, #6` | 6 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008bc4 | 0a2c | `cmp r4, #0xa` | 10 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008bcc | 0124 | `movls r4, #1` | 1 | T1 16-bit | coord? |
| progress_bar | 0x08008bd4 | 0a22 | `movhi r2, #0xa` | 10 | T1 16-bit | coord? |
| progress_bar | 0x08008bfc | 0135 | `adds r5, #1` | 1 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c1e | 0c2a | `cmp r2, #0xc` | 12 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c24 | 4ff00c08 | `movlo.w r8, #0xc` | 12 | T2 32-bit modified-imm/imm12 | coord? |
| progress_bar | 0x08008c28 | ce2a | `cmp r2, #0xce` | 206 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c2a | 4ff01002 | `mov.w r2, #0x10` | 16 | T2 32-bit modified-imm/imm12 | coord? |
| progress_bar | 0x08008c32 | 4ff09402 | `mov.w r2, #0x94` | 148 | T2 32-bit modified-imm/imm12 | coord? |
| progress_bar | 0x08008c40 | 0c22 | `movs r2, #0xc` | 12 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c48 | cf22 | `movs r2, #0xcf` | 207 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c4a | 0623 | `movs r3, #6` | 6 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c66 | 012c | `cmp r4, #1` | 1 | T1 16-bit imm8 | coord? |
| progress_bar | 0x08008c6a | 0a20 | `movs r0, #0xa` | 10 | T1 16-bit imm8 | coord? |
| draw_glyph | 0x08008ebe | 0126 | `movs r6, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_glyph | 0x08008ec4 | 013e | `subs r6, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_glyph | 0x08008ef6 | 4ff0ff0a | `mov.w sl, #0xff` | 255 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008f0e | 4ff0080c | `mov.w ip, #8` | 8 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008f1c | c2f10802 | `rsb.w r2, r2, #8` | 8 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008f50 | 80f00100 | `eorne r0, r0, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008f56 | 12f8013b | `ldrbeq r3, [r2], #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008f7c | 0131 | `adds r1, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_glyph | 0x08008f90 | c1f1ff02 | `rsb.w r2, r1, #0xff` | 255 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008fd0 | 08f10108 | `add.w r8, r8, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08008ff2 | 0ef1010e | `add.w lr, lr, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| draw_glyph | 0x08009002 | 591e | `subs r1, r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_glyph | 0x08009010 | 591e | `subs r1, r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_glyph | 0x08009028 | 2c20 | `movs r0, #0x2c` | 44 | T1 16-bit imm8 | coord? |
| draw_string | 0x08009094 | 0a29 | `cmp r1, #0xa` | 10 | T1 16-bit imm8 | coord? |
| draw_string | 0x080090ac | 0135 | `adds r5, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_splash | 0x080090e6 | 1322 | `movs r2, #0x13` | 19 | T1 16-bit imm8 | coord? |
| draw_splash | 0x080090f4 | 0420 | `movs r0, #4` | 4 | T1 16-bit imm8 | coord? |
| draw_splash | 0x080090fa | 4ff06e08 | `mov.w r8, #0x6e` | 110 | T2 32-bit modified-imm/imm12 | coord? |
| draw_splash | 0x080090fe | 6923 | `movs r3, #0x69` | 105 | T1 16-bit imm8 | coord? |
| draw_splash | 0x08009112 | 0221 | `movs r1, #2` | 2 | T1 16-bit imm8 | coord? |
| draw_splash | 0x0800911c | 4ff01009 | `mov.w sb, #0x10` | 16 | T2 32-bit modified-imm/imm12 | coord? |
| draw_splash | 0x08009120 | 5b23 | `movs r3, #0x5b` | 91 | T1 16-bit imm8 | coord? |
| draw_splash | 0x0800914a | 0121 | `movs r1, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_splash | 0x08009164 | 0320 | `movs r0, #3` | 3 | T1 16-bit imm8 | coord? |
| draw_splash | 0x0800917a | 1721 | `movs r1, #0x17` | 23 | T1 16-bit imm8 | coord? |
| draw_splash | 0x08009190 | c3f17803 | `rsb.w r3, r3, #0x78` | 120 | T2 32-bit modified-imm/imm12 | CENTRE |
| draw_splash | 0x08009198 | a523 | `movs r3, #0xa5` | 165 | T1 16-bit imm8 | coord? |
| draw_splash | 0x0800919e | 1423 | `movs r3, #0x14` | 20 | T1 16-bit imm8 | coord? |
| draw_website_line | 0x080091d8 | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_website_line | 0x080091e4 | 1a22 | `movs r2, #0x1a` | 26 | T1 16-bit imm8 | coord? |
| draw_website_line | 0x080091f4 | 1e21 | `movs r1, #0x1e` | 30 | T1 16-bit imm8 | coord? |
| draw_website_line | 0x080091fc | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| draw_website_line | 0x08009202 | dc23 | `movs r3, #0xdc` | 220 | T1 16-bit imm8 | coord? |
| draw_website_line | 0x0800920c | 2823 | `movs r3, #0x28` | 40 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009238 | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009252 | 1022 | `movs r2, #0x10` | 16 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009264 | 1421 | `movs r1, #0x14` | 20 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009270 | 2923 | `movs r3, #0x29` | 41 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009276 | 1223 | `movs r3, #0x12` | 18 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009284 | 4ff00a0a | `mov.w sl, #0xa` | 10 | T2 32-bit modified-imm/imm12 | coord? |
| screen_warning_ignore_cancel | 0x08009288 | 4ff0dc0b | `mov.w fp, #0xdc` | 220 | T2 32-bit modified-imm/imm12 | coord? |
| screen_warning_ignore_cancel | 0x080092a0 | 4523 | `movs r3, #0x45` | 69 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x080092a2 | e622 | `movs r2, #0xe6` | 230 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x080092bc | 062d | `cmp r5, #6` | 6 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x080092c0 | 072d | `cmp r5, #7` | 7 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x080092ce | 4b23 | `movs r3, #0x4b` | 75 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x080092d4 | 9623 | `movs r3, #0x96` | 150 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009302 | 6425 | `movs r5, #0x64` | 100 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009304 | 1e24 | `movs r4, #0x1e` | 30 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009306 | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009308 | 40f21318 | `movw r8, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_warning_ignore_cancel | 0x08009334 | 8223 | `movs r3, #0x82` | 130 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009362 | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009372 | 0125 | `movne r5, #1` | 1 | T1 16-bit | coord? |
| screen_warning_ignore_cancel | 0x0800937e | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009388 | 4ff0640a | `mov.w sl, #0x64` | 100 | T2 32-bit modified-imm/imm12 | coord? |
| screen_warning_ignore_cancel | 0x0800938c | 4ff01e03 | `mov.w r3, #0x1e` | 30 | T2 32-bit modified-imm/imm12 | coord? |
| screen_warning_ignore_cancel | 0x08009390 | 40f2131b | `movw fp, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_warning_ignore_cancel | 0x080093be | 8223 | `movs r3, #0x82` | 130 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x080093c8 | 4ff01e03 | `mov.w r3, #0x1e` | 30 | T2 32-bit modified-imm/imm12 | coord? |
| screen_warning_ignore_cancel | 0x08009402 | 0a20 | `movs r0, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x0800940c | 4b23 | `movs r3, #0x4b` | 75 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009412 | 9623 | `movs r3, #0x96` | 150 | T1 16-bit imm8 | coord? |
| screen_warning_ignore_cancel | 0x08009436 | 012d | `cmp r5, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009470 | ff20 | `movs r0, #0xff` | 255 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800947c | ff22 | `movs r2, #0xff` | 255 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800947e | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800948a | 1022 | `movs r2, #0x10` | 16 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009494 | 322c | `cmp r4, #0x32` | 50 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009498 | 102c | `cmp r4, #0x10` | 16 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800949c | 0124 | `movhs r4, #1` | 1 | T1 16-bit | coord? |
| screen_error | 0x080094a4 | 1421 | `movs r1, #0x14` | 20 | T1 16-bit imm8 | coord? |
| screen_error | 0x080094ac | 2923 | `movs r3, #0x29` | 41 | T1 16-bit imm8 | coord? |
| screen_error | 0x080094b2 | 1223 | `movs r3, #0x12` | 18 | T1 16-bit imm8 | coord? |
| screen_error | 0x080094b8 | 4ff0ff09 | `mov.w sb, #0xff` | 255 | T2 32-bit modified-imm/imm12 | coord? |
| screen_error | 0x080094c4 | 4ff00a0a | `mov.w sl, #0xa` | 10 | T2 32-bit modified-imm/imm12 | coord? |
| screen_error | 0x080094c8 | 4ff0dc0b | `mov.w fp, #0xdc` | 220 | T2 32-bit modified-imm/imm12 | coord? |
| screen_error | 0x080094e2 | 4523 | `movs r3, #0x45` | 69 | T1 16-bit imm8 | coord? |
| screen_error | 0x080094e4 | e622 | `movs r2, #0xe6` | 230 | T1 16-bit imm8 | coord? |
| screen_error | 0x080094fe | 4b23 | `movs r3, #0x4b` | 75 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009504 | 9623 | `movs r3, #0x96` | 150 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800951c | 9721 | `movs r1, #0x97` | 151 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800953a | 052c | `cmp r4, #5` | 5 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009542 | a4f10801 | `sub.w r1, r4, #8` | 8 | T2 32-bit modified-imm/imm12 | coord? |
| screen_error | 0x0800954a | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009550 | 40f21313 | `movw r3, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_error | 0x08009558 | dc23 | `movs r3, #0xdc` | 220 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800955e | 1e23 | `movs r3, #0x1e` | 30 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009564 | ff22 | `movs r2, #0xff` | 255 | T1 16-bit imm8 | coord? |
| screen_error | 0x08009582 | 0a20 | `movs r0, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800958a | 0d24 | `movs r4, #0xd` | 13 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800958e | 0124 | `movs r4, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_error | 0x0800959c | 3a31 | `adds r1, #0x3a` | 58 | T1 16-bit imm8 | coord? |
| screen_status_text | 0x080095b0 | 0320 | `movs r0, #3` | 3 | T1 16-bit imm8 | coord? |
| screen_status_text | 0x080095c8 | 4ff0b40a | `mov.w sl, #0xb4` | 180 | T2 32-bit modified-imm/imm12 | coord? |
| screen_status_text | 0x080095cc | f023 | `movs r3, #0xf0` | 240 | T1 16-bit imm8 | SCREEN |
| screen_status_text | 0x080095f0 | c3f17803 | `rsb.w r3, r3, #0x78` | 120 | T2 32-bit modified-imm/imm12 | CENTRE |
| draw_status_with_value | 0x08009628 | 0320 | `movs r0, #3` | 3 | T1 16-bit imm8 | coord? |
| draw_status_with_value | 0x0800965c | c4f17804 | `rsb.w r4, r4, #0x78` | 120 | T2 32-bit modified-imm/imm12 | CENTRE |
| draw_status_with_value | 0x08009666 | b422 | `movs r2, #0xb4` | 180 | T1 16-bit imm8 | coord? |
| draw_status_with_value | 0x080096b2 | c3f17803 | `rsb.w r3, r3, #0x78` | 120 | T2 32-bit modified-imm/imm12 | CENTRE |
| draw_status_with_value | 0x080096ba | b423 | `movs r3, #0xb4` | 180 | T1 16-bit imm8 | coord? |
| draw_status_with_value | 0x080096da | b423 | `movs r3, #0xb4` | 180 | T1 16-bit imm8 | coord? |
| draw_status_with_value | 0x080096ee | c2f17802 | `rsb.w r2, r2, #0x78` | 120 | T2 32-bit modified-imm/imm12 | CENTRE |
| draw_countdown | 0x0800972a | 0521 | `movs r1, #5` | 5 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009766 | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009770 | 2e22 | `movs r2, #0x2e` | 46 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800977e | c422 | `movs r2, #0xc4` | 196 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800979a | 0522 | `movs r2, #5` | 5 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080097c0 | 3221 | `movs r1, #0x32` | 50 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080097da | 0928 | `cmp r0, #9` | 9 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080097e4 | 0a21 | `movs r1, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009800 | c821 | `movs r1, #0xc8` | 200 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800980e | 2923 | `movs r3, #0x29` | 41 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009818 | e723 | `movs r3, #0xe7` | 231 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800981a | 4ff00a0a | `mov.w sl, #0xa` | 10 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009822 | 5a23 | `movs r3, #0x5a` | 90 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800983e | 1023 | `movs r3, #0x10` | 16 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009844 | 9423 | `movs r3, #0x94` | 148 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800984a | 0c23 | `movs r3, #0xc` | 12 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009850 | 0f21 | `movs r1, #0xf` | 15 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009852 | 0623 | `movs r3, #6` | 6 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009854 | ce25 | `movs r5, #0xce` | 206 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800986e | 1e21 | `movs r1, #0x1e` | 30 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009874 | 40f2131b | `movw fp, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_new_firmware | 0x0800987c | 4ff01e08 | `mov.w r8, #0x1e` | 30 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009886 | 4ff0640a | `mov.w sl, #0x64` | 100 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x080098a2 | 8223 | `movs r3, #0x82` | 130 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080098ca | 0123 | `movs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080098d8 | 0123 | `movne r3, #1` | 1 | T1 16-bit | coord? |
| screen_new_firmware | 0x080098dc | 4ff49673 | `mov.w r3, #0x12c` | 300 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x080098f8 | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x0800990e | 4ff06406 | `mov.w r6, #0x64` | 100 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009912 | 40f21318 | `movw r8, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_new_firmware | 0x08009916 | 4ff01e0a | `mov.w sl, #0x1e` | 30 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x0800993e | 8223 | `movs r3, #0x82` | 130 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080099a2 | 3221 | `movs r1, #0x32` | 50 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080099ac | 0c2c | `cmp r4, #0xc` | 12 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080099b0 | 0c24 | `movlo r4, #0xc` | 12 | T1 16-bit | coord? |
| screen_new_firmware | 0x080099b4 | 0220 | `movs r0, #2` | 2 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080099ee | 2f3f | `subs r7, #0x2f` | 47 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x080099f4 | 4ff0010b | `mov.w fp, #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009a0a | 6420 | `movs r0, #0x64` | 100 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009a10 | 0a24 | `movs r4, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009a48 | ce2d | `cmp r5, #0xce` | 206 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009a4c | c4f1ce03 | `rsb.w r3, r4, #0xce` | 206 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009a50 | 052b | `cmp r3, #5` | 5 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009a54 | c824 | `movle r4, #0xc8` | 200 | T1 16-bit | coord? |
| screen_new_firmware | 0x08009a56 | 4ff00c08 | `mov.w r8, #0xc` | 12 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009a60 | 04f11003 | `add.w r3, r4, #0x10` | 16 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009a68 | 4ff0940a | `mov.w sl, #0x94` | 148 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009a6c | c4f1ce03 | `rsb.w r3, r4, #0xce` | 206 | T2 32-bit modified-imm/imm12 | coord? |
| screen_new_firmware | 0x08009a70 | 0621 | `movs r1, #6` | 6 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009a92 | 1021 | `movs r1, #0x10` | 16 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009a94 | cf23 | `movs r3, #0xcf` | 207 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009aa2 | 0623 | `movs r3, #6` | 6 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009ab6 | 013b | `subs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_new_firmware | 0x08009aba | 0133 | `adds r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_percent | 0x08009ae6 | 6429 | `cmp r1, #0x64` | 100 | T1 16-bit imm8 | coord? |
| draw_percent | 0x08009af2 | 6423 | `movhs r3, #0x64` | 100 | T1 16-bit | coord? |
| draw_percent | 0x08009afa | 0521 | `movs r1, #5` | 5 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b20 | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b2a | ff20 | `movs r0, #0xff` | 255 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b36 | ff25 | `movs r5, #0xff` | 255 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b40 | 2922 | `movs r2, #0x29` | 41 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b46 | 4ff00a08 | `mov.w r8, #0xa` | 10 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009b4e | 4ff0dc0a | `mov.w sl, #0xdc` | 220 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009b52 | 1222 | `movs r2, #0x12` | 18 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b6c | 4522 | `movs r2, #0x45` | 69 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b6e | e621 | `movs r1, #0xe6` | 230 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b88 | 4b22 | `movs r2, #0x4b` | 75 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009b92 | 9622 | `movs r2, #0x96` | 150 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009bac | 40f2131b | `movw fp, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_dont_panic_erase | 0x08009bb4 | 4ff0640a | `mov.w sl, #0x64` | 100 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009bb8 | 4ff01e08 | `mov.w r8, #0x1e` | 30 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009bd8 | 8223 | `movs r3, #0x82` | 130 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009c02 | 0123 | `movs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009c12 | 0123 | `movne r3, #1` | 1 | T1 16-bit | coord? |
| screen_dont_panic_erase | 0x08009c16 | 40f22d13 | `movw r3, #0x12d` | 301 | T3 MOVW imm16 | coord? |
| screen_dont_panic_erase | 0x08009c2e | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009c32 | 4ff01e09 | `mov.w sb, #0x1e` | 30 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009c36 | 40f2131b | `movw fp, #0x113` | 275 | T3 MOVW imm16 | coord? |
| screen_dont_panic_erase | 0x08009c3a | 4ff0640a | `mov.w sl, #0x64` | 100 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009c56 | 4ff0ff02 | `mov.w r2, #0xff` | 255 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009c70 | 8223 | `movs r3, #0x82` | 130 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009c78 | 4ff0ff02 | `mov.w r2, #0xff` | 255 | T2 32-bit modified-imm/imm12 | coord? |
| screen_dont_panic_erase | 0x08009cb0 | 6420 | `movs r0, #0x64` | 100 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009cb8 | 013b | `subs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009cbe | 0120 | `movs r0, #1` | 1 | T1 16-bit imm8 | coord? |
| screen_dont_panic_erase | 0x08009cce | 0120 | `movne r0, #1` | 1 | T1 16-bit | coord? |
| main | 0x0800a434 | 0f20 | `movs r0, #0xf` | 15 | T1 16-bit imm8 | coord? |
| main | 0x0800a446 | 7820 | `movs r0, #0x78` | 120 | T1 16-bit imm8 | CENTRE |
| main | 0x0800a450 | 1120 | `movs r0, #0x11` | 17 | T1 16-bit imm8 | coord? |
| main | 0x0800a456 | 7820 | `movs r0, #0x78` | 120 | T1 16-bit imm8 | CENTRE |
| main | 0x0800a45c | c023 | `movs r3, #0xc0` | 192 | T1 16-bit imm8 | coord? |
| main | 0x0800a464 | 3620 | `movs r0, #0x36` | 54 | T1 16-bit imm8 | coord? |
| main | 0x0800a46e | 0523 | `movs r3, #5` | 5 | T1 16-bit imm8 | coord? |
| main | 0x0800a476 | 3a20 | `movs r0, #0x3a` | 58 | T1 16-bit imm8 | coord? |
| main | 0x0800a484 | 2920 | `movs r0, #0x29` | 41 | T1 16-bit imm8 | coord? |
| main | 0x0800a48a | 0a20 | `movs r0, #0xa` | 10 | T1 16-bit imm8 | coord? |
| draw_header_rule | 0x0800bd3e | 0a23 | `movs r3, #0xa` | 10 | T1 16-bit imm8 | coord? |
| draw_header_rule | 0x0800bd44 | 4523 | `movs r3, #0x45` | 69 | T1 16-bit imm8 | coord? |
| draw_header_rule | 0x0800bd4a | dc23 | `movs r3, #0xdc` | 220 | T1 16-bit imm8 | coord? |
| draw_header_rule | 0x0800bd50 | 0123 | `movs r3, #1` | 1 | T1 16-bit imm8 | coord? |
| draw_button | 0x0800bd76 | 0220 | `movs r0, #2` | 2 | T1 16-bit imm8 | coord? |
| draw_button | 0x0800bd88 | 40f21313 | `movw r3, #0x113` | 275 | T3 MOVW imm16 | coord? |
| draw_button | 0x0800bd90 | 1e23 | `movs r3, #0x1e` | 30 | T1 16-bit imm8 | coord? |
| draw_button | 0x0800bd98 | 0f23 | `movs r3, #0xf` | 15 | T1 16-bit imm8 | coord? |
| draw_button | 0x0800bdae | 0823 | `movs r3, #8` | 8 | T1 16-bit imm8 | coord? |
| draw_button | 0x0800bdb8 | 0c27 | `movs r7, #0xc` | 12 | T1 16-bit imm8 | coord? |
| draw_button | 0x0800bdd0 | 40f21713 | `movw r3, #0x117` | 279 | T3 MOVW imm16 | coord? |
| draw_button | 0x0800bddc | 1623 | `movs r3, #0x16` | 22 | T1 16-bit imm8 | coord? |
| text_extent | 0x0800c03c | 15f8014b | `ldrb r4, [r5], #1` | 1 | T2 32-bit modified-imm/imm12 | coord? |
| text_extent | 0x0800c040 | 0a2c | `cmp r4, #0xa` | 10 | T1 16-bit imm8 | coord? |

### N1a. Tung nhom tai khoan

| nhom_lop | tai_khoan | co_dau_vet | co_hanh_dong_hoc | tin_chat | dau_vet_video | phien_02 | tin_chat_moi_nguoi_hd | dau_vet_video_moi_nguoi_hd | ngay_tao |
|---|---|---|---|---|---|---|---|---|---|
| AI20K Level 3-4 | 721 | 487 | 485 | 1585 | 43647 | 1700 | 3.3 | 90.0 | 2026-11-05 |
| AI20K Level 2 | 362 | 17 | 15 | 2 | 338 | 68 | 0.1 | 22.5 | 2026-11-05 |
| 3A | 329 | 108 | 106 | 385 | 1107 | 49 | 3.6 | 10.4 | 2026-09-10 |
| 3B | 328 | 61 | 55 | 77 | 1112 | 66 | 1.4 | 20.2 | 2026-09-10 |
| 2A | 148 | 0 | 0 | 0 | 0 | 0 | nan | nan | 2026-09-10 |
| 2B | 148 | 1 | 0 | 0 | 0 | 0 | nan | nan | 2026-09-10 |
| (không ghi) | 53 | 9 | 9 | 30 | 191 | 16 | 3.3 | 21.2 | 2026-09-12, 2026-09-15, 2026-10-13, 2026-11-17, 2026-11-26, 2026-11-29 |
| labcoach-k3 | 21 | 0 | 0 | 0 | 0 | 0 | nan | nan | 2026-09-10 |
| dev | 5 | 3 | 3 | 134 | 1278 | 40 | 44.7 | 426.0 | 2026-09-10, 2026-09-14 |

### N1b. So chinh doi the nao theo cach loc

| phuong_an | tai_khoan | nguoi_hoat_dong | %_hoat_dong/tai_khoan | tong_tin_chat | tin_chat/nguoi_hd | %_tin_cua_top10 | %_nguoi_hd_co_chat | %_nguoi_hd_co_tin_tu_viet |
|---|---|---|---|---|---|---|---|---|
| F0_khong_loc | 2115.0 | 673.0 | 31.8 | 2213.0 | 3.29 | 23.4 | 44.4 | 40.0 |
| F1_bo_dev_labcoach | 2089.0 | 670.0 | 32.1 | 2079.0 | 3.1 | 21.4 | 44.3 | 39.9 |
| F2_bo_ca_khong_ghi | 2036.0 | 661.0 | 32.5 | 2049.0 | 3.1 | 21.7 | 44.0 | 39.5 |

### N1c. Tai khoan khong co dau vet nao (sau loc F1)

|  | gia_tri |
|---|---|
| tai_khoan_sau_loc | 2089.0 |
| khong_dau_vet | 1406.0 |
| % | 67.3 |

### N2a. So nguoi hoat dong theo dinh nghia va khoang thoi gian

| khoang | A: bat ky dau vet (ke ca chi dang nhap) | B: co hanh dong hoc (mo video/chat/so) | chenh A-B |
|---|---|---|---|
| toan_bo (10/09-30/11) | 683 | 670 | 13 |
| tu_07/10 (02,04,05,06 deu ghi) | 595 | 591 | 4 |
| tu_05/11 (dot AI20K bat dau) | 511 | 507 | 4 |

### N2b. Nguoi chi co tin chat, khong co dau vet o file khac

|  | gia_tri |
|---|---|
| so_nguoi | 75 |
| trong_do_chat_truoc_06/10 (file 04 chua ghi) | 75 |

### N2c. Nguoi hoat dong (B, toan bo) theo dot hoc

| dot | tai_khoan | hoat_dong |
|---|---|---|
| AI20K (Level 2, Level 3-4) | 1083 | 500 |
| K4 (2A,2B,3A,3B) | 953 | 161 |
| khac | 53 | 9 |

### N3a. Ty le xem het theo luat (don vi: cap nguoi x video, bo 6 video khong co do dai)

| luat | cap_xem_het | tren_tong_cap | %_cap | nguoi_xem_het_>=1 | %_tren_nguoi_co_mo_video |
|---|---|---|---|---|---|
| R1: co su kien video_ended | 1981.0 | 4951.0 | 40.0 | 212.0 | 35.9 |
| R2: phan da xem (gop doan trung) >= 90% | 2033.0 | 4951.0 | 41.1 | 197.0 | 33.3 |
| R2b: phan da xem (gop doan trung) >= 80% | 2096.0 | 4951.0 | 42.3 | 209.0 | 35.4 |
| R2c: phan da xem (gop doan trung) >= 95% | 1956.0 | 4951.0 | 39.5 | 192.0 | 32.5 |
| R3: cong thang cac doan >= 90% (khong gop trung) | 2091.0 | 4951.0 | 42.2 | 203.0 | 34.3 |

### N3b. Neu don vi la moi lan mo video

|  | so_lan_mo | R1 ended: % | R2 >=90%: % | lan_mo_khong_phat_giay_nao: % |
|---|---|---|---|---|
| 0 | 9679.0 | 23.0 | 22.2 | 59.9 |

### N3c. Cac ca luat R1 va R2 noi khac nhau

|  | gia_tri |
|---|---|
| co ended nhung xem < 50% | 63 |
|   trong do co tua toi >= 90% do dai | 28 |
| co ended nhung xem < 90% | 100 |
| xem >= 90% nhung khong co ended | 152 |
| cong thang > 100% do dai (xem lai) | 947 |
| cap co mo video nhung khong phat giay nao | 2006 |

### N3d. So cap nguoi x video da xem toi moc % do dai (R2, gop doan trung)

| %_do_dai | so_cap_da_xem_toi_moc |
|---|---|
| 0 | 4951 |
| 10 | 2627 |
| 20 | 2488 |
| 30 | 2404 |
| 40 | 2333 |
| 50 | 2258 |
| 60 | 2197 |
| 70 | 2145 |
| 80 | 2096 |
| 90 | 2033 |
| 100 | 1852 |

### N4. Nguoi dung So hieu bai: tu so x mau so

| dinh_nghia | so_nguoi | %/tong_tai_khoan_sau_loc (2089) | %/nguoi_hoat_dong_toan_bo (670) | %/nguoi_hoat_dong_tu_17/11 (310) |
|---|---|---|---|---|
| U1: mo tab so | 115.0 | 5.5 | 17.2 | 37.1 |
| U2: viet >=1 y (co ban viet hoac duoc nhan xet) | 26.0 | 1.2 | 3.9 | 8.4 |
| U3: viet lai sau nhan xet (nho nhan xet >=2 lan) | 17.0 | 0.8 | 2.5 | 5.5 |

### N5a. Ti le quay lai, mau so = 670 nguoi hoat dong

| dinh_nghia | so_nguoi | %/nguoi_hoat_dong |
|---|---|---|
| Q1: >= 2 phien (session_started, file 02) | 330.0 | 49.3 |
| Q2: >= 2 ngay khac nhau co hanh dong hoc | 398.0 | 59.4 |

### N5b. Lech giua dem phien va dem ngay

|  | gia_tri |
|---|---|
| <=1 phien nhung >=2 ngay hoc | 94.0 |
| >=2 phien nhung chi 1 ngay hoc | 26.0 |
| 0 phien (khong co trong file 02) | 94.0 |
| median phien / nguoi | 1.0 |
| median ngay hoc / nguoi | 2.0 |

### N5c. Retention theo tuan, dot AI20K (500 nguoi co hanh dong hoc). Tuan 0 = 7 ngay tu hanh dong hoc dau tien; mau so chi gom nguoi du thoi gian quan sat

| tuan_thu | mau_so_du_thoi_gian | quay_lai | % |
|---|---|---|---|
| 0 | 445.0 | 445.0 | 100.0 |
| 1 | 431.0 | 159.0 | 36.9 |
| 2 | 314.0 | 112.0 | 35.7 |

# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu 300 tin ([mau_300_model.csv](mau_300_model.csv)), gắn bằng prompt v1 ([prompt.md](prompt.md)), kết quả ở [labels.csv](labels.csv). Đây là nhãn của model, chưa đối chiếu với nhãn chốt, nên đọc như ước lượng thô cho tới khi có độ khớp ở bảng trên.

**Bộ A (mức chủ động)**

| Nhãn | Số tin | % |
|---|---:|---:|
| `bam_nut` | 93 | 31,0 |
| `tu_hoi` | 85 | 28,3 |
| `hoi_sau` | 38 | 12,7 |
| `coc_loc` | 25 | 8,3 |
| `dap_ngan` | 25 | 8,3 |
| `ngoai_bai` | 24 | 8,0 |
| `neu_y_rieng` | 10 | 3,3 |

Trong 93 tin `bam_nut`, 70 tin có tiền tố của nút (khớp tỷ lệ 23,3% của mẫu ở Chặng 2) và 23 tin chép nguyên câu gợi ý trên slide hoặc lời bạn học AI (luật 10). Nếu chỉ đếm theo tiền tố, số tin tự viết bị tính dư khoảng 8 điểm phần trăm.

**Bộ B (người học cần gì)**

| Nhãn | Số tin | % |
|---|---:|---:|
| `hieu_kien_thuc` | 135 | 45,0 |
| `lam_bai` | 43 | 14,3 |
| `thao_luan_ban_hoc` | 29 | 9,7 |
| `tro_chuyen_ngoai_le` | 27 | 9,0 |
| `lam_ro_tra_loi` | 21 | 7,0 |
| `tom_tat_dinh_huong` | 19 | 6,3 |
| `ve_chinh_AI` | 14 | 4,7 |
| `khong_ro` | 12 | 4,0 |

Hai mức cao nhất của bộ A (`hoi_sau` và `neu_y_rieng`) cộng lại là 48 tin, tức 16%. Gần một phần năm số tin (`coc_loc` cộng `ngoai_bai`, 49 tin, 16,3%) không phục vụ việc học.

## Đọc kết quả (Bước 7)

Biểu đồ cho phần Trợ giảng AI của dashboard: [B4_nhan_A.png](../dashboard/parts/B4_nhan_A.png), vẽ bằng [analysis/nhan_ket_qua.py](../analysis/nhan_ket_qua.py), số ở [analysis/out/nhan_ket_qua_output.md](../analysis/out/nhan_ket_qua_output.md).

Giả thuyết 1 ở Chặng 2 ("tự hỏi AI thì xem hết video nhiều hơn") giờ kiểm lại được theo mức chủ động, thay vì chỉ "có hỏi hay không". Lấy 145 người có tin trong mẫu 300, xếp mỗi người theo mức cao nhất trong các tin của họ, rồi tính tỷ lệ xem hết trên các cặp người × video đã phát:

| Mức cao nhất của người đó | Số người | Cặp đã phát được xem hết |
|---|---:|---:|
| Có tin `hoi_sau` hoặc `neu_y_rieng` (mức 3, 4) | 35 | 73,8% (336/455) |
| Cao nhất là `tu_hoi` (mức 2) | 45 | 73,9% (238/322) |
| Chỉ có tin mức 0, 1 | 65 | 86,4% (534/618) |

Hỏi sâu hơn không đi kèm xem hết nhiều hơn. Nhóm chỉ có tin mức thấp lại xem hết nhiều nhất, có thể vì phần lớn tin của họ là `bam_nut`: người bôi đen slide để hỏi là người đang ngồi xem bài. Như vậy giả thuyết 1 đúng chiều ở mức "có hỏi hay không", nhưng mức chủ động khi hỏi không giải thích được tỷ lệ xem hết. Hai giới hạn: mỗi người chỉ có 1 tới vài tin trong mẫu nên mức của họ là ước lượng thô, và nhãn model chưa được đối chiếu với nhãn chốt.

Giả thuyết 2 (Sổ hiểu bài) và giả thuyết 3 (thời điểm hỏi) không cần nhãn, đã kiểm ở Chặng 2.

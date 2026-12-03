# Độ khớp nhãn A

| So sánh | Số khớp | Tỷ lệ |
|---|---:|---:|
| Bảo và Quân gắn độc lập, trước khi phân xử | 19/30 | 63,3% |
| Codex v1 trên toàn phiếu | 24/30 | 80,0% |
| Codex v1 trên 15 tin đầu dùng để chỉnh prompt | 15/15 | 100,0% |
| Codex v1 trên 15 tin cuối | 9/15 | 60,0% |
| Codex v2 trên cùng 15 tin cuối | 9/15 | 60,0% |

Quân chốt bộ đáp án sau khi duyệt 11 đề xuất phân xử của Codex. Hai lượt đánh giá dùng hai phiên GPT-6 (Codex) mới, chỉ nhận prompt, tin và ngữ cảnh. Nhãn tay, lý do phân xử và kết quả lượt trước đều được giữ ngoài đầu vào. Phiếu tay chỉ có đáp án bộ A. [Dự đoán theo mã tin](danh-gia-30.csv)

V1 khớp cả 15 tin đầu. Bản v2 làm rõ hai trường hợp trong nửa này (T00288 và T01432). Trên 15 tin giữ lại, số câu khớp giữ nguyên (9/15 ở v1, 9/15 ở v2). Mỗi tin tương ứng 6,7 điểm phần trăm. Đây là kết quả của một lượt chạy mỗi phiên bản. Codex cũng từng hỗ trợ phân xử phiếu, nên mức khớp 80% cần được đọc cùng mức đồng thuận ban đầu của hai người.

## Bảng nhầm lẫn của v1 trên 30 tin

Hàng là nhãn chốt, cột là dự đoán.

| Nhãn | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---:|---:|---:|---:|---:|---:|---:|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 1 | 1 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 3 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 7 | 1 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Ba trường hợp v1 gắn sai

| Mã tin | Nhãn chốt | V1 | Vì sao hai nhãn khác nhau |
|---|---|---|---|
| T01301 | tu_hoi | hoi_sau | Người học xác định phần PDF cần giải thích. Model nhận ra liên hệ với tin trước nhưng coi việc thu hẹp phạm vi là hỏi sâu. |
| T00350 | ngoai_bai | hoi_sau | Model nhận ra câu hỏi nối tiếp. Lượt trước là một yêu cầu thử điều khiển hệ thống, nên cả chuỗi thuộc mục đích ngoài bài. |
| T01544 | bam_nut | tu_hoi | Đọc riêng thì giống câu hỏi kiến thức tự viết. Nhóm tìm được câu trùng trong T00801 và áp dụng luật 10. Đầu vào của model thiếu danh sách câu gợi ý để đối chiếu. |

Ba câu nghi chép T01544, T01075 và T01068 chiếm một nửa trong sáu lỗi của v1. Khi dùng nhãn để đo mức chủ động, đây là nguồn đếm dư câu tự hỏi cần lưu ý.

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu 300 tin ([mau_300_model.csv](mau_300_model.csv)), gắn bằng prompt v1 ([prompt.md](prompt.md)), kết quả ở [labels.csv](labels.csv). Mẫu 300 tin do Claude Opus 5.5 gắn ở lượt trước. Phép đo 30 tin phía trên dùng Codex, nên chưa cho biết độ chính xác của Claude trên mẫu 300.

**Bộ A (mức chủ động)**

| Nhãn          | Số tin |    % |
| ------------- | -----: | ---: |
| `bam_nut`     |     93 | 31,0 |
| `tu_hoi`      |     85 | 28,3 |
| `hoi_sau`     |     38 | 12,7 |
| `coc_loc`     |     25 |  8,3 |
| `dap_ngan`    |     25 |  8,3 |
| `ngoai_bai`   |     24 |  8,0 |
| `neu_y_rieng` |     10 |  3,3 |

Trong 93 tin `bam_nut`, 70 tin có tiền tố của nút (khớp tỷ lệ 23,3% của mẫu ở Chặng 2) và 23 tin chép nguyên câu gợi ý trên slide hoặc lời bạn học AI (luật 10). Nếu chỉ đếm theo tiền tố, số tin tự viết bị tính dư khoảng 8 điểm phần trăm.

**Bộ B (người học cần gì)**

| Nhãn                  | Số tin |    % |
| --------------------- | -----: | ---: |
| `hieu_kien_thuc`      |    135 | 45,0 |
| `lam_bai`             |     43 | 14,3 |
| `thao_luan_ban_hoc`   |     29 |  9,7 |
| `tro_chuyen_ngoai_le` |     27 |  9,0 |
| `lam_ro_tra_loi`      |     21 |  7,0 |
| `tom_tat_dinh_huong`  |     19 |  6,3 |
| `ve_chinh_AI`         |     14 |  4,7 |
| `khong_ro`            |     12 |  4,0 |

Hai mức cao nhất của bộ A (`hoi_sau` và `neu_y_rieng`) cộng lại là 48 tin, tức 16%. Gần một phần năm số tin (`coc_loc` cộng `ngoai_bai`, 49 tin, 16,3%) không phục vụ việc học.

## Đọc kết quả (Bước 7)

Biểu đồ cho phần Trợ giảng AI của dashboard: [B4_nhan_A.png](../dashboard/parts/B4_nhan_A.png), vẽ bằng [analysis/nhan_ket_qua.py](../analysis/nhan_ket_qua.py), số ở [analysis/out/nhan_ket_qua_output.md](../analysis/out/nhan_ket_qua_output.md).

Giả thuyết 1 ở Chặng 2 ("tự hỏi AI thì xem hết video nhiều hơn") giờ kiểm lại được theo mức chủ động, thay vì chỉ "có hỏi hay không". Lấy 145 người có tin trong mẫu 300, xếp mỗi người theo mức cao nhất trong các tin của họ, rồi tính tỷ lệ xem hết trên các cặp người × video đã phát:

| Mức cao nhất của người đó                      | Số người | Cặp đã phát được xem hết |
| ---------------------------------------------- | -------: | -----------------------: |
| Có tin `hoi_sau` hoặc `neu_y_rieng` (mức 3, 4) |       35 |          73,8% (336/455) |
| Cao nhất là `tu_hoi` (mức 2)                   |       45 |          73,9% (238/322) |
| Chỉ có tin mức 0, 1                            |       65 |          86,4% (534/618) |

Hỏi sâu hơn không đi kèm xem hết nhiều hơn. Nhóm chỉ có tin mức thấp lại xem hết nhiều nhất, có thể vì phần lớn tin của họ là `bam_nut`: người bôi đen slide để hỏi là người đang ngồi xem bài. Như vậy giả thuyết 1 đúng chiều ở mức "có hỏi hay không", nhưng mức chủ động khi hỏi không giải thích được tỷ lệ xem hết. Hai giới hạn: mỗi người chỉ có 1 tới vài tin trong mẫu nên mức của họ là ước lượng thô, và độ chính xác của model gắn mẫu 300 chưa được đo trực tiếp.

Giả thuyết 2 (Sổ hiểu bài) và giả thuyết 3 (thời điểm hỏi) không cần nhãn, đã kiểm ở Chặng 2.

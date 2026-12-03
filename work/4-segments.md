# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

> Bản đề xuất, nhóm cần chốt. Code: [analysis/phan_nhom.py](analysis/phan_nhom.py), số liệu đầy đủ: [analysis/out/phan_nhom_output.md](analysis/out/phan_nhom_output.md).

Người hoạt động là 670 người có ít nhất một hành động học sau khi bỏ nhóm `dev` và `labcoach-k3` (luật N1, N2 ở Chặng 2). Nhóm chia theo hai trục:

- **Độ đều đặn:** số ngày có hành động học (mở video, gửi tin, mở hoặc viết sổ).
- **Mức chủ động với AI:** số tin tự viết có nội dung. Tin tự viết là tin `kieu` khác `reply`, không có tiền tố của nút, không chép nguyên một câu gợi ý trên slide, và dài từ 3 chữ trở lên. Tin chép câu gợi ý được nhận bằng cách so với 178 câu gợi ý lấy từ chính các tin bấm nút; cách này bắt được 132 tin. Trên mẫu 300 tin, nó khớp 17 trong 23 tin model ghi là "nghi chép" và chỉ nhận nhầm 1 tin.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | Dưới 3 ngày có hành động học | 393 | 58,7 |
| Học đều | Từ 3 ngày trở lên, dưới 5 tin tự viết | 234 | 34,9 |
| Học chủ động (pro user) | Từ 3 ngày trở lên và từ 5 tin tự viết trở lên | 43 | 6,4 |

Độ nhạy của ngưỡng: đổi ngưỡng ngày từ 2 đến 4 và ngưỡng tin từ 3 đến 10 thì nhóm Học chủ động dao động từ 14 người (2,1%) tới 78 người (11,6%). Ở mọi ngưỡng đã thử, đây vẫn là nhóm nhỏ nhất.

Theo đợt: Ghé qua có 140 người K4 và 244 người AI20K (9 người thuộc nhóm khác); Học đều có 15 K4 và 219 AI20K; Học chủ động có 6 K4 và 37 AI20K. K4 rơi chủ yếu vào Ghé qua vì đợt này dùng app ít ngày hơn.

Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: cả 43 người thuộc nhóm lớp người học (37 người AI20K Level 3-4, 4 người 3A, 2 người 3B), không ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`. Với 12 ứng viên đầu bảng, script đếm thêm số tin tự gõ dưới 3 chữ và số tin dò hệ thống. HV125A29 (3A) có 9 trong 24 tin dưới 3 chữ và 3 tin dò hệ thống, nên dễ là người "nhắn nhiều" hơn là học sâu; không nên chọn làm pro user để đọc.

## So sánh ba tính năng giữa các nhóm

Các chỉ số dưới đây không dùng để chia nhóm, để tránh lỗi vòng lặp. Cột Sổ hiểu bài chỉ tính người còn hoạt động từ 17/11, ngày sổ ra mắt.

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua | Trung bình 0,3 video xem hết mỗi người (trung vị 0); 9,9% số cặp người × video đã mở được xem hết | 0,1 tin bấm nút mỗi người; 5,9% có trả lời bạn học AI | 89 người hoạt động từ 17/11: 39,3% mở sổ, 7,9% viết ít nhất 1 ý |
| Học đều | Trung bình 6,2 (trung vị 1); 49,6% số video đã mở được xem hết | 1,8 tin bấm nút; 8,1% có trả lời bạn học AI | 186 người: 34,9% mở sổ, 7,0% viết |
| Học chủ động | Trung bình 10,6 (trung vị 5); 56,0% số video đã mở được xem hết | 4,2 tin bấm nút; 51,2% có trả lời bạn học AI (trung bình 2,5 lần) | 35 người: 42,9% mở sổ, 17,1% viết |

Đọc nhanh: nhóm Học chủ động khác hẳn hai nhóm kia ở việc trả lời bạn học AI (51,2% so với 5,9% và 8,1%), dù trả lời không nằm trong định nghĩa nhóm. Tỷ lệ xem hết video chỉ chênh ít giữa Học đều và Học chủ động (49,6% và 56,0%). Sổ hiểu bài thấp ở mọi nhóm: kể cả nhóm chủ động nhất cũng chỉ 6 trong 35 người viết.

### Ứng viên pro user để đọc (đề xuất)

Lấy từ nhóm Học chủ động, xếp theo số tin tự viết rồi số ngày. Bốn người dưới đây được chọn cho khác kiểu nhau:

| Mã | Nhóm lớp | Ngày | Tin tự viết | Trả lời bạn học AI | Video mở / xem hết | Sổ (mở / viết) | Vì sao chọn | Người đọc (đề xuất) |
|---|---|---:|---:|---:|---|---|---|---|
| HVFE6ABE | AI20K Level 3-4 | 15 | 18 | 4 | 57 / 53 | 17 / 19 | Dùng đủ cả ba tính năng | Bảo |
| HV2F457E | AI20K Level 3-4 | 15 | 41 | 2 | 17 / 4 | 2 / 0 | Nhắn nhiều nhất nhưng ít xem hết video: kiểm "sâu thật hay chỉ nhắn nhiều" | Bảo |
| HV949369 | AI20K Level 3-4 | 7 | 22 | 6 | 25 / 23 | 2 / 0 | Hỏi ở 17 video khác nhau, xem hết gần hết | Bạn cùng nhóm |
| HV8303D9 | 3B | 6 | 23 | 1 | 18 / 5 | 0 / 0 | Đại diện đợt K4 (trước khi có sổ) | Bạn cùng nhóm |

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## So với số đông

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1.
2.

**Đề xuất cho sản phẩm:**

**Sự kiện còn thiếu:**

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ):

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| | | |
| | | |
| | | |

**Một đề xuất cho đội sản phẩm:**

**Một điều tracking còn thiếu:**

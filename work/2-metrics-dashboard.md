# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)

Code: [analysis/common.py](analysis/common.py) (luật lọc), [analysis/nga_re.py](analysis/nga_re.py) (số). Toàn bộ bảng số ở [analysis/out/nga_re_output.md](analysis/out/nga_re_output.md).

"Hành động học" trong cả bài nghĩa là mở video (04, `video_opened`), gửi tin cho AI (05), hoặc thao tác/viết trong Sổ hiểu bài (07, 08). File 06 không tính vì lời bạn học AI tự hiện ra khi video chạy, người học không làm gì.

Từng nhóm trong `01_learners.csv`, cột `nhom_lop`:

| Nhóm | Tài khoản | Có hành động học | Tin chat / người hoạt động | Dấu vết video / người hoạt động | Ngày tạo | Quyết định |
|---|---:|---:|---:|---:|---|---|
| AI20K Level 3-4 | 721 | 485 | 3,3 | 90,0 | 05/11 | Giữ |
| AI20K Level 2 | 362 | 15 | 0,1 | 22,5 | 05/11 | Giữ |
| 3A | 329 | 106 | 3,6 | 10,4 | 10/09 | Giữ |
| 3B | 328 | 55 | 1,4 | 20,2 | 10/09 | Giữ |
| 2A | 148 | 0 | | | 10/09 | Giữ |
| 2B | 148 | 0 | | | 10/09 | Giữ |
| (không ghi) | 53 | 9 | 3,3 | 21,2 | rải rác 6 ngày | Giữ (xem N1) |
| labcoach-k3 | 21 | 0 | | | 10/09 | Bỏ |
| dev | 5 | 3 | 44,7 | 426,0 | 10/09, 14/09 | Bỏ |

Lý do lọc:

- `dev` là tên nhóm kỹ thuật, không phải lớp học. Ba tài khoản hoạt động của nhóm này nhắn trung bình 44,7 tin mỗi người, gấp khoảng 13 lần nhóm Level 3-4 (3,3), và có 426 dấu vết video mỗi người, gần gấp 5 lần (90). Một tài khoản hoạt động 33 ngày khác nhau, từ 16/09 tới 26/11, trải qua cả hai đợt học.
- `labcoach-k3` là tài khoản coach, không có dấu vết nào. Bỏ nhóm này không đổi số người hoạt động nhưng làm mẫu số "tổng tài khoản" đúng hơn.
- Các câu cố phá AI (đòi xem system prompt, "bỏ qua mọi hướng dẫn") đến từ ít nhất 8 tài khoản trong lớp 3A, 3B và Level 3-4. Mình giữ các tài khoản này: chúng thuộc lớp học thật, số tin không bất thường, và đây là hành vi của người học. Ở Chặng 3, các tin đó gắn nhãn `ngoai_bai`.

Sau lọc còn 2.089 tài khoản. 1.406 tài khoản (67,3%) không có dấu vết nào. Lớp 2A, 2B gần như không hoạt động (0 trên 296), Level 2 có 15 trên 362. Vì vậy mọi tỷ lệ trong bài chia cho người hoạt động, không chia cho tổng tài khoản.

Các số chính đổi theo cách lọc:

| Cách lọc | Tài khoản | Người hoạt động | Tổng tin chat | Tin / người hoạt động | % tin của top 10 người |
|---|---:|---:|---:|---:|---:|
| F0: không lọc | 2.115 | 673 | 2.213 | 3,29 | 23,4 |
| F1: bỏ dev, labcoach-k3 (chọn) | 2.089 | 670 | 2.079 | 3,10 | 21,4 |
| F2: bỏ thêm (không ghi) | 2.036 | 661 | 2.049 | 3,10 | 21,7 |

Lọc `dev` chỉ bỏ 3 người nhưng bỏ 134 tin chat (6% tổng tin) và 1.278 dấu vết video. Hai trong mười tài khoản nhắn nhiều nhất toàn hệ thống là tài khoản `dev` (đứng thứ 1 và thứ 4).

## Năm ngã rẽ (Bước 3)

Các phương án "chọn" dưới đây là đề xuất, nhóm cần đọc lại và chốt.

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` và `labcoach-k3`, giữ `(không ghi)` | 2.089 tài khoản, 670 người hoạt động, 3,10 tin/người | Không lọc; hoặc bỏ thêm `(không ghi)` | Không lọc: 2.115 tài khoản, 673 người, 3,29 tin/người. Bỏ thêm: 2.036 tài khoản, 661 người | `dev` dùng gấp 5 đến 13 lần người học. `(không ghi)` chỉ có 9 người hoạt động, mức dùng giống người học (3,3 tin/người), hỏi về nội dung bài và đáp án, nên giữ. Tài khoản tạo lẻ từng ngày có thể là người vào lớp muộn |
| N2 | Ai là người hoạt động, trong khoảng nào | Có ít nhất một hành động học, tính trên toàn bộ thời gian. Riêng tỷ lệ có dùng file 04 thì mẫu số chỉ tính từ 07/10 | 670 người (toàn bộ); 591 người (từ 07/10) | Có bất kỳ dấu vết nào, kể cả chỉ đăng nhập | 683 người (toàn bộ); 595 người (từ 07/10) | 13 người chỉ đăng nhập rồi thôi, chưa học gì. Có 75 người chỉ có tin chat mà không có dấu vết nào khác, và cả 75 đều chat trước 06/10, khi file video chưa ghi. Họ không phải "chỉ chat không xem video" mà do log thiếu. Vì vậy tỷ lệ nào lấy tử số từ file 04 thì mẫu số phải cắt từ 07/10 |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Một lượt = một cặp người × video. Xem hết = phần đã phát, gộp đoạn trùng, đạt ít nhất 90% độ dài (bỏ 6 video không có độ dài) | 41,1% cặp (2.033 / 4.951). 197 người xem hết ít nhất 1 video | (a) Có sự kiện `video_ended`. (b) Đơn vị là mỗi lần mở video. (c) Cộng thẳng các đoạn, không gộp trùng | (a) 40,0% cặp (1.981). (b) 22,2% trên 9.679 lần mở. (c) 42,2% cặp, và 947 cặp ra quá 100% độ dài | `video_ended` nói sai ở hai chiều: 63 cặp có `ended` mà mới xem dưới 50% (28 cặp trong đó tua tới gần cuối), 152 cặp xem đủ 90% mà không có `ended`. Đếm theo lần mở thì mỗi lần mở lại để xem tiếp bị tính là một lượt "chưa xem hết", và 59,9% lần mở không phát giây nào. Ngưỡng ít ảnh hưởng: 80% ra 42,3%, 95% ra 39,5% |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Đã viết ít nhất một ý (có bản viết trong 07 hoặc sự kiện `so_hieu_bai_reviewed`), chia cho người hoạt động từ 17/11 | 8,7% (27 / 310) | (a) Chỉ cần mở tab sổ. (b) Mẫu số là tổng tài khoản hoặc người hoạt động toàn bộ | (a) 37,1% (115 / 310). (b) Viết ≥1 ý: 1,3% trên 2.089 tài khoản; 4,0% trên 670 người hoạt động | Mở tab chưa phải dùng: 88 trong 115 người mở sổ chưa viết ý nào. Sổ ra mắt 17/11, nên chia cho người chưa từng có cơ hội thấy nó là không công bằng với tính năng mới. Viết lại sau nhận xét (nhờ nhận xét ≥2 lần): 17 người, 5,5% |
| N5 | Thế nào là quay lại | Đếm số ngày khác nhau có hành động học. Quay lại = có ít nhất 2 ngày | 59,4% (398 / 670) | Đếm số phiên `session_started` trong file 02. Quay lại = ít nhất 2 phiên | 49,3% (330 / 670) | Số phiên thiếu dữ liệu: 94 người hoạt động không có phiên nào trong file 02 (92 thuộc đợt K4, 75 người chỉ hoạt động trước 25/09, khi file 02 chưa ghi). 94 người có tối đa 1 phiên nhưng học ít nhất 2 ngày, khớp với việc mở app một lần rồi để tab. Trung vị: 1 phiên nhưng 2 ngày học mỗi người |

Retention theo tuần cho đợt AI20K (dùng định nghĩa N5): tuần 0 là 7 ngày tính từ hành động học đầu tiên. Mẫu số chỉ gồm người đã đủ thời gian quan sát trước khi data dừng ngày 30/11.

| Tuần | Mẫu số đủ thời gian | Có hành động học trong tuần | % |
|---:|---:|---:|---:|
| 1 | 431 | 159 | 36,9 |
| 2 | 314 | 112 | 35,7 |

Nếu không cắt mẫu số theo thời gian quan sát, tuần 3 chỉ còn 9,8%. Con số đó sai, vì phần lớn người học bắt đầu sau 09/11 nên chưa thể có tuần 3.

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
Ảnh từng biểu đồ ở `dashboard/parts/`, vẽ bằng [analysis/dashboard_b.py](analysis/dashboard_b.py). Bản nháp, nhóm xem lại rồi ghép vào ảnh dashboard chung.

- **Video:** [B1_video_bo_do.png](dashboard/parts/B1_video_bo_do.png). Đường bỏ dở: ở mỗi mốc % độ dài video, bao nhiêu % cặp người × video còn xem tới đó (theo phần đã xem sau khi gộp đoạn trùng). Tính trên 2.945 cặp có phát ít nhất 1 giây; 2.006 cặp mở mà không phát giây nào được ghi chú riêng trên hình.
- **Trợ giảng AI:** [B2_ai_vi_tri.png](dashboard/parts/B2_ai_vi_tri.png). Mỗi chấm là một tin, trục ngang là phút trong video lúc hỏi, trục dọc là ngày học. Có 1.340 tin ghi được vị trí: 865 tin tự viết và 475 tin bấm nút, tô hai màu.
- **Sổ hiểu bài:** [B3_so_hieu_bai.png](dashboard/parts/B3_so_hieu_bai.png). Số người mỗi ngày mở sổ, ôn lại và viết lại, từ 17/11. Cả giai đoạn có 115 người mở sổ và 25 người ôn lại.

### C. Phân nhóm người dùng (điền ở Chặng 4)

Bản đề xuất, chi tiết ở [4-segments.md](4-segments.md). Trên 670 người hoạt động: Ghé qua (dưới 3 ngày) 393 người, 58,7%; Học đều (từ 3 ngày, dưới 5 tin tự viết) 234 người, 34,9%; Học chủ động (từ 3 ngày và từ 5 tin tự viết) 43 người, 6,4%. Ba nhóm khác nhau rõ nhất ở việc trả lời bạn học AI: 5,9%, 8,1% và 51,2% số người có ít nhất một lần trả lời.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?

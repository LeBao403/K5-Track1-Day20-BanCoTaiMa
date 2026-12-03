# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

> Từ lần dùng thử của Bảo ngày 3/12/2026 trên máy tính (Ngày 12 · AI SDLC và coding agent, phần "Hai giờ và một bug", video 4:35). Quân bổ sung từ lần dùng thử của mình.

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, app tự mở lại đúng bài đang học dở ("Đã khôi phục phiên học") | 02 `logged_in`, `session_started`, `view_opened` với `man_hinh = classroom`; 04 `video_opened` | `thiet_bi`, `man_hinh`, `mo_tu_giay` (lần này từ 0:05) | Nói được người học vào app và vào bài nào. Không nói được người học tự chọn bài hay app tự mở lại bài cũ: cả hai đều ra cùng một dòng `video_opened` |
| Xem video hơn 3 phút (từ 0:05 tới 3:53) | 04 `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab` | Nói được đoạn nào đã phát. Không nói được người học có nhìn màn hình không. Khi bấm vào khung chat hay bấm "Hỏi tutor", app tự dừng video, nên `ly_do_ghi = pause` có thể là app dừng chứ không phải người học bấm dừng |
| Câu hỏi bật lên giữa video: chọn 1 trong 4 cách tránh bug | Không có dòng nào | (chỉ có `tua_qua_cau_hoi` ở `video_seeked` nếu tua qua) | Lần này câu hỏi hiện như một câu hỏi mở, video nói "cuối buổi mình sẽ quay lại" rồi chạy tiếp, không có nút chọn. Data không ghi câu hỏi đã hiện, cũng không ghi người học có nghĩ tới nó không |
| Bạn học AI lên tiếng (Ducky hỏi về CI, Snoop đáp; Cụt hỏi cả lớp) | 06 một dòng mỗi lời AI | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Nói được AI đã nói gì, ở giây nào. Không nói được người học có đọc lời đó không |
| Trả lời Cụt bằng ý của mình, có lý do | 05 `kieu = reply`, `kenh = video_discussion_reply` | `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet` | Nói được người học có đáp lại bạn học AI và đáp gì. Muốn biết câu đáp sâu hay chỉ "không biết" thì phải gắn nhãn (Chặng 3) |
| Hỏi Snoop về mutation score (gõ `@Snoop`) | 05 `kieu = question` hoặc `mention`, `agent_duoc_goi = Trợ giảng Snoop` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | Nói được câu hỏi, câu trả lời và độ trễ. Không nói được câu trả lời có giúp hiểu không. Snoop gắn kèm các nút mốc giây trong bài ("Phần 4 · 01:24"); bấm các nút đó không có sự kiện nào trong data |
| Bôi đen tiêu đề slide, bấm "Hỏi tutor" | 05, `cau_hoc_vien_viet` bắt đầu bằng "giải thích giúp mình đoạn này trong bài giảng:" | `cau_hoc_vien_viet` | Nói được đây là tin do nút sinh ra, không phải người học tự viết. Trên app, câu tự điền hiện kèm `@Snoop` ở đầu. Trong bản xuất 30/11 không có tin nào bắt đầu bằng `@`, nhưng nếu bản xuất sau giữ chữ đó thì luật nhận theo tiền tố sẽ trượt. Nút "Ghi vào sổ" hiện cạnh "Hỏi tutor" không có sự kiện nào |
| Mở tab Sổ hiểu bài | 08 `so_hieu_bai_opened` | `module`, `so_y_cua_phan` (3), `so_y_da_viet` (0) | Nói được người học có mở sổ và lúc đó đã viết mấy ý |
| Viết lại ý "Hai loại thành phần của harness", nhờ Snoop nhận xét (được "Hiểu tốt") | 07 một dòng; 08 `so_hieu_bai_reviewed` | `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `lan_nho_nhan_xet` | Nói được người học tự viết và Snoop đã nhận xét. Không có cột riêng cho mức "Hiểu tốt", phải đọc trong `snoop_nhan_xet`. Bản nháp tự lưu ("Đã lưu nháp"), câu hỏi nhanh "Nhận xét này có giúp bạn hiểu rõ hơn không?" và nút "Thử một câu tình huống về ý này" đều không có trong data |

Tính năng thấy trên app mà data 30/11 không có: câu hỏi nhanh sau nhận xét của sổ (có giúp không), câu tình huống trong sổ, nút "Ghi vào sổ" khi bôi đen, nút mốc giây trong câu trả lời của Snoop, chuỗi ngày học, ghi chú tự do trong sổ. Câu hỏi nhanh "có giúp không" chính là tín hiệu gần nhất với việc người học hiểu bài; nếu được ghi lại, nó có thể thành một metric outcome.

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.jpg)

Câu hỏi đã gửi: "mutation score là gì, và vì sao nó cho biết test có bắt lỗi thật tốt hơn coverage?" (đoạn đầu câu trả lời bị cuộn khỏi ảnh; ảnh nhận xét của sổ: [img/so-hieu-bai-1.jpg](img/so-hieu-bai-1.jpg))

Câu trả lời đó có giúp bạn hiểu không, vì sao: Có. Snoop định nghĩa trong một câu, rồi giải thích bằng chính ví dụ của bài (test chỉ thử ngày xa biên thì đổi dấu cũng không ai biết), nên thấy ngay vì sao coverage cao vẫn có thể vô nghĩa. Snoop còn chỉ tới đúng mốc giảng (Phần 4, 01:24) để nghe kỹ hơn. Điểm trừ: câu trả lời trả lời trước nội dung của Phần 4, lúc mình mới xem tới Phần 1.

## Core Action Card (Bước 2)

**Core job của người học:** hiểu được ý chính của bài trước buổi lớp, để vào lớp theo kịp và làm được bài, chứ không chỉ "đã xem".

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · tự giải thích lại ý chính của ngày học · bằng video, Snoop và sổ · xong khi nói lại được ý đó bằng lời của mình mà Snoop nhận là đúng | Một ý chính được viết lại và nhận xét là đúng (08 `so_hieu_bai_reviewed`, nội dung ở 07 `snoop_nhan_xet`) | Mở app, mở video hay nhắn AI đều có thể xảy ra mà người học không hiểu thêm gì. Ở Chặng 2, 59,9% lượt mở video không phát giây nào |
| Xem video | Người học · xem phần giảng chứa ý chính · xong khi phần đã phát (gộp đoạn trùng) đạt ít nhất 90% độ dài | Xem hết phần đó, rồi hỏi hoặc viết đúng về ý trong phần đó | `video_opened` chỉ là mở; `video_ended` có thể do tua tới cuối (28 cặp ở Chặng 2) |
| Trợ giảng AI | Người học · tự hỏi về chỗ mình chưa hiểu, hỏi tiếp tới khi rõ · xong khi chuỗi hỏi về một ý dừng lại và người học nêu lại được ý đó | Gần nhất là một tin `hoi_sau` hoặc `neu_y_rieng`, hay một ý viết đúng trong sổ sau khi hỏi. Data không có dấu vết trực tiếp | Trên mẫu 300 tin, 31% là tin bấm nút và khoảng 16% không phục vụ học. "AI đã trả lời" là output của sản phẩm, chưa phải người học hiểu |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình · xong khi được Snoop nhận xét, sửa nếu sai và đạt mức hiểu | Ý được nhận xét là hiểu tốt; hoặc viết lại rồi nhờ nhận xét lần nữa (`so_lan_nho_nhan_xet` ≥ 2) | Mở sổ không phải là viết: ở Chặng 2, 88 trong 115 người mở sổ chưa từng viết ý nào |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (hiểu ý chính của một ngày học) thường xảy ra theo đợt, dồn vào vài ngày quanh lúc nội dung ngày học đó được mở, khoảng 1 đến 2 ngày mỗi tuần, vì app đi theo lịch học của khoá chứ không phải thói quen hằng ngày. Vì vậy nhịp đo hợp là theo ngày học (mỗi ngày học có được học tới trong vài ngày sau khi mở không) hoặc theo tuần, không phải DAU.

**Quan sát từ `04_video_events.csv`** (lần mở video, sau khi bỏ `dev` và `labcoach-k3`; code: [analysis/nhip.py](analysis/nhip.py)):

- Nội dung được mở theo lịch ngày học. Ở đợt AI20K, ngày sớm nhất có người mở nội dung ngày học 3 là 10/11, ngày học 5 là 11/11, ngày học 6 là 12/11, ngày học 7 là 13/11, ngày học 8 là 15/11. Mỗi ngày học lộ ra gần như đúng một ngày lịch, rồi được xem dồn quanh ngày đó: với ngày học 3 đến 10, 46% tới 79% lượt mở rơi vào 3 ngày đông nhất.
- Lượng người dồn theo đợt chứ không rải đều. Số người mở video mỗi ngày lên 172 ngày 09/11 và 184 ngày 10/11, xuống còn 32 tới 54 người mỗi ngày trong tuần 18/11 đến 26/11, rồi bật lên 113 ngày 27/11, cũng là ngày đông nhất của nội dung ngày học 14 và 15.
- Một người không vào hằng ngày. Trong một tuần, trung vị là 1 đến 2 ngày có mở video (trung bình 1,7 đến 2,1 ngày).
- Hai đợt có nhịp khác nhau. Đợt AI20K mở nhiều nhất vào thứ Hai (24,1% lượt mở), cuối tuần chiếm 18,4%. Đợt K4 có 81,7% lượt mở rơi vào thứ Ba đến thứ Năm, và 62,8% trong khung 6 đến 11 giờ sáng. Có thể K4 mở video ngay trong giờ lớp, nhưng data không có lịch lớp nên đây mới là giả thuyết.

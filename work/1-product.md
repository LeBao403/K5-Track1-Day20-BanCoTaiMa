# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

### Quan sát từ lần dùng thử của Bảo

Ngày 03/12/2026, Bảo dùng Preclass trên máy tính, ở Ngày 12 (*AI SDLC và coding agent*), phần *Hai giờ và một bug*. App khôi phục video 4:35 ở mốc 0:05. Bảo xem đến 3:53, gặp câu hỏi về cách tránh bug, đọc trao đổi của các bạn học AI và trả lời Cụt bằng một ý có lý do. Bảo cũng thử hai cách hỏi Snoop: gõ `@Snoop` và bôi đen tiêu đề slide rồi bấm **Hỏi tutor** để xem app tự điền câu hỏi ra sao.

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, app tự mở lại đúng bài đang học dở ("Đã khôi phục phiên học") | 02 `logged_in`, `session_started`, `view_opened` với `man_hinh = classroom`; 04 `video_opened` | `thiet_bi`, `man_hinh`, `mo_tu_giay` (lần này từ 0:05) | Nói được người học vào app và vào bài nào. Không nói được người học tự chọn bài hay app tự mở lại bài cũ: cả hai đều ra cùng một dòng `video_opened` |
| Xem video hơn 3 phút (từ 0:05 tới 3:53) | 04 `video_segments_flushed` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab` | Nói được đoạn nào đã phát. Không nói được người học có nhìn màn hình không. Khi bấm vào khung chat hay bấm "Hỏi tutor", app tự dừng video, nên `ly_do_ghi = pause` có thể là app dừng chứ không phải người học bấm dừng |
| Gặp câu hỏi mở về bốn cách tránh bug trong video | Không có sự kiện riêng cho câu hỏi hiện lên | `tua_qua_cau_hoi` ở `video_seeked` nếu tua qua | Video nói sẽ quay lại câu hỏi cuối buổi rồi chạy tiếp. Bảo thấy câu hỏi nhưng giao diện không có nút chọn. Log tua chỉ có thể cho biết người học tua qua câu hỏi |
| Bạn học AI lên tiếng (Ducky hỏi về CI, Snoop đáp; Cụt hỏi cả lớp) | 06 một dòng mỗi lời AI | `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` | Nói được AI đã nói gì, ở giây nào. Không nói được người học có đọc lời đó không |
| Trả lời Cụt bằng ý của mình, có lý do | 05 `kieu = reply`, `kenh = video_discussion_reply` | `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi`, `cau_hoc_vien_viet` | Nói được người học có đáp lại bạn học AI và đáp gì. Muốn biết câu đáp sâu hay chỉ "không biết" thì phải gắn nhãn (Chặng 3) |
| Hỏi Snoop về mutation score (gõ `@Snoop`) | 05 `kieu = question` hoặc `mention`, `agent_duoc_goi = Trợ giảng Snoop` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | Nói được câu hỏi, câu trả lời và độ trễ. Không nói được câu trả lời có giúp hiểu không. Snoop gắn kèm các nút mốc giây trong bài ("Phần 4 · 01:24"); bấm các nút đó không có sự kiện nào trong data |
| Bôi đen tiêu đề slide, bấm "Hỏi tutor" | 05, `cau_hoc_vien_viet` bắt đầu bằng "giải thích giúp mình đoạn này trong bài giảng:" | `cau_hoc_vien_viet` | Nói được đây là tin do nút sinh ra, không phải người học tự viết. Trên app, câu tự điền hiện kèm `@Snoop` ở đầu. Trong bản xuất 30/11 không có tin nào bắt đầu bằng `@`, nhưng nếu bản xuất sau giữ chữ đó thì luật nhận theo tiền tố sẽ trượt. Nút "Ghi vào sổ" hiện cạnh "Hỏi tutor" không có sự kiện nào |
| Mở tab Sổ hiểu bài | 08 `so_hieu_bai_opened` | `module`, `so_y_cua_phan` (3), `so_y_da_viet` (0) | Nói được người học có mở sổ và lúc đó đã viết mấy ý |
| Viết lại ý "Hai loại thành phần của harness", nhờ Snoop nhận xét (được "Hiểu tốt") | 07 một dòng; 08 `so_hieu_bai_reviewed` | `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `lan_nho_nhan_xet` | Nói được người học tự viết và Snoop đã nhận xét. Không có cột riêng cho mức "Hiểu tốt", phải đọc trong `snoop_nhan_xet`. Bản nháp tự lưu ("Đã lưu nháp"), câu hỏi nhanh "Nhận xét này có giúp bạn hiểu rõ hơn không?" và nút "Thử một câu tình huống về ý này" đều không có trong data |

Tính năng thấy trên app mà data 30/11 không có: câu hỏi nhanh sau nhận xét của sổ (có giúp không), câu tình huống trong sổ, nút "Ghi vào sổ" khi bôi đen, nút mốc giây trong câu trả lời của Snoop, chuỗi ngày học, ghi chú tự do trong sổ. Câu hỏi nhanh "có giúp không" chính là tín hiệu gần nhất với việc người học hiểu bài; nếu được ghi lại, nó có thể thành một metric outcome.

**Bảo hỏi Snoop về mutation score.** Bảo hỏi vì sao chỉ số này cho biết bộ test có phát hiện lỗi tốt hơn coverage. Snoop lấy ví dụ về một test chỉ thử ngày xa biên. Test vẫn chạy qua dòng code nên có coverage, nhưng sẽ bỏ sót lỗi đổi dấu so sánh tại biên. Ví dụ này giúp Bảo phân biệt việc chạy qua code với việc bắt được lỗi. Ảnh ở mốc 2:37 của Phần 1 cho thấy đoạn cuối câu trả lời và các nút dẫn tới mốc giảng ở Phần 4, bắt đầu từ 01:24. [Ảnh câu trả lời của Snoop cho Bảo](img/snoop-1.jpg)

![Bảo hỏi Snoop về mutation score](./img/snoop-1.jpg)

**Bảo viết lại ý về harness.** Trong Sổ hiểu bài, Bảo viết bằng lời mình về hai loại thành phần của harness. Bản viết phân biệt hướng dẫn mà model có thể tự chọn áp dụng với cơ chế bắt buộc như hook, luật quyền hoặc test. Ảnh ở mốc 3:53 cho thấy Sổ hiểu bài đã có 1/3 ý và bản nháp đã lưu. Theo ghi nhận của Bảo, sau khi bấm **Nhờ Snoop nhận xét**, ý này được đánh dấu *Hiểu tốt*. [Ảnh bản viết trong Sổ hiểu bài của Bảo](img/so-hieu-bai-1.jpg)

![Sổ hiểu bài của Bảo](./img/so-hieu-bai-1.jpg)

### Quan sát từ lần dùng thử của Quân

Ảnh Quân chụp ở mốc **2:51/7:42** của phần *Cách LLM sinh văn bản*. Slide minh họa rằng hạ temperature làm xác suất dồn về token đứng đầu. Trong ví dụ trên màn hình, ở temperature 0,2, hai token đầu có xác suất 93% và 7%. Ducky hỏi liệu thứ tự các ứng viên có đổi hay không. Đây là một câu hỏi nối trực tiếp vào chỗ dễ nhầm trên slide. [Ảnh dùng thử của Quân](img/preClass-Quan.png)

![Video ở mốc 2:51, Ducky lên tiếng hỏi](./img/preClass-Quan.png)

| Quan sát của Quân | Dấu vết tương ứng | Giới hạn khi đọc log |
|---|---|---|
| Video đang ở slide minh họa temperature | 04, `video_segments_flushed`, cột `cac_doan_da_xem` và `toc_do_phat` | Vị trí 2:51 trên ảnh chỉ cho biết điểm đang mở. Dùng các đoạn đã phát để biết video đã chạy qua phần nào |
| Ducky hỏi khi đang xem bài | 06, cột `agent`, `loi_ai_ma` và `vi_tri_trong_video_giay` | Biết bạn học AI đã hỏi gì và ở đâu. Muốn biết người học có tham gia thì cần dòng ở file 05 nối qua `dang_tra_loi_loi_ai_ma` |
| Quân gõ `@Snoop` để hỏi sự khác nhau giữa top-k, top-p và temperature | 05, cột `agent_duoc_goi`, `cau_hoc_vien_viet`, `cau_ai_tra_loi` và `vi_tri_trong_video_giay` | Nối câu hỏi với câu trả lời và vị trí đang xem. Muốn biết câu trả lời giúp người học hiểu đến đâu thì cần thêm phản hồi hoặc bài làm sau đó |
| Viết ý **Vòng lặp đoán token** trong Sổ hiểu bài và nhận phản hồi từ Snoop | 07, cột `hoc_vien_viet`, `snoop_nhan_xet`. 08, `so_hieu_bai_reviewed` | Ảnh cho thấy đã viết 1/4 ý và được đánh dấu *Cần củng cố*. Log ghi nhận góp ý. Muốn biết người học sửa được điểm thiếu thì cần quan sát lần viết hoặc lần nhận xét tiếp theo |

Snoop ghi nhận Quân đã nêu được việc dựa vào các token trước đó, rồi chỉ rõ bước còn thiếu là tính phân bố cho token kế tiếp, chọn một token và lặp lại. Đây là phản hồi cụ thể về một chỗ cần củng cố, hữu ích hơn việc đếm số lần mở sổ. [Ảnh Sổ hiểu bài của Quân](img/SoHieuBai-Quan.png)

![Sổ hiểu bài của Quân](./img/SoHieuBai-Quan.png)

Quân hỏi trực tiếp Snoop khi video ở mốc **2:51**. Câu trả lời làm rõ temperature thay đổi phân bố xác suất, còn top-k và top-p giới hạn tập ứng viên. Top-k giữ số lượng ứng viên cố định, còn top-p giữ nhóm có tổng xác suất đạt ngưỡng. Cách giải thích nối ngay với bảng xác suất trên slide và chỉ tới slide 15 để đọc thêm. [Ảnh câu hỏi của Quân và câu trả lời của Snoop](img/SnoopAnswer.png)

![Snoop trả lời câu hỏi của Quân](./img/SnoopAnswer.png)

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

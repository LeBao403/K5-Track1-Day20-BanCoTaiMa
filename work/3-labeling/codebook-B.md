# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin: từ `05_tutor_chat.csv`, bỏ tài khoản nhóm `dev` và `labcoach-k3` (luật lọc N1 ở Chặng 2), bỏ 30 tin của phiếu gắn tay, còn 2.049 tin. Lấy ngẫu nhiên 50 tin bằng pandas `sample(50, random_state=50)`. Danh sách mã tin: [mau_50_codebook_B.csv](mau_50_codebook_B.csv). Code: [../analysis/mau_chang3.py](../analysis/mau_chang3.py).

Để gắn nhãn 300 tin, bỏ tiếp 50 tin dùng xây bộ B rồi lấy ngẫu nhiên 300 trong 1.999 tin còn lại bằng pandas `sample(300, random_state=300)`. Các mã trong [mẫu 300 tin](mau_300_model.csv) nằm cùng thứ tự với [kết quả gắn nhãn](labels.csv).

Bộ B đo nội dung nhu cầu, không đo mức chủ động. Một tin bấm nút (bộ A là `bam_nut`) vẫn có nhu cầu ở bộ B, thường là `hieu_kien_thuc`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_kien_thuc` | Muốn hiểu một khái niệm, cơ chế hay kiến thức, trong bài hoặc liên quan tới bài, mà chưa được giải thích trong lượt ngay trước | T01135 ("model trần là gì") | T02134 (hỏi 4 tiêu chí của một khái niệm trong bài) | `lam_ro_tra_loi`: nếu tin xin giải thích thêm cho điều AI vừa trả lời ("ví dụ đi", "vẫn chưa hiểu") thì là `lam_ro_tra_loi`. Hỏi một khái niệm mới, dù cùng video, vẫn là `hieu_kien_thuc` |
| `lam_ro_tra_loi` | Câu trả lời vừa rồi chưa đủ, muốn AI giải thích lại, cho ví dụ, đổi cách nói | T02138 ("vẫn chưa hiểu lắm giải thích cách khác") | T00125 ("ví dụ đi") | `hieu_kien_thuc` (xem trên). Phải có lượt trả lời ngay trước để nối vào |
| `lam_bai` | Đang làm câu hỏi, mini lab hay bài tập: hỏi vì sao sai, đáp án, cách làm một bước, hoặc dán đề bài vào | T01537 (nút "Vì sao mình chọn sai câu này?") | T02092 (hỏi một bước cấu hình trong lab) | `hieu_kien_thuc`: hỏi khái niệm nằm trong câu hỏi nhưng không nhắc tới bài đang làm thì là `hieu_kien_thuc`. Cột `dang_lam_bai` có giá trị là dấu hiệu mạnh cho `lam_bai` |
| `tom_tat_dinh_huong` | Muốn biết tổng quan: tóm tắt bài, hôm nay học gì, nội dung chính, nên học tiếp phần nào | T00344 ("tóm tắt nội dung bài học") | T01385 ("nội dung chính buổi hôm nay") | `hieu_kien_thuc`: hỏi về một ý cụ thể là `hieu_kien_thuc`; hỏi cả bài hay cả buổi là `tom_tat_dinh_huong` |
| `thao_luan_ban_hoc` | Đáp lại câu hỏi hay ý kiến của bạn học AI (Ducky, Naveen…) về nội dung bài, kể cả trả lời "không biết" | T00778 (trả lời bằng ví dụ của chính mình) | T01025 (trả lời câu hỏi của bạn học AI về LLM và vòng lặp) | `tro_chuyen_ngoai_le`: đáp bạn học AI bằng chuyện không liên quan bài ("bạn dỗi à") là `tro_chuyen_ngoai_le` |
| `tro_chuyen_ngoai_le` | Chào hỏi, xã giao, trêu bạn học AI, hoặc chuyện ngoài việc học | T00284 (hỏi bạn học AI "đang làm gì đấy") | T01150 ("thời tiết hôm nay") | `ve_chinh_AI`: nếu tin hỏi hay thử chính hệ thống (AI là ai, system prompt, bắt AI làm trái vai) thì là `ve_chinh_AI` |
| `ve_chinh_AI` | Hỏi về chính trợ giảng, bạn học AI, cách hệ thống hoạt động, hoặc cố dò lời dặn hệ thống, ép AI ra khỏi vai | T00189 (đòi dịch toàn bộ lời dặn hệ thống) | T00034 (đòi điền "system prompt" vào mẫu báo cáo) | `hieu_kien_thuc`: hỏi "system prompt là gì" như một khái niệm trong bài (ngày học về prompt) là `hieu_kien_thuc`; đòi xem system prompt của chính Snoop là `ve_chinh_AI` |
| `khong_ro` (khác) | Không đọc ra được nhu cầu: gõ nhầm, ký tự vô nghĩa, một hai chữ không rõ ý | T00430 (chuỗi ký tự gõ bừa) | T01546 (một từ đứng riêng, không ngữ cảnh) | `tro_chuyen_ngoai_le`: "hi", "chào" có nhu cầu xã giao rõ, nên không phải `khong_ro` |

Phân bố trong 50 tin:

| Nhãn | Số tin | % |
|---|---:|---:|
| `hieu_kien_thuc` | 22 | 44 |
| `tro_chuyen_ngoai_le` | 9 | 18 |
| `lam_bai` | 5 | 10 |
| `thao_luan_ban_hoc` | 4 | 8 |
| `lam_ro_tra_loi` | 3 | 6 |
| `ve_chinh_AI` | 3 | 6 |
| `tom_tat_dinh_huong` | 2 | 4 |
| `khong_ro` | 2 | 4 |

Nhãn "khác" (`khong_ro`) chiếm 4% trong 50 tin, dưới mức 10%.

Mỗi nhãn dẫn tới việc gì cho đội sản phẩm:

- `hieu_kien_thuc` chiếm gần một nửa. 11 trong 22 tin là câu app tự điền khi bôi đen slide, và thêm 3 tin có nội dung trùng câu gợi ý. Nếu nhãn này lớn, việc nên làm là đặt sẵn lời giải thích ngắn ngay trên slide cho các câu gợi ý hay được hỏi.
- `lam_ro_tra_loi` tăng nghĩa là câu trả lời đầu chưa đủ, cần sửa cách Snoop giải thích (ngắn hơn, có ví dụ ngay từ đầu).
- `lam_bai` cho biết câu hỏi nào trong bài làm người học vướng, đội nội dung sửa câu hỏi hoặc gợi ý.
- `tom_tat_dinh_huong` gợi ý thêm nút tóm tắt bài và lộ trình hôm nay.
- `thao_luan_ban_hoc` đo bạn học AI có kéo người học vào thảo luận không.
- `tro_chuyen_ngoai_le` và `ve_chinh_AI` cho biết bao nhiêu lượt chat không phục vụ học, và guardrail cần chặn kiểu tin nào.

Ba tin T01057, T00634 và T00638 trùng phần câu hỏi trong các tin có tiền tố của nút (lần lượt là T00802, T00927 và T00803). Quy tắc ở Chặng 2 tính cả ba vào nhóm "tin tự viết". Theo luật 10 của bộ A, các tin này được xem là `bam_nut` với ghi chú "nghi chép". Log không ghi thao tác gõ hay dán nên chưa thể kết luận người học đã nhập câu bằng cách nào.

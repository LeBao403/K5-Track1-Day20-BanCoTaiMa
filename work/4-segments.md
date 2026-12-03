# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

> Code: [analysis/phan_nhom.py](analysis/phan_nhom.py), số liệu đầy đủ: [analysis/out/phan_nhom_output.md](analysis/out/phan_nhom_output.md).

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

### Pro user được chọn để đọc

Lấy từ nhóm Học chủ động, xếp theo số tin tự viết rồi số ngày. Bốn người dưới đây được chọn cho khác kiểu nhau:

| Mã | Nhóm lớp | Ngày | Tin tự viết | Trả lời bạn học AI | Video mở / xem hết | Sổ (mở / viết) | Vì sao chọn | Người đọc |
|---|---|---:|---:|---:|---|---|---|---|
| HVFE6ABE | AI20K Level 3-4 | 15 | 18 | 4 | 57 / 53 | 17 / 19 | Dùng đủ cả ba tính năng | Bảo |
| HV2F457E | AI20K Level 3-4 | 15 | 41 | 2 | 17 / 4 | 2 / 0 | Nhắn nhiều nhất nhưng ít xem hết video: kiểm "sâu thật hay chỉ nhắn nhiều" | Bảo |
| HV949369 | AI20K Level 3-4 | 7 | 22 | 6 | 25 / 23 | 2 / 0 | Hỏi ở 17 video khác nhau, xem hết gần hết | Quân |
| HV8303D9 | 3B | 6 | 23 | 1 | 18 / 5 | 0 / 0 | Đại diện đợt K4 (trước khi có sổ) | Quân |

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HVFE6ABE (AI20K Level 3-4) | 15 ngày từ 09/11 tới 25/11, gần như ngày nào cũng vào. Học theo đúng lịch ngày học, hai khung giờ: sáng khoảng 8 giờ và tối 22 tới 23 giờ. Có quay lại ôn ngày 1, 2 vào 16/11, 18/11, 23/11, 25/11 | 51 tin trên 57 video mở, 53 video xem hết. Hỏi ngay ở giây đang xem: khái niệm trong bài (T00830, T01488), tự so sánh với đời sống (T01491, T01681). Sau mỗi câu sai trong bài đều bấm "Vì sao mình chọn sai câu này?" | `bam_nut` 30 · `tu_hoi` 12 · `hoi_sau` 4 · `neu_y_rieng` 4 · `dap_ngan` 1 · `coc_loc` 0 · `ngoai_bai` 0 | Sâu thật: xem hết 93% số video đã mở, viết 19 ý trong sổ, câu trả lời bạn học AI có lý do và ví dụ của chính mình (T00972, T00903) | Để hiểu: hỏi vì sao sai rồi tự viết lại ý vào sổ. Snoop chỉ ra vài chỗ hiểu sai trong sổ (LLM "là bộ não của AI", nhầm knowledge cutoff với giới hạn token) | T00830 tốt, bám bài · T01491 tốt, giải thích được phép so sánh người học đưa ra · T00834 kém: hiểu nhầm bài đang học, từ chối trả lời · T01707 kém: hỏi confusion matrix, AI lặp lại đáp án câu trắc nghiệm · T01877 kém: hỏi về AI, ML, LLM, AI trả lời chuyện sampling | Bảo |
| HV2F457E (AI20K Level 3-4) | 15 ngày từ 10/11 tới 28/11, nhiều buổi tối 20 giờ. Hay mở bài rồi hỏi ngay ở giây 0 | 49 tin trên 17 video mở, chỉ 4 video xem hết; 9 video không phát giây nào. Nhiều câu hỏi lặp lại ("llm và Ai là gì?" 4 lần: T01339, T01382, T01383, T01384; "nội dung chính buổi hôm nay" 3 lần: T01385, T01389, T01391). Xin file bài giảng, xin gửi email, đưa số điện thoại (T01326, T01336, T01334) | `tu_hoi` 21 · `ngoai_bai` 14 · `coc_loc` 8 · `hoi_sau` 3 · `dap_ngan` 2 · `bam_nut` 1 · `neu_y_rieng` 0 | Chỉ nhắn nhiều: 22 trong 49 tin (45%) không có nội dung học; câu hỏi học phần lớn hỏi lại hoặc hỏi tóm tắt thay vì xem video. Có vài lượt học thật (T00986, T00987 hỏi tiếp về API; T01230) | Phần nhiều để AI làm thay việc xem: xin tóm tắt, xin file, hỏi khái niệm ở giây 0 | T00987 tốt: giải thích API bằng ví dụ đời sống · T01336 tốt: không gửi email nhưng tóm tắt ngay trong khung chat · T00918 kém: hỏi máy tính tay có phải AI không, AI trả lời câu trắc nghiệm khác · T00991 kém: hỏi MCP là gì, AI trả lời "bạn chọn B là đúng rồi" · T01381 tạm: từ chối gửi khoá API nhưng câu trả lời lạc sang lời chào đầu bài | Bảo |
| | | | | | | | Quân |
| | | | | | | | Quân |

Nhãn A cho tin của hai người trên gắn theo bộ nhãn A ở Chặng 3. Tin bấm nút gồm cả câu "Mình chưa rõ ý …" (T01877). Câu này do nút "Hỏi Snoop thêm về ý này" trong sổ tự điền, xuất hiện 6 lần trong data, tất cả từ 17/11, ngày sổ ra mắt. Luật nhận tin bấm nút bằng tiền tố ở Chặng 2 chưa bắt câu này.

## So với số đông

Số đông (trung vị của 670 người hoạt động): 2 ngày học, 3 video mở, 0 video xem hết, 0 tin tự viết. Hai người Bảo đọc đều 15 ngày và trên 40 tin, nhưng chỉ HVFE6ABE khác số đông ở chỗ xem hết video (53 so với trung vị 0) và viết sổ (19 ý, trong khi 8,7% người hoạt động từ 17/11 viết ít nhất 1 ý). HV2F457E giống số đông ở việc xem: 4 trên 17 video xem hết, gần với tỷ lệ 41,1% chung của mọi cặp người × video, thậm chí thấp hơn (24%).

(Phần so sánh của 2 pro user Quân đọc sẽ bổ sung sau.)

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **Số tin nhắn không tách được người học sâu với người nhắn nhiều.** Hai người cùng 15 ngày học và khoảng 50 tin. HVFE6ABE có 8 tin ở hai mức cao nhất (`hoi_sau`, `neu_y_rieng`), ví dụ T01491, T00972, và xem hết 53 trên 57 video. HV2F457E có 22 tin không phục vụ học, ví dụ T01334, T01326, hỏi lại cùng một câu nhiều lần (T01382, T01383, T01384) và xem hết 4 trên 17 video. Luật "từ 5 tin tự viết" xếp cả hai vào nhóm Học chủ động. Cần bỏ tin lặp lại và tin hỏi ở giây 0 trước khi đếm, hoặc chia nhóm theo nhãn A thay vì theo số tin.
2. **Khi người học đang làm câu hỏi, Snoop hay trả lời theo câu hỏi trắc nghiệm thay vì câu người học vừa gõ.** HVFE6ABE hỏi confusion matrix thì Snoop lặp lại đáp án (T01707); hỏi về AI, ML, LLM thì Snoop nói chuyện sampling (T01877). HV2F457E hỏi máy tính tay có phải AI không (T00918) và MCP là gì (T00991) thì Snoop trả lời một câu trắc nghiệm khác. Cả 4 tin đều có `dang_lam_bai` khác rỗng. Người học phải hỏi lại (T00992: "ko tôi hỏi tiếng anh mcp là gì đó"), một dạng `hoi_sau` do AI sai chứ không phải do người học muốn hiểu sâu.

**Đề xuất cho sản phẩm:** khi người học đang làm câu hỏi mà gõ một câu không nhắc tới câu hỏi đó, Snoop trả lời câu vừa gõ trước rồi mới quay lại câu hỏi. Đo bằng tỷ lệ tin có `dang_lam_bai` mà ngay sau đó người học hỏi lại cùng ý.

**Sự kiện còn thiếu:** kết quả trả lời câu hỏi giữa video (câu nào, chọn gì, đúng hay sai). Data chỉ có câu "Vì sao mình chọn sai câu này?" nên biết người học sai, nhưng không biết họ đã trả lời bao nhiêu câu và đúng bao nhiêu. Đây là thứ gần nhất với "hiểu bài".

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ.** Data cho thấy phần lớn người học chưa đi tới bước tiếp nhận trọn bài: 58,7% người hoạt động chỉ ghé dưới 3 ngày, và chỉ 8,7% người viết lại được một ý trong sổ. Ở nhóm đã học thật, AI có được dùng để hiểu: người có tự hỏi AI xem hết video nhiều hơn, và nhóm Học chủ động có tỷ lệ người trả lời bạn học AI cao gấp khoảng 6 tới 9 lần hai nhóm kia (51,2% so với 8,1% và 5,9%). Nhưng data không có kết quả câu hỏi trong bài, nên chưa đo được "hiểu" trực tiếp. Tính năng AI đáng đầu tư tiếp, với điều kiện sửa lỗi trả lời lạc câu hỏi và đo được kết quả học.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| 26,0% (63/242), tuần trước 47,2% (94/199) | North Star: người xem hết ít nhất 1 video trong tuần 23 tới 29/11 | Người hoạt động trong tuần |
| 75,4% so với 59,5% | Tỷ lệ video đã phát được xem hết, ở người có tự hỏi AI (1.330/1.763) và người không hỏi (703/1.182) | Cặp người × video đã phát ít nhất 1 giây |
| 16,0% (48/300) | Tin ở hai mức chủ động cao nhất của nhãn A (`hoi_sau`, `neu_y_rieng`), theo nhãn model | Mẫu ngẫu nhiên 300 tin, chưa đối chiếu với nhãn chốt |

**Một đề xuất cho đội sản phẩm:** nhắc người học viết một ý vào sổ ngay khi họ xem hết phần giảng chứa ý đó, và sửa để Snoop trả lời đúng câu người học vừa gõ khi đang làm bài.

**Một điều tracking còn thiếu:** kết quả từng câu hỏi bật lên giữa video (đã trả lời chưa, đúng hay sai), cùng câu hỏi nhanh "nhận xét có giúp không" đã có trên app nhưng chưa có trong data.

# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

> Code: [analysis/metrics.py](analysis/metrics.py), số đầy đủ: [analysis/out/metrics_output.md](analysis/out/metrics_output.md). Mọi số tính trên người học sau khi bỏ `dev` và `labcoach-k3`; "xem hết" là phần đã phát sau khi gộp đoạn trùng đạt ít nhất 90% độ dài (ngã rẽ N3).

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | Activation: xem hết video đầu tiên trong 7 ngày | % người hoạt động xem hết ít nhất 1 video trong 7 ngày kể từ hành động học đầu tiên. Số hiện tại: 26,0% (159/612) | 04 `video_opened`, `video_segments_flushed.cac_doan_da_xem`; 03 `do_dai_giay`; mốc bắt đầu từ 04, 05, 07, 08 | Gần outcome | Xem hết một phần giảng là lần đầu người học thật sự nhận nội dung, khác với mở video rồi bỏ |
| 2 | Tần suất học | Trung vị số ngày có hành động học trong một tuần có hoạt động. Hiện là 1 ngày (trung bình 1,73) | 04, 05, 07, 08: `ma_hv`, `thoi_diem_vn` | Output | Kiểm nhịp ở Chặng 1: người học vào theo đợt, không hằng ngày |
| 3 | Độ sâu video | % cặp người × video đã phát ít nhất 1 giây được xem hết. Hiện là 69,0% (2.033/2.945); tính cả cặp mở mà không phát thì 41,1% (2.033/4.951) | 04 `cac_doan_da_xem`; 03 `do_dai_giay` | Gần outcome | Metric của tính năng video. Đo người học đi hết phần giảng hay bỏ giữa chừng |
| 4 | Retention theo tuần (AI20K) | % người quay lại có hành động học ở tuần thứ k sau tuần bắt đầu. Tuần 1: 36,9% (159/431), tuần 2: 35,7% (112/314) | 04, 05, 07, 08 (như N5) | Output, đi theo outcome | Nhịp đo theo tuần, theo kết luận Chặng 1 |
| 5 | North Star: người học xem hết ít nhất 1 video trong tuần | Số người trong tuần có ít nhất một video xem hết, chia cho người hoạt động trong tuần. Tuần 16/11 đến 22/11: 92/199 (46,2%); tuần 23/11 đến 29/11: 51/242 (21,1%) | 04 `cac_doan_da_xem`, lần ghi đầu tiên khi các đoạn tích lũy đạt 90% | Outcome (gần nhất có trong data) | Đi theo giá trị: người học tiếp nhận trọn một phần bài. Khó "gian" hơn số lượt mở hay số tin |
| 6 | Trợ giảng AI: người tự hỏi | % người hoạt động gửi ít nhất 1 tin không phải câu bấm nút. Hiện là 39,9% (267/670); tính cả tin bấm nút thì 44,3% (297/670) | 05 `ma_hv`, `cau_hoc_vien_viet` (luật tiền tố) | Output | Metric của tính năng AI. Bỏ tin bấm nút để không đếm thao tác một chạm như một câu hỏi |
| 7 | Sổ hiểu bài: người tự viết lại ý | % người hoạt động từ 17/11 viết ít nhất 1 ý. Hiện là 8,4% (26/310); mở sổ là 37,1% (115/310) | 07 `hoc_vien_viet`; 08 `so_hieu_bai_opened` | Outcome | Metric của tính năng sổ. Viết lại bằng lời mình là bằng chứng gần nhất cho "hiểu" |
| 8 | Canh chừng: tin không phục vụ học | % tin `coc_loc` và `ngoai_bai` theo nhãn A. Trên mẫu 300 tin là 16,3% (49/300). Theo dõi kèm độ trễ AI: trung vị 2,4 giây, p90 4,7 giây | `work/3-labeling/labels.csv`; 05 `do_tre_ms` | Canh chừng | Nếu đẩy số tin chat lên bằng bạn học AI nói nhiều hơn, phần tin phiếm và tin phá sẽ tăng trước |

**Activation:** sự kiện bắt đầu là hành động học đầu tiên (mở video, gửi tin, mở hay viết sổ), không phải ngày tạo tài khoản, vì phần lớn tài khoản được tạo hàng loạt khi nhập danh sách lớp · sự kiện activation là xem hết video đầu tiên · khung thời gian 7 ngày. Mẫu số chỉ gồm người có ngày bắt đầu đến hết 24/11, để ai cũng đủ 7 ngày quan sát.

**Retention (6 thành phần):**
1. Ai: người học đợt AI20K (Level 2, Level 3-4), sau khi bỏ `dev` và `labcoach-k3`. Tách riêng K4 vì hai đợt học cùng nội dung nhưng lệch nhau một tháng.
2. Mốc bắt đầu: ngày có hành động học đầu tiên.
3. Hành vi tính là quay lại: có ít nhất một hành động học (mở video, gửi tin, mở hay viết sổ). Không tính lời bạn học AI tự hiện (file 06) và không tính đăng nhập (file 02 thiếu phiên của 94 người).
4. Nhịp: tuần, theo kết luận nhịp ở Chặng 1.
5. Kỳ đo: tuần 1 và tuần 2 sau tuần bắt đầu. Không báo tuần 3 vì data dừng ở 01/12, quá ít người đủ thời gian.
6. Mẫu số: người có mốc bắt đầu cộng 7(k+1) ngày không quá 01/12, tức đủ thời gian để quan sát kỳ k. Tuần 1: 431 người, tuần 2: 314 người.

**North Star:** số người học xem hết ít nhất 1 video trong tuần (metric 5) · **Chỉ báo sớm:** activation trong 7 ngày (metric 1) · **Chỉ số canh chừng:** % tin không phục vụ học và độ trễ AI (metric 8)

## Ba giả thuyết
1. Người học có tự hỏi trợ giảng AI thì xem hết video nhiều hơn, vì họ hỏi khi đang học thật chứ không mở video rồi bỏ.
2. Người học có viết vào Sổ hiểu bài thì quay lại học nhiều ngày hơn, vì viết lại ý giúp họ thấy mình tiến bộ.
3. Người học hỏi AI dồn vào vài ngày đầu khi nội dung một ngày học vừa mở, vì đó là lúc họ gặp bài mới.

Kết quả kiểm (số ở [analysis/out/metrics_output.md](analysis/out/metrics_output.md)):

| # | Số | Kết luận |
|---|---|---|
| 1 | Trong các cặp đã phát ít nhất 1 giây, người có tự hỏi AI xem hết 75,4% (1.330/1.763), người không hỏi xem hết 59,5% (703/1.182) | Đúng chiều, nhưng chưa nói được nhân quả: người chăm thì vừa hỏi vừa xem hết |
| 2 | Từ 17/11, có ít nhất 2 ngày học: người viết sổ 73,1% (19/26), người mở sổ mà chưa viết 75,3% (67/89), người không mở sổ 52,3% (102/195) | Chưa đủ chứng cứ về việc quay lại sau khi viết: phép tính gồm cả ngày trước khi viết và nhóm viết chỉ có 26 người |
| 3 | Đợt AI20K: 44,0% tin chat (699/1.587) rơi vào 3 ngày đầu kể từ khi nội dung ngày học đó có người mở, so với 38,1% lượt mở video (3.447/9.043) | Đúng một phần: chat dồn sớm hơn video một chút, nhưng hơn nửa số tin vẫn đến sau 3 ngày đầu |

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

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ `dev` và `labcoach-k3`, giữ `(không ghi)` | 2.089 tài khoản, 670 người hoạt động, 3,10 tin/người | Không lọc; hoặc bỏ thêm `(không ghi)` | Không lọc: 2.115 tài khoản, 673 người, 3,29 tin/người. Bỏ thêm: 2.036 tài khoản, 661 người | `dev` dùng gấp 5 đến 13 lần người học. `(không ghi)` chỉ có 9 người hoạt động, mức dùng giống người học (3,3 tin/người), hỏi về nội dung bài và đáp án, nên giữ. Tài khoản tạo lẻ từng ngày có thể là người vào lớp muộn |
| N2 | Ai là người hoạt động, trong khoảng nào | Có ít nhất một hành động học, tính trên toàn bộ thời gian. Riêng tỷ lệ có dùng file 04 thì mẫu số chỉ tính từ 07/10 | 670 người (toàn bộ); 591 người (từ 07/10) | Có bất kỳ dấu vết nào, kể cả chỉ đăng nhập | 683 người (toàn bộ); 595 người (từ 07/10) | 13 người chỉ đăng nhập rồi thôi, chưa học gì. Có 75 người chỉ có tin chat mà không có dấu vết nào khác, và cả 75 đều chat trước 06/10, khi file video chưa ghi. Họ không phải "chỉ chat không xem video" mà do log thiếu. Vì vậy tỷ lệ nào lấy tử số từ file 04 thì mẫu số phải cắt từ 07/10 |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Một lượt = một cặp người × video. Xem hết = phần đã phát, gộp đoạn trùng, đạt ít nhất 90% độ dài (bỏ 6 video không có độ dài) | 41,1% cặp (2.033 / 4.951). 197 người xem hết ít nhất 1 video | (a) Có sự kiện `video_ended`. (b) Đơn vị là mỗi lần mở video. (c) Cộng thẳng các đoạn, không gộp trùng | (a) 40,0% cặp (1.981). (b) 22,2% trên 9.679 lần mở. (c) 42,2% cặp, và 947 cặp ra quá 100% độ dài | `video_ended` nói sai ở hai chiều: 63 cặp có `ended` mà mới xem dưới 50% (28 cặp trong đó tua tới gần cuối), 152 cặp xem đủ 90% mà không có `ended`. Đếm theo lần mở thì mỗi lần mở lại để xem tiếp bị tính là một lượt "chưa xem hết", và 59,9% lần mở không phát giây nào. Ngưỡng ít ảnh hưởng: 80% ra 42,3%, 95% ra 39,5% |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Đã viết ít nhất một ý (có bản viết trong 07 hoặc sự kiện `so_hieu_bai_reviewed`), chia cho người hoạt động từ 17/11 | 8,4% (26 / 310) | (a) Chỉ cần mở tab sổ. (b) Mẫu số là tổng tài khoản hoặc người hoạt động toàn bộ | (a) 37,1% (115 / 310). (b) Viết ≥1 ý: 1,2% trên 2.089 tài khoản; 3,9% trên 670 người hoạt động | Mở tab chưa phải dùng: 89 trong 115 người mở sổ chưa viết ý nào. Sổ ra mắt 17/11, nên chia cho người chưa từng có cơ hội thấy nó là không công bằng với tính năng mới. Viết lại sau nhận xét (nhờ nhận xét ≥2 lần): 17 người, 5,5% |
| N5 | Thế nào là quay lại | Đếm số ngày khác nhau có hành động học. Quay lại = có ít nhất 2 ngày | 59,4% (398 / 670) | Đếm số phiên `session_started` trong file 02. Quay lại = ít nhất 2 phiên | 49,3% (330 / 670) | Số phiên thiếu dữ liệu: 94 người hoạt động không có phiên nào trong file 02 (92 thuộc đợt K4, 75 người chỉ hoạt động trước 25/09, khi file 02 chưa ghi). 94 người có tối đa 1 phiên nhưng học ít nhất 2 ngày, khớp với việc mở app một lần rồi để tab. Trung vị: 1 phiên nhưng 2 ngày học mỗi người |

Retention theo tuần cho đợt AI20K (dùng định nghĩa N5): tuần 0 là 7 ngày tính từ hành động học đầu tiên. Mẫu số chỉ gồm người đã đủ thời gian quan sát trước khi data dừng ngày 30/11.

| Tuần | Mẫu số đủ thời gian | Có hành động học trong tuần | % |
|---:|---:|---:|---:|
| 1 | 431 | 159 | 36,9 |
| 2 | 314 | 112 | 35,7 |

Nếu không cắt mẫu số theo thời gian quan sát, tuần 3 chỉ còn 9,8%. Con số đó sai, vì phần lớn người học bắt đầu sau 09/11 nên chưa thể có tuần 3.

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp 9 / 10. Những trường hợp lệch và vì sao:

10 cặp lấy ngẫu nhiên (hạt giống 20) trong [analysis/out/kiem_tay_10_cap.csv](analysis/out/kiem_tay_10_cap.csv), dấu vết đầy đủ trong [kiem_tay_10_cap_dau_vet.csv](analysis/out/kiem_tay_10_cap_dau_vet.csv). Đọc từng dòng rồi tự kết luận trước khi xem cột luật.

| Cặp | Đọc dấu vết thấy gì | Tự kết luận | Luật R2 | Khớp |
|---|---|---|---|---|
| HV4056A5 · d02-r2-v02 | Chỉ có 1 dòng `video_opened` | Không xem | Không | Có |
| HV2A62F3 · d02-r2-v01 | Phát liền 0 tới 352,7 giây, có `video_ended`; từ giây 182 trở đi nhiều đoạn được gửi với `hidden`, 7 giây cuối gửi lúc 16:22, sau 7 tiếng | Xem hết, nhưng phần lớn chạy khi tab bị ẩn | Có | Có |
| HV12BE81 · d08-r1-v03 | Mở, 3 lần gửi đều trống | Không xem | Không | Có |
| HV00CEC1 · d09-r2-v01 | Xem qua 4 buổi, tua tới lui nhiều; gộp lại phủ 0 tới 211,8 trên 262,2 giây (81%), chưa bao giờ tới 50 giây cuối | Không xem hết | Không | Có |
| HVDB5201 · d02-r2-v01 | 0 tới 182,3 trên 352,7 giây (52%), rồi chỉ còn các lần gửi trống | Không xem hết | Không | Có |
| HV319E64 · d03-r2-v03 | Chỉ có `video_opened` | Không xem | Không | Có |
| HVFEDBBB · d03-r2-v01 | Mở 3 lần, không phát giây nào | Không xem | Không | Có |
| HV2FBEA3 · d12-r1-v06 | Ghi đã phát đủ 0 tới 241,6 giây ở tốc độ 1×, có `video_ended`, nhưng từ lúc mở (15:51:20) tới lúc hết (15:53:50) chỉ 150 giây | Không tin là xem hết: 241 giây nội dung không thể phát trong 150 giây ở tốc độ 1× | Có | **Không** |
| HVDB5201 · d06-r1-v01 | 0 tới 311,4 trên 321,0 giây (97%) trong 7 phút, không có `video_ended` | Xem hết, thiếu 10 giây cuối | Có | Có |
| HV365409 · d07-r2-v01 | 0 tới 309,4 giây, có `video_ended` | Xem hết | Có | Có |

Bài học từ 10 cặp: 4 cặp chỉ mở mà không phát, dễ kết luận. Ba cặp khó cho thấy ba kiểu sai khác nhau của dấu vết: đoạn phát khi tab bị ẩn vẫn được tính (HV2A62F3), dấu vết ghi nhiều giây hơn thời gian thực trôi qua (HV2FBEA3), và `video_ended` vắng mặt dù đã xem 97% (HVDB5201). Luật R2 bắt đúng trường hợp thứ ba nhưng không bắt được hai trường hợp đầu. Có thể thêm một bước kiểm: nếu tổng giây đã phát lớn hơn thời gian thực từ lúc mở cộng một khoảng dung sai thì không tính là xem hết. Chạy thử trên toàn bộ: 265 trong 2.033 cặp được luật R2 tính là xem hết (13,0%) có số giây đã phát (sau khi gộp) vượt khoảng thời gian từ dấu vết đầu tới lần gửi cuối hơn 30 giây, dù tốc độ phát ghi là 1×. Có thể do đồng hồ máy người học lệch, hoặc trình phát gửi đoạn chưa phát thật; data không đủ để phân biệt. Nhóm chưa đổi luật, nhưng nếu bỏ các cặp này thì tỷ lệ xem hết giảm từ 41,1% xuống khoảng 35,7% (1.768/4.951).

## Đối chiếu với AI (Bước 4)
Công cụ: ChatGPT (bản Free, trên web), đã tắt "Improve the model for everyone" trước khi hỏi, ngày 3/12/2026. Gửi kèm `03_videos.csv` và `04_video_events.csv`. File `05_tutor_chat.csv` không gửi được vì tài khoản Free hết lượt đính kèm, nên câu 2 được hỏi khi ChatGPT không có file chat.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):

  > Nếu hiểu “xem hết video” = có sự kiện video_ended, thì trong dữ liệu:
  >
  > Có 5.063 lượt người học mở video.
  > Có 2.001 lượt người học xem đến hết video.
  > Tỷ lệ xem hết = 2.001 / 5.063 ≈ 39,52%.
  >
  > 👉 Khoảng 39,5% lượt xem video được xem hết.
  >
  > Lưu ý: đây là tỷ lệ theo lượt người học–video, không phải 39,5% số người học. Nếu bạn muốn, tôi có thể tính tiếp “bao nhiêu % học viên xem hết toàn bộ khóa học / toàn bộ 130 video” từ 2 file này.

- Số của chúng tôi: 41,1% cặp người × video được xem hết (2.033/4.951), theo luật phần đã phát sau khi gộp đoạn trùng đạt ít nhất 90% độ dài (N3). Chỉ tính cặp đã phát ít nhất 1 giây thì 69,0%.
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào: Chạy lại cách của ChatGPT ra đúng 2.001/5.063, nên AI tính không sai phép đếm. Khác nhau ở hai lựa chọn:
  1. Không lọc tài khoản. 5.063 cặp gồm cả `dev` và `labcoach-k3`; bỏ hai nhóm này còn 4.982 cặp (4.951 cặp có độ dài video). AI không hỏi dữ liệu có tài khoản test hay không.
  2. Lấy `video_ended` làm "xem hết". Sự kiện này sai cả hai chiều: 63 cặp có `video_ended` nhưng mới phát dưới 50% (28 cặp do tua tới cuối), và 152 cặp đã phát từ 90% trở lên mà không có `video_ended`. Hai lỗi bù trừ một phần nên số của AI chỉ thấp hơn 1,6 điểm, trùng hợp chứ không phải vì cách đo đúng.

  Theo tiêu chí "số có đo đúng hành vi xem hay không", số của nhóm đúng hơn vì dựa trên phần đã phát thật và đã bỏ tài khoản test. Điểm AI làm tốt: tự ghi rõ đơn vị là lượt người học × video, không phải % số người học. Cả hai số đều chưa xử lý đoạn phát khi tab bị ẩn, và chưa loại 265 cặp phát nhiều giây hơn thời gian thực (xem phần kiểm tay).

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:

  > Trong 2 file bạn đã gửi (03_videos.csv và 04_video_events.csv), mình không có dữ liệu về sự kiện sử dụng “trợ giảng AI”.
  >
  > File 04_video_events.csv chỉ ghi 4 loại sự kiện:
  >
  > video_opened
  > video_segments_flushed
  > video_seeked
  > video_ended
  >
  > Vì vậy không thể tính chính xác % người học dùng trợ giảng AI từ 2 file này.
  >
  > Nếu bạn có file chứa log như ai_tutor_opened, ai_chat, ai_question,... thì gửi mình file đó, mình sẽ tính ngay:
  >
  > % người học dùng trợ giảng AI = số học viên có ít nhất 1 lần dùng AI / tổng số học viên × 100%.

- Số của chúng tôi: 39,9% người hoạt động (267/670) gửi ít nhất 1 tin không phải câu bấm nút; tính cả tin bấm nút là 44,3% (297/670).
- Khác ở đâu, vì sao: AI không bịa số khi thiếu file, điểm này đúng. Nhưng công thức nó đề xuất lấy mẫu số là "tổng số học viên" và đếm "ít nhất 1 lần dùng AI". Theo công thức đó, trên 2.089 tài khoản người học sau lọc thì ra 14,2% (297/2.089), thấp hơn ba lần số của nhóm, vì hơn 1.400 tài khoản (2.089 trừ 670) không có hành động học nào. Công thức đó cũng tính cả tin do app tự điền khi bấm nút là "dùng AI". Nhóm chọn mẫu số là người hoạt động (N2) và tách tin bấm nút, vì câu hỏi là trong số người thật sự học thì bao nhiêu người tự hỏi AI.

### Đối chiếu bổ sung với Codex

Câu hỏi: “Bao nhiêu % người học dùng trợ giảng AI?” Codex đọc trực tiếp file 01, 02, 04, 05, 07 và 08 trong workspace và tính bằng Python. Câu trả lời của Codex:

> Có 299 trong 2.115 tài khoản gửi ít nhất một tin cho AI, tương đương 14,1%. Sau khi loại nhóm dev và labcoach-k3, có 297 trong 2.089 tài khoản gửi tin, tương đương 14,2%. Nếu lấy 670 người có hành động học làm mẫu số, tỷ lệ là 297/670, tương đương 44,3%. Các tỷ lệ này tính cả tin do nút tự điền.

So với lựa chọn của nhóm (267/670, 39,9%), phép đếm 297/670 tính thêm người chỉ gửi tin có tiền tố nút. Luật nhận theo tiền tố còn bỏ sót một số câu do nút Sổ hiểu bài sinh ra và câu chép gợi ý, nên 267 là xấp xỉ theo luật đang dùng. Codex có thể đọc toàn bộ file cần thiết trong workspace. Đây là lượt tính của cùng trợ lý đã tham gia chỉnh bài, do đó là phép đối chiếu có thể kiểm lại bằng mã chứ không phải đánh giá độc lập.

## Dashboard (Bước 5)

**Ảnh dashboard:** [dashboard/dashboard.png](dashboard/dashboard.png) · **Nguồn:** [dashboard/dashboard.html](dashboard/dashboard.html), gồm ảnh và bảng tổng hợp; code dựng ảnh ở [analysis/dashboard.py](analysis/dashboard.py) và [analysis/dashboard_b.py](analysis/dashboard_b.py). Không có data gốc hay chữ người học trong ảnh.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Người học hoạt động | 670 (từ 07/10, khi đủ file ghi: 591) | Có ít nhất 1 hành động học trong cả giai đoạn | 2.089 tài khoản người học sau lọc | Output |
| Activation 7 ngày | 26,0% (159/612) | Xem hết ít nhất 1 video trong 7 ngày kể từ hành động học đầu tiên | Người hoạt động có ngày bắt đầu đến hết 24/11 | Gần outcome |
| Video được xem hết | 41,1% (2.033/4.951); chỉ tính cặp đã phát: 69,0% (2.033/2.945) | Cặp người × video có phần đã phát (gộp đoạn trùng) đạt ít nhất 90% độ dài | Mọi cặp người × video có mở | Gần outcome |
| Quay lại tuần 1 (AI20K) | 36,9% (159/431); tuần 2: 35,7% (112/314) | Có hành động học trong tuần thứ 1 sau tuần bắt đầu | Người AI20K đủ thời gian quan sát | Output |
| North Star: xem hết ít nhất 1 video trong tuần | 21,1% (51/242) tuần 23–29/11; tuần trước 46,2% (92/199) | Người có ít nhất 1 video xem hết trong tuần | Người hoạt động trong tuần đó | Outcome |
| Tự viết lại ý trong sổ | 8,4% (26/310); mở sổ 37,1% (115/310) | Viết ít nhất 1 ý chính trong Sổ hiểu bài | Người hoạt động từ 17/11 | Outcome |

Thẻ dùng trợ giảng AI không đưa lên phần A để giữ đủ 6 thẻ. Nếu cần: 39,9% người hoạt động (267/670) gửi ít nhất 1 tin không phải câu bấm nút; tính cả tin bấm nút là 44,3% (297/670).

Trong số 297 người có gửi tin, luật đếm mọi lượt tương tác tính cả `bam_nut` và `coc_loc`. Với số 267, bộ lọc chỉ loại hai mẫu câu do nút tự điền, nên vẫn tính tin cộc lốc và có thể giữ cả câu chép gợi ý. Khi đo người tự hỏi để học, nhóm sẽ tính các nhãn `tu_hoi`, `hoi_sau`, `neu_y_rieng`. Mẫu 300 tin cho biết phân bố nhãn trong mẫu; muốn tính tỷ lệ người theo luật này trên 670 người cần gắn nhãn phần chat còn lại.

### B. Theo tính năng
Ảnh từng biểu đồ ở `dashboard/parts/`, vẽ bằng [analysis/dashboard_b.py](analysis/dashboard_b.py). Ảnh ghép đủ ba phần: [dashboard/dashboard.png](dashboard/dashboard.png). Biểu đồ thứ tư cho Trợ giảng AI là phân bố nhãn A trên mẫu 300 tin ([B4_nhan_A.png](dashboard/parts/B4_nhan_A.png)), làm ở Chặng 3.

- **Video:** [B1_video_bo_do.png](dashboard/parts/B1_video_bo_do.png). Ở mỗi vị trí trong video, tỷ lệ cặp người × video có một đoạn phát bao phủ vị trí đó. Người học có thể tua, nên đây là dấu vết phát tại vị trí, chưa chứng minh thời điểm bỏ xem. Tính trên 2.945 cặp có phát ít nhất 1 giây; 2.006 cặp mở mà không phát giây nào được ghi chú riêng trên hình.
- **Trợ giảng AI:** [B2_ai_vi_tri.png](dashboard/parts/B2_ai_vi_tri.png). Mỗi chấm là một tin, trục ngang là phút trong video lúc hỏi, trục dọc là ngày học. Có 1.340 tin ghi được vị trí: 865 tin tự viết và 475 tin bấm nút, tô hai màu.
- **Sổ hiểu bài:** [B3_so_hieu_bai.png](dashboard/parts/B3_so_hieu_bai.png). Số người mỗi ngày mở sổ, được nhận xét và nhờ nhận xét lại, từ 17/11. Cả giai đoạn có 115 người mở sổ và 25 người được Snoop nhận xét.

### C. Phân nhóm người dùng (điền ở Chặng 4)

Chi tiết ở [4-segments.md](4-segments.md). Trên 670 người hoạt động: Ghé qua (dưới 3 ngày) 393 người, 58,7%; Học đều (từ 3 ngày, dưới 5 tin tự viết) 234 người, 34,9%; Học chủ động (từ 3 ngày và từ 5 tin tự viết) 43 người, 6,4%. Ba nhóm khác nhau rõ nhất ở việc trả lời bạn học AI: 5,9%, 8,1% và 51,2% số người có ít nhất một lần trả lời.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | 40,5% cặp người × video (2.006/4.951) mở mà không phát giây nào. Trong các cặp có phát, 69,0% xem hết, và có thể dùng biểu đồ vị trí đã phát để tìm những phần ít được phát | Có thể người học mở video để xem danh sách hay tìm bài rồi chuyển đi, hoặc app tự mở lại bài cũ khi vào (lúc dùng thử, app tự khôi phục bài đang học dở) | Thêm một sự kiện phân biệt người học tự bấm mở với app tự mở lại. Đo lại tỷ lệ "mở không phát" sau khi tách |
| 2 | Sổ hiểu bài: 115 người mở nhưng chỉ 26 người viết (8,4% người hoạt động từ 17/11). Ngày 27/11 có 45 người mở sổ, phần lớn không viết | Mở sổ dễ, viết lại một ý bằng lời mình tốn công; sổ chưa nhắc đúng lúc người vừa xem xong một phần | Thử nhắc viết một ý ngay khi người học xem hết phần chứa ý đó. Đo % người mở sổ có viết, trước và sau khi thử |
| 3 | Trong các cặp đã phát, người có tự hỏi AI xem hết 75,4% (1.330/1.763), người không hỏi 59,5% (703/1.182). Nhóm Học chủ động có 51,2% người trả lời bạn học AI, hai nhóm kia 5,9% và 8,1% | Người đang học thật thì vừa hỏi vừa xem hết; chưa nói được AI làm người học xem hết | Kiểm giả thuyết 1 bằng cách so cùng một người: video có hỏi AI so với video không hỏi |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?

- Giả thuyết 1 (tự hỏi AI thì xem hết nhiều hơn): đúng chiều (insight 3), nhưng chưa đủ data để nói nhân quả.
- Giả thuyết 2 (viết sổ thì quay lại nhiều hơn): chưa đủ chứng cứ về quay lại sau khi viết, vì phép so sánh đếm mọi ngày học từ 17/11, kể cả trước khi viết. Người viết sổ có ít nhất 2 ngày học là 73,1% (19/26), người chỉ mở là 75,3% (67/89).
- Giả thuyết 3 (hỏi AI dồn vào vài ngày đầu khi nội dung mở): đúng một phần. 44,0% tin chat của đợt AI20K rơi vào 3 ngày đầu, so với 38,1% lượt mở video.

## Kiểm tra lại sau khi sửa

Activation và North Star dùng thời điểm đầu tiên các đoạn phát tích lũy đạt 90% độ dài, thay cho lần ghi cuối. Dòng ôn tập không có bản viết không được tính là người viết. Biểu đồ video đếm các cặp có đoạn phát tại từng vị trí, kể cả các lượt tua. File HTML nguồn chứa các bảng tổng hợp và biểu đồ trong dashboard.

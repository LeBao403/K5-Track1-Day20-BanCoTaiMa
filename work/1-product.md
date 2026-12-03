# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| | | | |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao:

## Core Action Card (Bước 2)

**Core job của người học:**

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | | | |
| Xem video | | | |
| Trợ giảng AI | | | |
| Sổ hiểu bài | | | |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action … thường xảy ra …, vì …. Vì vậy nhịp đo hợp là …, không phải ….

**Quan sát từ `04_video_events.csv`** (lần mở video, sau khi bỏ `dev` và `labcoach-k3`; code: [analysis/nhip.py](analysis/nhip.py)):

- Nội dung được mở theo lịch ngày học. Ở đợt AI20K, ngày sớm nhất có người mở nội dung ngày học 3 là 10/11, ngày học 5 là 11/11, ngày học 6 là 12/11, ngày học 7 là 13/11, ngày học 8 là 15/11. Mỗi ngày học lộ ra gần như đúng một ngày lịch, rồi được xem dồn quanh ngày đó: với ngày học 3 đến 10, 46% tới 79% lượt mở rơi vào 3 ngày đông nhất.
- Lượng người dồn theo đợt chứ không rải đều. Số người mở video mỗi ngày lên 172 ngày 09/11 và 184 ngày 10/11, xuống còn 32 tới 54 người mỗi ngày trong tuần 18/11 đến 26/11, rồi bật lên 113 ngày 27/11, cũng là ngày đông nhất của nội dung ngày học 14 và 15.
- Một người không vào hằng ngày. Trong một tuần, trung vị là 1 đến 2 ngày có mở video (trung bình 1,7 đến 2,1 ngày).
- Hai đợt có nhịp khác nhau. Đợt AI20K mở nhiều nhất vào thứ Hai (24,1% lượt mở), cuối tuần chiếm 18,4%. Đợt K4 có 81,7% lượt mở rơi vào thứ Ba đến thứ Năm, và 62,8% trong khung 6 đến 11 giờ sáng. Có thể K4 mở video ngay trong giờ lớp, nhưng data không có lịch lớp nên đây mới là giả thuyết.

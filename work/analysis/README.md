# analysis/

Code tính số cho Chặng 1 đến Chặng 4. Chạy từ thư mục gốc repo, cần Python, pandas và matplotlib:

```
python work/analysis/nga_re.py       # lọc tài khoản, 5 ngã rẽ, retention, mẫu kiểm tay
python work/analysis/nhip.py         # quan sát nhịp (Chặng 1, Bước 3)
python work/analysis/dashboard_b.py  # 3 biểu đồ phần B của dashboard
python work/analysis/mau_chang3.py   # mẫu 50 tin (dựng bộ B) và 300 tin (chạy model)
python work/analysis/phan_nhom.py    # phân nhóm người học, ứng viên pro user (Chặng 4)
python work/analysis/metrics.py      # bộ metric, North Star theo tuần, kiểm 3 giả thuyết
python work/analysis/nhan_ket_qua.py # biểu đồ nhãn A (B4), kiểm lại giả thuyết 1 bằng nhãn
python work/analysis/dashboard.py    # ghép dashboard.png (chạy sau dashboard_b.py, nhan_ket_qua.py, phan_nhom.py)
```

- `common.py`: đọc data, luật lọc tài khoản (`FILTERS`), luật nhận tin bấm nút, cách gộp đoạn video trùng.
- `out/nga_re_output.md`: toàn bộ bảng số của `nga_re.py`.
- `out/video_drop_curve.csv`, `out/notebook_daily.csv`, `out/retention_weekly_ai20k.csv`: bảng tổng hợp cho dashboard.
- `out/kiem_tay_10_cap.csv` và `out/kiem_tay_10_cap_dau_vet.csv`: 10 cặp người × video chọn ngẫu nhiên (hạt giống 20) và toàn bộ dấu vết của chúng, để kiểm tay ở Bước 4.
- `../dashboard/parts/B1_video_bo_do.png`, `B2_ai_vi_tri.png`, `B3_so_hieu_bai.png`: ảnh do `dashboard_b.py` vẽ.
- `../3-labeling/mau_50_codebook_B.csv`, `mau_300_model.csv`: mã tin của hai mẫu do `mau_chang3.py` lấy.
- `out/phan_nhom_output.md`: bảng cỡ nhóm, so sánh ba tính năng, ứng viên pro user, độ nhạy ngưỡng.
- `out/nhan_ket_qua_output.md`, `../dashboard/parts/B4_nhan_A.png`: kết quả Bước 7 Chặng 3.
- `out/metrics_output.md`, `out/north_star_tuan.csv`: số của bộ metric và 3 giả thuyết.
- `../dashboard/dashboard.png`: dashboard đủ phần A, B, C do `dashboard.py` ghép.
- `out/phan_nhom_nguoi_hoc.csv`: mỗi người hoạt động một dòng, kèm số đếm hành vi và nhóm.

Các file trong `out/` chỉ có số tổng hợp, mã người học và dấu vết video, không có chữ của người học.

"""Ghep dashboard: A (6 the KPI), B (3 anh tu dashboard_b.py, 1 anh tu nhan_ket_qua.py), C (phan nhom).

Can chay truoc: dashboard_b.py, nhan_ket_qua.py, phan_nhom.py. So tren the lay tu metrics.py, nga_re.py
(ghi tay vao CARDS de the doc duoc trong 30 giay; nguon ghi o 2-metrics-dashboard.md).

Chay:  python work/analysis/dashboard.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import pandas as pd
from common import ROOT, OUT

DASH = ROOT / "work" / "dashboard"
BLUE, ORANGE, GREEN = "#257de0", "#f47230", "#00b894"
TEXT, TEXT2, GRID, CARD = "#191919", "#666666", "#e6e6e6", "#f6f7f9"
plt.rcParams.update({"font.family": "Segoe UI", "font.size": 10})

# (tieu de, con so, dinh nghia + mau so, so voi gi, loai)
CARDS = [
    ("Người học hoạt động", "670", "Có ≥1 hành động học · trên 2.089 tài khoản người học", "Từ 07/10 (đủ file ghi): 591", "output"),
    ("Activation 7 ngày", "26,0%", "Xem hết ≥1 video trong 7 ngày đầu · 159/612", "Mẫu số: bắt đầu đến hết 24/11", "gần outcome"),
    ("Video được xem hết", "41,1%", "Cặp người × video đạt ≥90% (gộp đoạn trùng) · 2.033/4.951", "Chỉ tính cặp đã phát: 69,0%", "gần outcome"),
    ("Quay lại tuần 1 (AI20K)", "36,9%", "Có hành động học ở tuần 1 · 159/431 người đủ thời gian", "Tuần 2: 35,7% (112/314)", "output"),
    ("North Star · xem hết ≥1 video/tuần", "21,1%", "Tuần 23–29/11 · 51/242 người hoạt động", "Tuần 16–22/11: 46,2% (92/199)", "outcome"),
    ("Tự viết lại ý trong sổ", "8,4%", "Viết ≥1 ý · 26/310 người hoạt động từ 17/11", "Mở sổ: 37,1% (115/310)", "outcome"),
]

fig = plt.figure(figsize=(16, 21), facecolor="white")
fig.text(0.03, 0.985, "Preclass · dashboard (data 10/09 đến 01/12/2026)", fontsize=18, fontweight="bold", color=TEXT, va="top")
fig.text(0.03, 0.972, "Đã bỏ nhóm dev và labcoach-k3. Mọi tỷ lệ ghi kèm tử số / mẫu số.", fontsize=10, color=TEXT2, va="top")

# ---- A ----
fig.text(0.03, 0.955, "A. Tổng quan", fontsize=14, fontweight="bold", color=TEXT, va="top")
w, h, gap, top = 0.30, 0.075, 0.017, 0.94
for i, (t, num, d, cmp, kind) in enumerate(CARDS):
    col, row = i % 3, i // 3
    x, y = 0.03 + col * (w + gap), top - (row + 1) * h - row * gap
    ax = fig.add_axes([x, y, w, h])
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_facecolor(CARD)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.text(0.04, 0.84, t, fontsize=11, color=TEXT2, transform=ax.transAxes, va="top")
    ax.text(0.04, 0.58, num, fontsize=24, fontweight="bold", color=TEXT, transform=ax.transAxes, va="top")
    ax.text(0.96, 0.84, kind, fontsize=9, color=GREEN if "outcome" in kind else TEXT2,
            transform=ax.transAxes, va="top", ha="right", fontweight="bold")
    ax.text(0.04, 0.24, d, fontsize=8.5, color=TEXT2, transform=ax.transAxes, va="top")
    ax.text(0.04, 0.10, "So với: " + cmp, fontsize=8.5, color=TEXT2, transform=ax.transAxes, va="top")

# ---- B ----
fig.text(0.03, 0.765, "B. Theo tính năng", fontsize=14, fontweight="bold", color=TEXT, va="top")
imgs = [("B1_video_bo_do", [0.03, 0.555, 0.46, 0.20]),
        ("B2_ai_vi_tri", [0.51, 0.545, 0.46, 0.215]),
        ("B3_so_hieu_bai", [0.03, 0.335, 0.46, 0.20]),
        ("B4_nhan_A", [0.51, 0.335, 0.46, 0.20])]
for name, rect in imgs:
    ax = fig.add_axes(rect)
    ax.imshow(mpimg.imread(DASH / "parts" / f"{name}.png"))
    ax.axis("off")

# ---- C ----
fig.text(0.03, 0.315, "C. Phân nhóm người dùng (670 người hoạt động)", fontsize=14, fontweight="bold", color=TEXT, va="top")
U = pd.read_csv(OUT / "phan_nhom_nguoi_hoc.csv")
order = ["1. Ghé qua", "2. Học đều", "3. Học chủ động"]
g = U.groupby("nhom")
n = g.size().reindex(order)
metrics = {
    "% có trả lời bạn học AI": g.tra_loi_ban_hoc.apply(lambda s: (s > 0).mean() * 100).reindex(order),
    "% video đã mở được xem hết": (g.video_xem_het.sum() / g.video_mo.sum() * 100).reindex(order),
}
nb = U[U.hd_tu_17_11]
metrics["% viết sổ (hoạt động từ 17/11)"] = nb.groupby("nhom").so_viet.apply(lambda s: (s > 0).mean() * 100).reindex(order)

ax = fig.add_axes([0.14, 0.06, 0.32, 0.21])
labels = [f"{o[3:]}\n{n[o]} người ({n[o] / n.sum() * 100:.1f}%)" for o in order]
ax.barh(labels[::-1], n.values[::-1], color=BLUE, height=0.55)
for i, v in enumerate(n.values[::-1]):
    ax.text(v + 5, i, str(v), va="center", fontsize=10, color=TEXT)
ax.set_title("Cỡ nhóm", loc="left", fontsize=12, fontweight="bold", color=TEXT)
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(colors=TEXT2)

ax = fig.add_axes([0.54, 0.06, 0.42, 0.21])
xs = range(len(metrics))
cols = ["#9bbfe8", BLUE, "#0b4a8f"]
for j, o in enumerate(order):
    vals = [metrics[k][o] for k in metrics]
    ax.bar([x + (j - 1) * 0.26 for x in xs], vals, width=0.24, color=cols[j], label=o[3:])
    for x, v in zip(xs, vals):
        ax.text(x + (j - 1) * 0.26, v + 1, f"{v:.0f}", ha="center", fontsize=8.5, color=TEXT)
ax.set_xticks(list(xs)); ax.set_xticklabels(list(metrics), fontsize=9, color=TEXT2)
ax.set_ylabel("%", color=TEXT2)
ax.set_title("Ba nhóm dùng tính năng khác nhau thế nào (chỉ số không dùng để chia nhóm)", loc="left", fontsize=12, fontweight="bold", color=TEXT)
ax.legend(frameon=False, fontsize=9, loc="upper right")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color=GRID); ax.set_axisbelow(True)
fig.text(0.03, 0.025, "Nhóm: Ghé qua = dưới 3 ngày học · Học đều = từ 3 ngày, dưới 5 tin tự viết · Học chủ động = từ 3 ngày và từ 5 tin tự viết. "
         "Code: work/analysis/ (metrics.py, nga_re.py, dashboard_b.py, nhan_ket_qua.py, phan_nhom.py).", fontsize=9, color=TEXT2)

fig.savefig(DASH / "dashboard.png", dpi=110)
print("Da ghi", DASH / "dashboard.png")

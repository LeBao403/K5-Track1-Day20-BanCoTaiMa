"""Dashboard phan B: ba bieu do theo tinh nang. Ghi PNG vao work/dashboard/parts/.

Chay:  python work/analysis/dashboard_b.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from common import *

PARTS = ROOT / "work" / "dashboard" / "parts"
PARTS.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE = "#257de0", "#f47230"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "Segoe UI", "font.size": 10, "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
})
KEEP = keep_ids()


def vn(n):
    return f"{n:,}".replace(",", ".")


def title(ax, t, sub):
    ax.set_title(t, loc="left", fontsize=12, fontweight="bold", color=TEXT, pad=22)
    ax.text(0, 1.02, sub, transform=ax.transAxes, fontsize=9, color=TEXT2, va="bottom")


# ---- B1. Video: nguoi hoc bo do o dau ---------------------------------------
pairs = pair_table()
pk = pairs[pairs.ma_hv.isin(KEEP) & pairs.dur.notna() & (pairs.union_sec > 0)]
xs = list(range(0, 101, 5))
ys = []
for x in xs:
    reached = pk.apply(
        lambda row: any(start <= row.dur * x / 100 <= end for start, end in row.segs),
        axis=1,
    )
    ys.append(100 * reached.mean())
pd.DataFrame({"vi_tri_pct": xs, "so_cap": [round(y * len(pk) / 100) for y in ys], "tong_cap": len(pk)}).to_csv(OUT / "video_drop_curve.csv", index=False)
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(xs, ys, color=BLUE, lw=2, marker="o", ms=4)
for x in (10, 50, 90, 100):
    y = ys[xs.index(x)]
    ax.annotate(f"{y:.0f}%", (x, y), textcoords="offset points", xytext=(0, 8),
                ha="center", fontsize=9, color=TEXT)
ax.set_xlabel("Vị trí trong video (% độ dài)")
ax.set_ylabel("% cặp có đoạn phát tại vị trí")
ax.set_ylim(0, 105)
title(ax, "Video: vị trí nào được phát",
      f"Mẫu số: {vn(len(pk))} cặp người × video có phát ít nhất 1 giây. "
      f"Thêm {vn(int(((pairs.ma_hv.isin(KEEP)) & pairs.dur.notna() & (pairs.union_sec == 0)).sum()))} cặp mở mà không phát giây nào, không vẽ ở đây.")
fig.tight_layout()
fig.savefig(PARTS / "B1_video_bo_do.png", dpi=160)
plt.close(fig)

# ---- B2. Tro giang AI: hoi o doan nao cua bai --------------------------------
c = C[C.ma_hv.isin(KEEP) & C.vi_tri_trong_video_giay.notna() & C.ngay_hoc.notna()].copy()
c["phut"] = c.vi_tri_trong_video_giay / 60
fig, ax = plt.subplots(figsize=(8, 4.8))
for lab, m, col in [("Tự viết", ~c.bam_nut, BLUE), ("Bấm nút (app tự điền)", c.bam_nut, ORANGE)]:
    d = c[m]
    ax.scatter(d.phut, d.ngay_hoc, s=14, color=col, alpha=0.55, edgecolors="white",
               linewidths=0.4, label=f"{lab}: {vn(len(d))} tin")
c.groupby(["ngay_hoc", "phut", "bam_nut"]).size().rename("so_tin").reset_index().to_csv(OUT / "chat_vi_tri_tong_hop.csv", index=False)
ax.set_xlabel("Vị trí trong video khi gửi tin (phút)")
ax.set_ylabel("Ngày học")
ax.invert_yaxis()
ax.legend(frameon=False, loc="lower right", fontsize=9)
title(ax, "Trợ giảng AI: người học hỏi ở đoạn nào của bài",
      f"Mỗi chấm là một tin gửi AI có ghi vị trí. {vn(len(c))} trên {vn(int(C.ma_hv.isin(KEEP).sum()))} tin (sau lọc tài khoản).")
fig.tight_layout()
fig.savefig(PARTS / "B2_ai_vi_tri.png", dpi=160)
plt.close(fig)

# ---- B3. So hieu bai tu 17/11 ------------------------------------------------
ne = NE[NE.ma_hv.isin(KEEP)]
days = pd.date_range("2026-11-17", "2026-11-30").date
op = ne[ne.su_kien == "so_hieu_bai_opened"].groupby(ne.t.dt.date).ma_hv.nunique().reindex(days, fill_value=0)
rv = ne[ne.su_kien == "so_hieu_bai_reviewed"].groupby(ne.t.dt.date).ma_hv.nunique().reindex(days, fill_value=0)
rw = ne[(ne.su_kien == "so_hieu_bai_reviewed") & (ne.lan_nho_nhan_xet >= 2)].groupby(ne.t.dt.date).ma_hv.nunique().reindex(days, fill_value=0)
fig, ax = plt.subplots(figsize=(8, 4.2))
x = [d.strftime("%d/%m") for d in days]
for s, lab, col in [(op, "Mở sổ", BLUE), (rv, "Viết và được nhận xét", ORANGE), (rw, "Viết lại sau nhận xét", "#00b894")]:
    ax.plot(x, s.values, color=col, lw=2, marker="o", ms=4, label=lab)
ax.set_ylabel("Số người trong ngày")
ax.legend(frameon=False, loc="upper left", fontsize=9)
ax.tick_params(axis="x", labelsize=8)
tot_o, tot_w = ne[ne.su_kien == "so_hieu_bai_opened"].ma_hv.nunique(), ne[ne.su_kien == "so_hieu_bai_reviewed"].ma_hv.nunique()
title(ax, "Sổ hiểu bài từ ngày ra mắt 17/11",
      f"Cả kỳ: {tot_o} người mở sổ, {tot_w} người viết và được nhận xét. Một người có thể xuất hiện nhiều ngày.")
fig.tight_layout()
fig.savefig(PARTS / "B3_so_hieu_bai.png", dpi=160)
plt.close(fig)

# bang so cho phan B
pd.DataFrame({"mo_so": op, "duoc_nhan_xet": rv, "viet_lai": rw}).to_csv(OUT / "notebook_daily.csv")
print("Da ghi", list(PARTS.glob("*.png")))
print("B2 tin co vi tri:", len(c), "bam nut:", int(c.bam_nut.sum()))

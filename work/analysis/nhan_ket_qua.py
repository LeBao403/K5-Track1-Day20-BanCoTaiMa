"""Chang 3, Buoc 7: doc ket qua nhan tren mau 300 tin.

- Ve bieu do phan bo nhan A cho phan Tro giang AI cua dashboard (parts/B4_nhan_A.png).
- Kiem lai gia thuyet 1 bang nhan A: nguoi co tin muc cao (hoi_sau, neu_y_rieng) so voi
  nguoi chi co tin muc thap (coc_loc, ngoai_bai, bam_nut, dap_ngan), ty le xem het video.

Chay:  python work/analysis/nhan_ket_qua.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from common import *

PARTS = ROOT / "work" / "dashboard" / "parts"
LAB = pd.read_csv(ROOT / "work" / "3-labeling" / "labels.csv")
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "Segoe UI", "font.size": 10})

ORDER = [("coc_loc", 0), ("ngoai_bai", 0), ("bam_nut", 1), ("dap_ngan", 1),
         ("tu_hoi", 2), ("hoi_sau", 3), ("neu_y_rieng", 4)]
# mot mau, dam dan theo muc ICAP (sequential), muc 0 xam
SHADE = {0: "#b8b8b8", 1: "#a9cdf5", 2: "#5fa0ea", 3: "#257de0", 4: "#1556a3"}
lines = []


def out(s):
    print(s)
    lines.append(s)


# ---- Bieu do B4 ----
cnt = LAB.nhan_A.value_counts()
n = len(LAB)
fig, ax = plt.subplots(figsize=(8, 4.2))
names = [f"{k} (mức {lv})" for k, lv in ORDER]
vals = [int(cnt.get(k, 0)) for k, _ in ORDER]
ax.barh(names, vals, color=[SHADE[lv] for _, lv in ORDER], height=0.6)
for i, v in enumerate(vals):
    ax.text(v + 1.5, i, f"{v} ({100 * v / n:.1f}%)".replace(".", ","), va="center", fontsize=9, color=TEXT)
ax.invert_yaxis()
ax.set_xlim(0, max(vals) * 1.25)
ax.set_xlabel("Số tin", color=TEXT2)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
for s in ["left", "bottom"]:
    ax.spines[s].set_color(GRID)
ax.tick_params(colors=TEXT2)
ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
ax.set_title("Trợ giảng AI: tin người học ở mức chủ động nào (nhãn A)", loc="left",
             fontsize=12, fontweight="bold", color=TEXT, pad=22)
ax.text(0, 1.02, f"Mẫu ngẫu nhiên {n} tin (hạt giống 300), model gắn theo prompt v1. "
        "Mức càng cao màu càng đậm.", transform=ax.transAxes, fontsize=9, color=TEXT2, va="bottom")
fig.tight_layout()
fig.savefig(PARTS / "B4_nhan_A.png", dpi=150)
out(f"Da ghi {PARTS / 'B4_nhan_A.png'}")

# ---- Gia thuyet 1 kiem lai bang nhan A ----
lv = dict(ORDER)
m = LAB.merge(C[["ma_tin", "ma_hv"]], on="ma_tin")
m["muc"] = m.nhan_A.map(lv)
per = m.groupby("ma_hv").muc.max()
cao = set(per[per >= 3].index)          # co it nhat 1 tin hoi_sau / neu_y_rieng
tu_hoi = set(per[per == 2].index)       # cao nhat la tu_hoi
thap = set(per[per <= 1].index)         # chi co tin muc 0, 1

pairs = pair_table()
pp = pairs[pairs.ma_hv.isin(keep_ids()) & pairs.dur.notna() & (pairs.union_sec > 0)]
out(f"\nNguoi trong mau 300 tin: {len(per)}")
for ten, ids in [("co tin muc 3-4", cao), ("cao nhat la tu_hoi (muc 2)", tu_hoi), ("chi co muc 0-1", thap)]:
    g = pp[pp.ma_hv.isin(ids)]
    het = int((g.cov_union >= 0.9 - 1e-9).sum())
    out(f"- {ten}: {len(ids)} nguoi, cap da phat duoc xem het {het}/{len(g)} = {100 * het / max(len(g), 1):.1f}%")

(OUT / "nhan_ket_qua_output.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

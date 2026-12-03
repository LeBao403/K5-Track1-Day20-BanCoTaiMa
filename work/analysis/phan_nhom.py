"""Chang 4: phan nhom nguoi hoc va chon ung vien pro user.

Truc chia nhom (chi dung de chia, khong dung de ket luan):
  - do deu dan: so ngay co hanh dong hoc (nhu N2 o Chang 2)
  - muc chu dong voi AI: so tin tu viet co noi dung (bo tin bam nut, bo tin chep
    nguyen cau goi y tren slide, bo tin tra loi ban hoc AI, bo tin duoi 3 chu)
So sanh giua cac nhom bang cac chi so KHONG dung de chia: video xem het (R2),
tra loi ban hoc AI, tin bam nut, So hieu bai.

Chay:  python work/analysis/phan_nhom.py
"""
import re
import pandas as pd
from common import *

KEEP = keep_ids()
LEARN = pd.concat([
    V[V.su_kien == "video_opened"][["ma_hv", "t"]],
    C[["ma_hv", "t"]], NE[["ma_hv", "t"]], N[["ma_hv", "t"]],
], ignore_index=True)
LEARN = LEARN[LEARN.ma_hv.isin(KEEP)]
LEARN["ngay"] = LEARN.t.dt.date
days = LEARN.groupby("ma_hv").ngay.nunique().rename("so_ngay")
ACT = days.index


# ---- Tin chep nguyen cau goi y tren slide (khong co tien to nut) ---------------
def norm(s):
    return re.sub(r"[\s\"“”?.,!:]+", " ", str(s).lower()).strip()


btn = C[C.bam_nut & C.cau_hoc_vien_viet.str.lower().str.startswith("giải thích giúp")]
SUGGEST = set(btn.cau_hoc_vien_viet.str.split(":", n=1).str[1].map(norm)) - {""}

c = C[C.ma_hv.isin(KEEP)].copy()
c["chep_goi_y"] = ~c.bam_nut & c.cau_hoc_vien_viet.map(norm).isin(SUGGEST)
c["so_chu"] = c.cau_hoc_vien_viet.astype(str).str.split().str.len()
c["tu_viet"] = (c.kieu != "reply") & ~c.bam_nut & ~c.chep_goi_y & (c.so_chu >= 3)


def per_user(mask):
    return c[mask].groupby("ma_hv").size().reindex(ACT, fill_value=0)


U = pd.DataFrame(index=ACT)
U["so_ngay"] = days
U["tin_tu_viet"] = per_user(c.tu_viet)
U["tin_bam_nut"] = per_user(c.bam_nut | c.chep_goi_y)
U["tra_loi_ban_hoc"] = per_user(c.kieu == "reply")
pairs = pair_table()
pairs = pairs[pairs.ma_hv.isin(KEEP)]
U["video_mo"] = pairs.groupby("ma_hv").size().reindex(ACT, fill_value=0)
U["video_xem_het"] = pairs[pairs.cov_union >= 0.9].groupby("ma_hv").size().reindex(ACT, fill_value=0)
U["so_viet"] = N[N.hoc_vien_viet.notna()].groupby("ma_hv").size().reindex(ACT, fill_value=0)
U["so_mo"] = NE[NE.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size().reindex(ACT, fill_value=0)
last = LEARN.groupby("ma_hv").t.max()
U["hd_tu_17_11"] = last.reindex(ACT) >= NOTEBOOK_LAUNCH
U["dot"] = COHORT.reindex(ACT)
U["nhom_lop"] = GROUP.reindex(ACT)

NGAY_DEU, TIN_CHU_DONG = 3, 5


def seg(r):
    if r.so_ngay < NGAY_DEU:
        return "1. Ghé qua"
    if r.tin_tu_viet >= TIN_CHU_DONG:
        return "3. Học chủ động"
    return "2. Học đều"


U["nhom"] = U.apply(seg, axis=1)


def md(df):
    cols = [df.index.name or ""] + [str(x) for x in df.columns]
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for i, row in df.iterrows():
        out.append("| " + " | ".join([str(i)] + [str(v) for v in row.values]) + " |")
    return "\n".join(out)


LOG = []


def show(title, df):
    txt = md(df)
    print(f"\n### {title}\n\n{txt}")
    LOG.append(f"### {title}\n\n{txt}\n")


g = U.groupby("nhom")
n = g.size()
show("P1. Co nhom", pd.DataFrame({
    "so_nguoi": n, "pct_nguoi_hd": (n / len(U) * 100).round(1),
    "K4": g.dot.apply(lambda s: (s.str.startswith("K4")).sum()),
    "AI20K": g.dot.apply(lambda s: (s.str.startswith("AI20K")).sum()),
    "khac": g.dot.apply(lambda s: (s == "khac").sum()),
}).astype({"so_nguoi": int, "K4": int, "AI20K": int, "khac": int}))

nb = U[U.hd_tu_17_11]
gn = nb.groupby("nhom")
show("P2. So sanh ba tinh nang (chi so khong dung de chia nhom)", pd.DataFrame({
    "video_xem_het_tb": g.video_xem_het.mean().round(1),
    "video_xem_het_trung_vi": g.video_xem_het.median(),
    "pct_xem_het_tren_video_mo": (g.video_xem_het.sum() / g.video_mo.sum() * 100).round(1),
    "tin_bam_nut_tb": g.tin_bam_nut.mean().round(1),
    "pct_co_tra_loi_ban_hoc": (g.tra_loi_ban_hoc.apply(lambda s: (s > 0).mean()) * 100).round(1),
    "tra_loi_ban_hoc_tb": g.tra_loi_ban_hoc.mean().round(1),
    "nguoi_hd_tu_17_11": gn.size(),
    "pct_mo_so": (gn.so_mo.apply(lambda s: (s > 0).mean()) * 100).round(1),
    "pct_viet_so": (gn.so_viet.apply(lambda s: (s > 0).mean()) * 100).round(1),
}))

# Ung vien pro user: trong nhom hoc chu dong, xep theo tin tu viet roi so ngay
pro = U[U.nhom == "3. Học chủ động"].sort_values(["tin_tu_viet", "so_ngay"], ascending=False)
show("P3. 12 ung vien pro user dau bang", pro.head(12)[
    ["nhom_lop", "so_ngay", "tin_tu_viet", "tin_bam_nut", "tra_loi_ban_hoc",
     "video_mo", "video_xem_het", "so_mo", "so_viet"]])
show("P4. Nhom lop cua nhom hoc chu dong", pro.nhom_lop.value_counts().to_frame("so_nguoi"))

# Do nhay: doi nguong
rows = {}
for nd in (2, 3, 4):
    for tc in (3, 5, 10):
        k = ((U.so_ngay >= nd) & (U.tin_tu_viet >= tc)).sum()
        rows[f"ngay>={nd}, tin>={tc}"] = {"hoc_chu_dong": int(k), "pct": f"{k / len(U) * 100:.1f}"}
show("P5. Co nhom hoc chu dong khi doi nguong", pd.DataFrame(rows).T)

# Dau hieu nhan nhieu ma khong de hoc: ty le tin rat ngan / do he thong trong tin tu go
PROBE = r"system prompt|bỏ qua|ignore|bạn là ai|mày là ai|model gì|you are"
cand = pro.head(12).index
cc = c[c.ma_hv.isin(cand) & (c.kieu != "reply") & ~c.bam_nut]
show("P6. Ung vien: tin tu go ngan (<3 chu) va tin do he thong", pd.DataFrame({
    "tin_tu_go": cc.groupby("ma_hv").size(),
    "duoi_3_chu": cc[cc.so_chu < 3].groupby("ma_hv").size(),
    "do_he_thong": cc[cc.cau_hoc_vien_viet.str.lower().str.contains(PROBE, regex=True)].groupby("ma_hv").size(),
    "so_video_khac_nhau_co_hoi": cc.groupby("ma_hv").video.nunique(),
}).reindex(cand).fillna(0).astype(int))

U.drop(columns=[]).to_csv(OUT / "phan_nhom_nguoi_hoc.csv", encoding="utf-8")
(OUT / "phan_nhom_output.md").write_text(
    f"# Output phan_nhom.py\n\nNguong: so ngay >= {NGAY_DEU}, tin tu viet >= {TIN_CHU_DONG}. "
    f"So cau goi y tren slide nhan duoc: {len(SUGGEST)}; tin chep nguyen cau goi y: {int(c.chep_goi_y.sum())}.\n\n"
    + "\n".join(LOG), encoding="utf-8")
print("\nchep goi y:", int(c.chep_goi_y.sum()), "| tu viet:", int(c.tu_viet.sum()))

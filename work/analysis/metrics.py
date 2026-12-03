"""Chang 2 Buoc 1: tinh bo metric va kiem 3 gia thuyet.

Dung lai luat da chot o nga_re.py / phan_nhom.py: loc F1, hanh dong hoc,
xem het = phan da phat sau khi gop doan trung >= 90% do dai.

Chay:  python work/analysis/metrics.py
"""
import pandas as pd
from common import *

KEEP = keep_ids()
LEARN = pd.concat([
    V[V.su_kien == "video_opened"][["ma_hv", "t"]],
    C[["ma_hv", "t"]], NE[["ma_hv", "t"]], N[["ma_hv", "t"]],
], ignore_index=True)
LEARN = LEARN[LEARN.ma_hv.isin(KEEP)].copy()
LEARN["ngay"] = LEARN.t.dt.normalize()
start = LEARN.groupby("ma_hv").ngay.min()
ACT = start.index
OUTL = []


def out(k, v):
    print(f"{k}: {v}")
    OUTL.append(f"- {k}: {v}")


def pct(a, b):
    return f"{a / b * 100:.1f}% ({a}/{b})" if b else "n/a"


# Thoi diem dau tien tong cac doan khong trung dat 90% do dai.
pairs = pair_table()
pairs = pairs[pairs.ma_hv.isin(KEEP)]
fl = V[(V.su_kien == "video_segments_flushed") & V.ma_hv.isin(KEEP)].sort_values("t")
durations = VD.set_index("video").do_dai_giay
completion_times = []
for (learner, video), events in fl.groupby(["ma_hv", "video"]):
    duration = durations.get(video)
    if pd.isna(duration) or duration <= 0:
        continue
    segments = []
    for event in events.itertuples():
        segments.extend(parse_segments(event.cac_doan_da_xem))
        if union_length(segments) >= 0.9 * duration:
            completion_times.append((learner, video, event.t))
            break
completion = pd.DataFrame(completion_times, columns=["ma_hv", "video", "t_xong"])
done = pairs.merge(completion, on=["ma_hv", "video"], how="inner")

# ---- 1. Activation: xem het >= 1 video trong 7 ngay ke tu hanh dong hoc dau tien ----
elig = start[start <= END - pd.Timedelta(days=7)].index
first_done = done.groupby("ma_hv").t_xong.min()
d = (first_done.reindex(elig) - start.reindex(elig)).dt.days
out("Activation (xem het 1 video trong 7 ngay dau)", pct(int(d.between(0, 6).sum()), len(elig)))
out("  - mau so: nguoi hoat dong co ngay bat dau den het 24/11 (du 7 ngay quan sat)", len(elig))

# ---- 2. Engagement tan suat: so ngay hoc moi tuan co hoat dong ----
LEARN["tuan"] = LEARN.ngay.dt.to_period("W-SUN")
wk = LEARN.groupby(["ma_hv", "tuan"]).ngay.nunique()
out("Engagement tan suat: trung vi so ngay hoc / tuan co hoat dong", f"{wk.median():.0f} (trung binh {wk.mean():.2f}, {len(wk)} nguoi-tuan)")

# ---- 3. Do sau video: ty le cap da phat >= 1s duoc xem het ----
played = pairs[pairs.union_sec >= 1]
out("Do sau video: cap da phat >= 1s duoc xem het", pct(int((played.cov_union >= 0.9).sum()), len(played)))

# ---- 4. Do rong: so tinh nang dung, nguoi hoat dong tu 17/11 ----
lastt = LEARN.groupby("ma_hv").t.max()
since = lastt[lastt >= NOTEBOOK_LAUNCH].index
uses = pd.DataFrame(index=since)
uses["video"] = since.isin(V[(V.su_kien == "video_opened") & (V.t >= NOTEBOOK_LAUNCH)].ma_hv)
uses["ai"] = since.isin(C[C.t >= NOTEBOOK_LAUNCH].ma_hv)
uses["so"] = since.isin(set(NE.ma_hv) | set(N.ma_hv))
nb = uses.sum(axis=1)
out("Do rong (tu 17/11): so tinh nang dung trung binh", f"{nb.mean():.2f}; dung du 3: {pct(int((nb == 3).sum()), len(nb))}")

# ---- 5. North Star: nguoi hoc moi tuan xem het >= 1 video ----
done["tuan"] = done.t_xong.dt.to_period("W-SUN")
ns = done.groupby("tuan").ma_hv.nunique()
act_w = LEARN.groupby("tuan").ma_hv.nunique()
nsdf = pd.DataFrame({"nguoi_hoat_dong": act_w, "nguoi_xem_het_1_video": ns}).fillna(0).astype(int)
nsdf["pct"] = (nsdf.nguoi_xem_het_1_video / nsdf.nguoi_hoat_dong * 100).round(1)
nsdf = nsdf[nsdf.index >= pd.Period("2026-10-06", "W-SUN")]
print(nsdf)
OUTL.append("\nNorth Star theo tuan (tu tuan 06/10):\n\n" + nsdf.to_string())
nsdf.to_csv(OUT / "north_star_tuan.csv", encoding="utf-8")

# ---- 6. Tro giang AI: nguoi co >= 1 tin tu viet (bo tin bam nut) ----
c = C[C.ma_hv.isin(KEEP)]
out("Dung tro giang AI (>= 1 tin bat ky)", pct(c.ma_hv.nunique(), len(ACT)))
out("Dung tro giang AI (>= 1 tin khong phai bam nut)", pct(c[~c.bam_nut].ma_hv.nunique(), len(ACT)))

# ---- 7. Chi so canh chung ----
lat = c.do_tre_ms.dropna() / 1000
out("Do tre AI tra loi (giay): trung vi / p90", f"{lat.median():.1f} / {lat.quantile(0.9):.1f} (n={len(lat)})")
rep = c.lan_hoi_thu_ve_cung_cau.dropna()
out("Khi dang lam bai: tin hoi lai cung cau lan >= 2", pct(int((rep >= 2).sum()), len(rep)))

# ---- Gia thuyet 1: co tu hoi AI thi xem het video nhieu hon ----
pu = played.groupby("ma_hv").agg(n=("video", "size"), het=("cov_union", lambda s: (s >= 0.9).sum()))
asker = set(c[~c.bam_nut].ma_hv)
pu["co_hoi"] = pu.index.isin(asker)
g = pu.groupby("co_hoi")[["n", "het"]].sum()
for k, r in g.iterrows():
    out(f"GT1 - {'co' if k else 'khong'} tu hoi AI: cap da phat duoc xem het", pct(int(r.het), int(r.n)))
out("GT1 - so nguoi co / khong tu hoi (trong nhung nguoi da phat video)", f"{int(pu.co_hoi.sum())} / {int((~pu.co_hoi).sum())}")

# ---- Gia thuyet 2: viet so thi quay lai nhieu hon (sau 17/11) ----
after = LEARN[LEARN.t >= NOTEBOOK_LAUNCH]
dd = after.groupby("ma_hv").ngay.nunique()
writers = set(N[N.hoc_vien_viet.notna()].ma_hv)
openers = set(NE[NE.su_kien == "so_hieu_bai_opened"].ma_hv)
grp = pd.Series(["viet so" if h in writers else "mo so, chua viet" if h in openers else "khong mo so" for h in dd.index], index=dd.index)
for k in ["viet so", "mo so, chua viet", "khong mo so"]:
    s = dd[grp == k]
    out(f"GT2 - {k}: co >= 2 ngay hoc tu 17/11", f"{pct(int((s >= 2).sum()), len(s))}, trung vi {s.median():.0f} ngay")

# ---- Gia thuyet 3: hoi AI don vao vai ngay dau khi noi dung mot ngay hoc mo ----
AI20K = set(COHORT[COHORT.str.startswith("AI20K")].index) & KEEP  # 2 dot hoc cung noi dung, lech nhau ca thang
vo = V[(V.su_kien == "video_opened") & V.ma_hv.isin(AI20K)]
first_open = vo.groupby("ngay_hoc").t.min().dt.normalize()
cc = c[c.ngay_hoc.isin(first_open.index) & c.ma_hv.isin(AI20K)].copy()
cc["tre_ngay"] = (cc.t.dt.normalize() - cc.ngay_hoc.map(first_open)).dt.days
vv = vo[vo.ngay_hoc.isin(first_open.index)].copy()
vv["tre_ngay"] = (vv.t.dt.normalize() - vv.ngay_hoc.map(first_open)).dt.days
out("GT3 (AI20K) - tin chat trong 0-2 ngay dau khi noi dung ngay hoc do mo", pct(int(cc.tre_ngay.between(0, 2).sum()), len(cc)))
out("GT3 (AI20K) - so sanh: luot mo video trong 0-2 ngay dau", pct(int(vv.tre_ngay.between(0, 2).sum()), len(vv)))

(OUT / "metrics_output.md").write_text("# Output metrics.py\n\n" + "\n".join(OUTL) + "\n", encoding="utf-8")

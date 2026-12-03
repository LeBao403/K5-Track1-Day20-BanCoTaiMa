"""Chang 2: loc tai khoan va 5 nga re. In bang so tong hop, ghi CSV vao out/.

Chay:  python work/analysis/nga_re.py
"""
import pandas as pd
from common import *

pd.set_option("display.width", 200)
LOG = []


def md(df):
    if isinstance(df, pd.Series):
        df = df.to_frame("gia_tri")
    cols = [df.index.name or ""] + [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for i, row in df.iterrows():
        lines.append("| " + " | ".join([str(i)] + [str(v) for v in row.values]) + " |")
    return "\n".join(lines)


def show(title, df):
    print(f"\n### {title}\n")
    txt = md(df)
    print(txt)
    LOG.append(f"### {title}\n\n{txt}\n")


def pct(a, b):
    return round(100 * a / b, 1) if b else float("nan")


# Hanh dong hoc: mo video (04), gui tin (05), thao tac so (08) / viet so (07).
# 06 la loi ban hoc AI tu hien ra khi video chay, khong phai hanh dong cua nguoi hoc.
LEARN = pd.concat([
    V[V.su_kien == "video_opened"][["ma_hv", "t"]],
    C[["ma_hv", "t"]], NE[["ma_hv", "t"]], N[["ma_hv", "t"]],
], ignore_index=True)
LEARN["ngay"] = LEARN.t.dt.date

pairs = pair_table()

# =============================================================================
# N1. Loc tai khoan
# =============================================================================
g = L.groupby("nhom_lop")
any_ids = set(EVENTS.ma_hv) | set(N.ma_hv)
tab = pd.DataFrame({
    "tai_khoan": g.size(),
    "co_dau_vet": g.ma_hv.apply(lambda s: s.isin(any_ids).sum()),
    "co_hanh_dong_hoc": g.ma_hv.apply(lambda s: s.isin(set(LEARN.ma_hv)).sum()),
    "tin_chat": C.groupby("nhom_lop").size(),
    "dau_vet_video": V.groupby("nhom_lop").size(),
    "phien_02": S[S.su_kien == "session_started"].groupby("nhom_lop").size(),
}).fillna(0).astype(int)
act = tab.co_hanh_dong_hoc.where(tab.co_hanh_dong_hoc > 0).astype(float)
tab["tin_chat_moi_nguoi_hd"] = (tab.tin_chat / act).round(1)
tab["dau_vet_video_moi_nguoi_hd"] = (tab.dau_vet_video / act).round(1)
tab["ngay_tao"] = g.ngay_tao_tai_khoan.agg(lambda s: ", ".join(sorted(s.str[:10].unique())))
show("N1a. Tung nhom tai khoan", tab.sort_values("tai_khoan", ascending=False))

rows = []
for name in FILTERS:
    ids = keep_ids(name)
    act_ids = ids & set(LEARN.ma_hv)
    c = C[C.ma_hv.isin(ids)]
    per_user = c.groupby("ma_hv").size().sort_values(ascending=False)
    rows.append({
        "phuong_an": name,
        "tai_khoan": len(ids),
        "nguoi_hoat_dong": len(act_ids),
        "%_hoat_dong/tai_khoan": pct(len(act_ids), len(ids)),
        "tong_tin_chat": len(c),
        "tin_chat/nguoi_hd": round(len(c) / len(act_ids), 2),
        "%_tin_cua_top10": pct(per_user.head(10).sum(), len(c)),
        "%_nguoi_hd_co_chat": pct(c.ma_hv.nunique(), len(act_ids)),
        "%_nguoi_hd_co_tin_tu_viet": pct(c[~c.bam_nut].ma_hv.nunique(), len(act_ids)),
    })
show("N1b. So chinh doi the nao theo cach loc", pd.DataFrame(rows).set_index("phuong_an"))

KEEP = keep_ids()
inactive = len(KEEP) - len(KEEP & any_ids)
show("N1c. Tai khoan khong co dau vet nao (sau loc F1)",
     pd.Series({"tai_khoan_sau_loc": len(KEEP), "khong_dau_vet": inactive,
                "%": pct(inactive, len(KEEP))}))

# =============================================================================
# N2. Ai la nguoi hoat dong, trong khoang nao
# =============================================================================
ev = EVENTS[EVENTS.ma_hv.isin(KEEP)]
lr = LEARN[LEARN.ma_hv.isin(KEEP)]
rows = []
for win_name, start in [("toan_bo (10/09-30/11)", pd.Timestamp("2026-09-01")),
                        ("tu_07/10 (02,04,05,06 deu ghi)", ALL_CORE_START),
                        ("tu_05/11 (dot AI20K bat dau)", pd.Timestamp("2026-11-05"))]:
    a = set(ev[ev.t >= start].ma_hv) | set(N[(N.t >= start) & N.ma_hv.isin(KEEP)].ma_hv)
    b = set(lr[lr.t >= start].ma_hv)
    rows.append({"khoang": win_name,
                 "A: bat ky dau vet (ke ca chi dang nhap)": len(a),
                 "B: co hanh dong hoc (mo video/chat/so)": len(b),
                 "chenh A-B": len(a - b)})
show("N2a. So nguoi hoat dong theo dinh nghia va khoang thoi gian", pd.DataFrame(rows).set_index("khoang"))

# Nguoi chi co chat, khong co phien/video
by_user = ev.groupby("ma_hv").file.agg(set)
only_chat = by_user[by_user.map(lambda s: s == {"05"})]
first_chat = C[C.ma_hv.isin(only_chat.index)].groupby("ma_hv").t.min()
show("N2b. Nguoi chi co tin chat, khong co dau vet o file khac",
     pd.Series({"so_nguoi": len(only_chat),
                "trong_do_chat_truoc_06/10 (file 04 chua ghi)": int((first_chat < "2026-10-06").sum())}))

coh = pd.DataFrame({"dot": COHORT.reindex(list(KEEP))})
coh["hoat_dong_B"] = coh.index.isin(set(lr.ma_hv))
show("N2c. Nguoi hoat dong (B, toan bo) theo dot hoc",
     coh.groupby("dot").agg(tai_khoan=("hoat_dong_B", "size"), hoat_dong=("hoat_dong_B", "sum")))

ACTIVE = set(lr.ma_hv)  # phuong an chon: B tren toan bo, sau loc F1

# =============================================================================
# N3. The nao la xem het
# =============================================================================
pk = pairs[pairs.ma_hv.isin(KEEP)].copy()
pk_d = pk[pk.dur.notna()]
rules = {
    "R1: co su kien video_ended": pk_d.n_ended > 0,
    "R2: phan da xem (gop doan trung) >= 90%": pk_d.cov_union >= 0.9,
    "R2b: phan da xem (gop doan trung) >= 80%": pk_d.cov_union >= 0.8,
    "R2c: phan da xem (gop doan trung) >= 95%": pk_d.cov_union >= 0.95,
    "R3: cong thang cac doan >= 90% (khong gop trung)": pk_d.cov_raw >= 0.9,
}
rows = []
for k, m in rules.items():
    rows.append({"luat": k, "cap_xem_het": int(m.sum()), "tren_tong_cap": len(pk_d),
                 "%_cap": pct(m.sum(), len(pk_d)),
                 "nguoi_xem_het_>=1": pk_d[m].ma_hv.nunique(),
                 "%_tren_nguoi_co_mo_video": pct(pk_d[m].ma_hv.nunique(), pk_d.ma_hv.nunique())})
show("N3a. Ty le xem het theo luat (don vi: cap nguoi x video, bo 6 video khong co do dai)",
     pd.DataFrame(rows).set_index("luat"))

# Don vi la moi lan mo video: gan moi lan flush vao lan mo gan nhat truoc no.
vv = V[V.ma_hv.isin(KEEP) & V.video.isin(VD.dropna().video)].sort_values("t").copy()
vv["open_idx"] = (vv.su_kien == "video_opened").groupby([vv.ma_hv, vv.video]).cumsum()
vv["segs"] = vv.cac_doan_da_xem.map(parse_segments)
sess = vv[vv.open_idx > 0].groupby(["ma_hv", "video", "open_idx"]).agg(
    segs=("segs", "sum"), ended=("su_kien", lambda s: (s == "video_ended").any()))
sess["dur"] = sess.index.get_level_values("video").map(VD.set_index("video").do_dai_giay)
sess["cov"] = sess.apply(lambda r: min(union_length(r.segs) / r.dur, 1), axis=1)
show("N3b. Neu don vi la moi lan mo video",
     pd.DataFrame({"so_lan_mo": [len(sess)],
                   "R1 ended: %": [pct(sess.ended.sum(), len(sess))],
                   "R2 >=90%: %": [pct((sess["cov"] >= 0.9).sum(), len(sess))],
                   "lan_mo_khong_phat_giay_nao: %": [pct((sess["cov"] == 0).sum(), len(sess))]}))

e = pk_d.n_ended > 0
show("N3c. Cac ca luat R1 va R2 noi khac nhau",
     pd.Series({
         "co ended nhung xem < 50%": int((e & (pk_d.cov_union < 0.5)).sum()),
         "  trong do co tua toi >= 90% do dai": int((e & (pk_d.cov_union < 0.5) & pk_d.seek_to_end).sum()),
         "co ended nhung xem < 90%": int((e & (pk_d.cov_union < 0.9)).sum()),
         "xem >= 90% nhung khong co ended": int((~e & (pk_d.cov_union >= 0.9)).sum()),
         "cong thang > 100% do dai (xem lai)": int((pk_d.cov_raw > 1.0).sum()),
         "cap co mo video nhung khong phat giay nao": int((pk_d.union_sec == 0).sum()),
     }))

# Duong con xem theo % do dai (cho dashboard phan B)
curve = pd.Series({p: int((pk_d.cov_union >= p / 100).sum()) for p in range(0, 101, 10)},
                  name="so_cap_da_xem_toi_moc")
curve.index.name = "%_do_dai"
show("N3d. So cap nguoi x video da xem toi moc % do dai (R2, gop doan trung)", curve.to_frame())
curve.to_frame().to_csv(OUT / "video_drop_curve.csv")

# =============================================================================
# N4. Ai la nguoi dung So hieu bai
# =============================================================================
ne = NE[NE.ma_hv.isin(KEEP)]
opened = set(ne[ne.su_kien == "so_hieu_bai_opened"].ma_hv)
wrote = set(N[N.ma_hv.isin(KEEP) & N.hoc_vien_viet.fillna("").str.strip().ne("")].ma_hv) | set(ne[ne.su_kien == "so_hieu_bai_reviewed"].ma_hv)
rewrote = set(N[N.ma_hv.isin(KEEP) & (N.so_lan_nho_nhan_xet >= 2)].ma_hv)
act_after = set(lr[lr.t >= NOTEBOOK_LAUNCH].ma_hv)
dens = {"tong_tai_khoan_sau_loc": len(KEEP), "nguoi_hoat_dong_toan_bo": len(ACTIVE),
        "nguoi_hoat_dong_tu_17/11": len(act_after)}
rows = []
for k, num in [("U1: mo tab so", opened), ("U2: viet >=1 y (co ban viet hoac duoc nhan xet)", wrote),
               ("U3: viet lai sau nhan xet (nho nhan xet >=2 lan)", rewrote)]:
    r = {"dinh_nghia": k, "so_nguoi": len(num)}
    for dn, dv in dens.items():
        r[f"%/{dn} ({dv})"] = pct(len(num & (KEEP if dn.startswith("tong") else ACTIVE if "toan" in dn else act_after)), dv)
    rows.append(r)
show("N4. Nguoi dung So hieu bai: tu so x mau so", pd.DataFrame(rows).set_index("dinh_nghia"))

daily = pd.DataFrame({
    "mo_so": ne[ne.su_kien == "so_hieu_bai_opened"].groupby(ne.t.dt.date).ma_hv.nunique(),
    "duoc_nhan_xet": ne[ne.su_kien == "so_hieu_bai_reviewed"].groupby(ne.t.dt.date).ma_hv.nunique(),
}).fillna(0).astype(int)
daily.to_csv(OUT / "notebook_daily.csv")

# =============================================================================
# N5. The nao la quay lai
# =============================================================================
ses = S[S.ma_hv.isin(ACTIVE) & (S.su_kien == "session_started")].groupby("ma_hv").size()
days = lr[lr.ma_hv.isin(ACTIVE)].groupby("ma_hv").ngay.nunique()
u = pd.DataFrame({"phien": ses, "ngay_hoc": days}).fillna(0)
rows = [
    {"dinh_nghia": "Q1: >= 2 phien (session_started, file 02)", "so_nguoi": int((u.phien >= 2).sum())},
    {"dinh_nghia": "Q2: >= 2 ngay khac nhau co hanh dong hoc", "so_nguoi": int((u.ngay_hoc >= 2).sum())},
]
for r in rows:
    r["%/nguoi_hoat_dong"] = pct(r["so_nguoi"], len(ACTIVE))
show(f"N5a. Ti le quay lai, mau so = {len(ACTIVE)} nguoi hoat dong", pd.DataFrame(rows).set_index("dinh_nghia"))

# phien it nhung nhieu ngay: de tab mo hoac file 02 chua ghi
v_days = V[V.ma_hv.isin(ACTIVE)].groupby("ma_hv").t.apply(lambda s: s.dt.date.nunique())
u["ngay_co_dau_vet_video"] = v_days
show("N5b. Lech giua dem phien va dem ngay",
     pd.Series({
         "<=1 phien nhung >=2 ngay hoc": int(((u.phien <= 1) & (u.ngay_hoc >= 2)).sum()),
         ">=2 phien nhung chi 1 ngay hoc": int(((u.phien >= 2) & (u.ngay_hoc == 1)).sum()),
         "0 phien (khong co trong file 02)": int((u.phien == 0).sum()),
         "median phien / nguoi": float(u.phien.median()),
         "median ngay hoc / nguoi": float(u.ngay_hoc.median()),
     }))

# Retention theo tuan cho dot AI20K (khoa trong khoang du lieu day du)
ai = [i for i in ACTIVE if COHORT.get(i, "").startswith("AI20K")]
la = lr[lr.ma_hv.isin(ai)].copy()
start = la.groupby("ma_hv").t.min().dt.normalize()
la["tuan"] = ((la.t.dt.normalize() - la.ma_hv.map(start)).dt.days // 7)
rows = []
for k in range(0, 3):
    # chi tinh nguoi da du 7*(k+1) ngay quan sat truoc khi data ket thuc (01/12)
    elig = start[start + pd.Timedelta(days=7 * (k + 1)) <= END].index
    back = la[(la.tuan == k) & la.ma_hv.isin(elig)].ma_hv.nunique()
    rows.append({"tuan_thu": k, "mau_so_du_thoi_gian": len(elig), "quay_lai": back,
                 "%": pct(back, len(elig))})
ret = pd.DataFrame(rows).set_index("tuan_thu")
show(f"N5c. Retention theo tuan, dot AI20K ({len(ai)} nguoi co hanh dong hoc). "
     "Tuan 0 = 7 ngay tu hanh dong hoc dau tien; mau so chi gom nguoi du thoi gian quan sat", ret)
ret.to_csv(OUT / "retention_weekly_ai20k.csv")

# =============================================================================
# Kiem tay: 10 cap nguoi x video ngau nhien (hat giong 20), kem toan bo dau vet
# =============================================================================
sample = pk_d[pk_d.n_open > 0].sample(10, random_state=20)
sample[["ma_hv", "video", "dur", "n_open", "n_ended", "n_seek", "union_sec", "cov_union",
        "cov_raw", "seek_to_end"]].assign(
    luat_R2_xem_het=lambda d: d.cov_union >= 0.9,
    nguoi_kiem_ket_luan="", khop="", ghi_chu="").to_csv(
    OUT / "kiem_tay_10_cap.csv", index=False, encoding="utf-8-sig")
cols = ["ma_hv", "thoi_diem_vn", "su_kien", "video", "mo_tu_giay", "cac_doan_da_xem", "ly_do_ghi",
        "so_lan_dung", "so_lan_chuyen_tab", "tua_tu_giay", "tua_den_giay", "tua_qua_cau_hoi"]
trace = V.merge(sample[["ma_hv", "video"]], on=["ma_hv", "video"])[cols].sort_values(
    ["ma_hv", "video", "thoi_diem_vn"])
trace.to_csv(OUT / "kiem_tay_10_cap_dau_vet.csv", index=False, encoding="utf-8-sig")
print("\nMau kiem tay:", len(trace), "dong dau vet cho 10 cap")

(OUT / "nga_re_output.md").write_text("\n".join(LOG), encoding="utf-8")
print("\nDa ghi", OUT / "nga_re_output.md")

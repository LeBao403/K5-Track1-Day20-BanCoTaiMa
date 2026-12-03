"""Doc data va cac luat dung chung cho Chang 2.

Chay tu thu muc goc repo:  python work/analysis/nga_re.py
Chi in ra / ghi ra so lieu tong hop, khong chep chu cua nguoi hoc.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent / "out"
OUT.mkdir(exist_ok=True)


def read(name):
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig")


L = read("01_learners")
S = read("02_app_sessions")
VD = read("03_videos")
V = read("04_video_events")
C = read("05_tutor_chat")
A = read("06_ai_classmate_messages")
N = read("07_notebook_entries")
NE = read("08_notebook_events")

for d, col in [(S, "thoi_diem_vn"), (V, "thoi_diem_vn"), (C, "thoi_diem_vn"),
               (A, "thoi_diem_vn"), (NE, "thoi_diem_vn"), (N, "tao_luc_vn")]:
    d["t"] = pd.to_datetime(d[col])

GROUP = L.set_index("ma_hv").nhom_lop
for d in (S, V, C, A, N, NE):
    d["nhom_lop"] = d.ma_hv.map(GROUP)

# ---- N1: luat loc tai khoan -------------------------------------------------
# dev: ten nhom la nhom ky thuat, 3 tai khoan hoat dong gap ~10 lan nguoi hoc.
# labcoach-k3: tai khoan coach, khong co dau vet nao.
# (khong ghi): khong ro, giu lai trong phuong an chon, bo ra trong phuong an so sanh.
FILTERS = {
    "F0_khong_loc": set(),
    "F1_bo_dev_labcoach": {"dev", "labcoach-k3"},
    "F2_bo_ca_khong_ghi": {"dev", "labcoach-k3", "(không ghi)"},
}
CHOSEN_FILTER = "F1_bo_dev_labcoach"


def keep_ids(filter_name=CHOSEN_FILTER):
    drop = FILTERS[filter_name]
    return set(L.loc[~L.nhom_lop.isin(drop), "ma_hv"])


# ---- Tin do bam nut (app tu dien) -------------------------------------------
BUTTON_PREFIXES = ("giải thích giúp mình đoạn này trong bài giảng:",
                   "vì sao mình chọn sai câu này")


def is_button(text):
    t = str(text).strip().lower()
    return t.startswith(BUTTON_PREFIXES)


C["bam_nut"] = C.cau_hoc_vien_viet.map(is_button)

# ---- Moi dau vet, gop lai -----------------------------------------------------
EVENTS = pd.concat(
    [d[["ma_hv", "t"]].assign(file=k) for k, d in
     {"02": S, "04": V, "05": C, "06": A, "08": NE}.items()],
    ignore_index=True)
EVENTS["ngay"] = EVENTS.t.dt.date
EVENTS["nhom_lop"] = EVENTS.ma_hv.map(GROUP)

# Moc file bat dau ghi (gio VN), theo data dictionary
FILE_START = {"05": "2026-09-16", "02": "2026-09-25", "04": "2026-10-06",
              "06": "2026-10-07", "08": "2026-11-17"}
ALL_CORE_START = pd.Timestamp("2026-10-07")  # 02, 04, 05, 06 deu dang ghi
NOTEBOOK_LAUNCH = pd.Timestamp("2026-11-17")
END = pd.Timestamp("2026-12-01")

# Hai dot hoc (suy tu nhom lop va ngay tao tai khoan)
COHORT = L.set_index("ma_hv").nhom_lop.map(
    lambda g: "K4 (2A,2B,3A,3B)" if g in {"2A", "2B", "3A", "3B"}
    else "AI20K (Level 2, Level 3-4)" if g.startswith("AI20K") else "khac")


# ---- Phan video da xem --------------------------------------------------------
def parse_segments(s):
    out = []
    if isinstance(s, str):
        for part in s.split(";"):
            part = part.strip()
            if "-" in part:
                a, b = part.split("-", 1)
                try:
                    a, b = float(a), float(b)
                except ValueError:
                    continue
                if b > a:
                    out.append((a, b))
    return out


def union_length(segs, cap=None):
    if not segs:
        return 0.0
    segs = sorted(segs)
    total, (cs, ce) = 0.0, segs[0]
    for s, e in segs[1:]:
        if s <= ce:
            ce = max(ce, e)
        else:
            total += ce - cs
            cs, ce = s, e
    total += ce - cs
    if cap:
        total = min(total, cap)
    return total


def pair_table():
    """Mot dong la mot cap nguoi x video."""
    dur = VD.set_index("video").do_dai_giay
    fl = V[V.su_kien == "video_segments_flushed"].copy()
    fl["segs"] = fl.cac_doan_da_xem.map(parse_segments)
    g = fl.groupby(["ma_hv", "video"]).segs.sum().rename("segs")
    pairs = V.groupby(["ma_hv", "video"]).agg(
        n_open=("su_kien", lambda s: (s == "video_opened").sum()),
        n_ended=("su_kien", lambda s: (s == "video_ended").sum()),
        n_seek=("su_kien", lambda s: (s == "video_seeked").sum()),
        first_t=("t", "min"),
        ngay_hoc=("ngay_hoc", "first"),
    ).join(g, how="left")
    pairs["segs"] = pairs.segs.apply(lambda x: x if isinstance(x, list) else [])
    pairs["dur"] = pairs.index.get_level_values("video").map(dur)
    pairs["raw_sec"] = pairs.segs.map(lambda s: sum(e - a for a, e in s))
    pairs["union_sec"] = pairs.segs.map(union_length)
    pairs["cov_raw"] = pairs.raw_sec / pairs.dur
    pairs["cov_union"] = (pairs.union_sec / pairs.dur).clip(upper=1.0)
    # tua toi gan cuoi: co lan tua den >= 90% do dai
    sk = V[V.su_kien == "video_seeked"].copy()
    sk["dur"] = sk.video.map(dur)
    sk["to_end"] = sk.tua_den_giay >= 0.9 * sk.dur
    pairs["seek_to_end"] = sk.groupby(["ma_hv", "video"]).to_end.any()
    pairs["seek_to_end"] = pairs.seek_to_end.fillna(False).astype(bool)
    skq = sk.groupby(["ma_hv", "video"]).tua_qua_cau_hoi.max()
    pairs["skip_question"] = skq.reindex(pairs.index).fillna(0) > 0
    return pairs.reset_index()

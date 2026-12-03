"""Chang 1, Buoc 3: quan sat nhip tu data. In bang tong hop.

Chay:  python work/analysis/nhip.py
"""
import pandas as pd
from common import *

KEEP = keep_ids()
op = V[(V.su_kien == "video_opened") & V.ma_hv.isin(KEEP)].copy()
op["dot_hoc"] = op.ma_hv.map(COHORT)
op["gio"] = op.t.dt.hour
op["thu"] = op.t.dt.dayofweek  # 0 = thu Hai
op["ngay"] = op.t.dt.date

print("## Lan mo video theo thu trong tuan (0=Thu Hai ... 6=Chu nhat), %")
print((pd.crosstab(op.thu, op.dot_hoc, normalize="columns") * 100).round(1).to_string())

print("\n## Lan mo video theo khung gio, %")
op["khung"] = pd.cut(op.gio, [-1, 5, 11, 13, 17, 23], labels=["0-5h", "6-11h", "12-13h", "14-17h", "18-23h"])
print((pd.crosstab(op.khung, op.dot_hoc, normalize="columns") * 100).round(1).to_string())

ai = op[op.dot_hoc.str.startswith("AI20K")]
print("\n## Dot AI20K: so nguoi mo video moi ngay")
d = ai.groupby("ngay").ma_hv.nunique()
print(d.to_string())

print("\n## Dot AI20K: noi dung ngay hoc N duoc mo vao ngay nao (ngay dau tien co nhieu nguoi mo nhat, va % luot mo roi vao 3 ngay dong nhat)")
rows = []
for n, g in ai.groupby("ngay_hoc"):
    by_day = g.groupby("ngay").ma_hv.nunique().sort_values(ascending=False)
    rows.append({"ngay_hoc": n, "nguoi_mo": g.ma_hv.nunique(), "ngay_dong_nhat": by_day.index[0],
                 "nguoi_ngay_do": by_day.iloc[0],
                 "%_luot_mo_trong_3_ngay_dong_nhat": round(100 * g[g.ngay.isin(by_day.index[:3])].shape[0] / len(g), 1),
                 "ngay_mo_som_nhat": g.ngay.min(), "ngay_mo_muon_nhat": g.ngay.max()})
print(pd.DataFrame(rows).set_index("ngay_hoc").to_string())

print("\n## So ngay hoc mo moi tuan cua mot nguoi (dot AI20K), median theo tuan")
ai_w = ai.assign(tuan=ai.t.dt.to_period("W-SUN").dt.start_time.dt.date)
pw = ai_w.groupby(["tuan", "ma_hv"]).ngay.nunique()
print(pw.groupby("tuan").describe()[["count", "mean", "50%"]].round(2).to_string())

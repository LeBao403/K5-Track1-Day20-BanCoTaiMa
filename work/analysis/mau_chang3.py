"""Chang 3: lay mau 50 tin (dung bo nhan B) va 300 tin (chay model).

Luat: sau loc tai khoan F1; bo 30 tin cua phieu gan tay de mau model khong trung tap cham.
Hai mau khong trung nhau. Chi ghi ma tin ra file, khong ghi chu.

Chay:  python work/analysis/mau_chang3.py
"""
import pandas as pd
from common import *

SEED_50, SEED_300 = 50, 300
hand = set(pd.read_csv(DATA / "hand_label_sheet.csv", encoding="utf-8-sig").ma_tin)
pool = C[C.ma_hv.isin(keep_ids()) & ~C.ma_tin.isin(hand)]
s50 = pool.sample(50, random_state=SEED_50)
s300 = pool[~pool.ma_tin.isin(s50.ma_tin)].sample(300, random_state=SEED_300)

OUT3 = ROOT / "work" / "3-labeling"
s50[["ma_tin"]].to_csv(OUT3 / "mau_50_codebook_B.csv", index=False)
s300[["ma_tin"]].to_csv(OUT3 / "mau_300_model.csv", index=False)
print(f"Kho tin sau loc, bo phieu tay: {len(pool)}. Mau 50 (seed {SEED_50}), mau 300 (seed {SEED_300}).")
print("Ty le bam nut: kho", round(pool.bam_nut.mean() * 100, 1), "% | mau 300", round(s300.bam_nut.mean() * 100, 1), "%")

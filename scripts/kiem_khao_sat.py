#!/usr/bin/env python3
"""Lab 7 · Bước 7: làm sạch kết quả khảo sát "phòng bạn đang dùng công cụ AI nào".

Đọc du-lieu/khao-sat-ai.csv (14 phản hồi) và ngay-07/khao-sat-phan-loai.csv (dong, phan_loai, ma_danh_muc, ly_do).
phan_loai: CHINH_THUC (hệ thống đã có trong danh mục) | SHADOW (AI dùng ngoài danh mục, chưa ai duyệt)
           | TRUNG_LAP (cùng phòng ban, cùng công cụ với một dòng khác, chỉ khác tên gọi) | TRANH_LUAN (chưa chắc có phải AI)
ma_danh_muc: mã A.. trong capstone/khung-ai/danh-muc-ai.csv khi CHINH_THUC; số dòng gốc khi TRUNG_LAP.
Cách dùng: python3 scripts/kiem_khao_sat.py"""
import sys
from collections import Counter

from _chung import Bao, doc, trong, utf8

LOAI = ("CHINH_THUC", "SHADOW", "TRUNG_LAP", "TRANH_LUAN")


def main():
    utf8()
    b = Bao()
    goc = {r["dong"]: r for r in doc("du-lieu/khao-sat-ai.csv")}
    try:
        ds = {r.get("dong", ""): r for r in doc("ngay-07/khao-sat-phan-loai.csv")}
    except FileNotFoundError:
        print("✗ không thấy ngay-07/khao-sat-phan-loai.csv"); return 1
    try:
        ma_dm = {r.get("ma", "") for r in doc("capstone/khung-ai/danh-muc-ai.csv")}
    except FileNotFoundError:
        ma_dm = set()
    dem = Counter()
    for d, g in goc.items():
        r = ds.get(d)
        if not r:
            b.x(f"thiếu dòng {d} ({g['cong_cu_ai']})"); continue
        pl, ma = r.get("phan_loai", ""), r.get("ma_danh_muc", "")
        if pl not in LOAI:
            b.x(f"dòng {d}: phan_loai phải là {', '.join(LOAI)}"); continue
        dem[pl] += 1
        if trong(r.get("ly_do")):
            b.x(f"dòng {d}: chưa ghi ly_do")
        if pl == "CHINH_THUC" and ma not in ma_dm:
            b.x(f"dòng {d}: CHINH_THUC thì ma_danh_muc phải là một mã trong danh-muc-ai.csv (đang là “{ma}”)")
        if pl == "TRUNG_LAP":
            if ma not in goc or ma == d:
                b.x(f"dòng {d}: TRUNG_LAP thì ma_danh_muc ghi số dòng gốc bị trùng")
            elif goc[ma]["phong_ban"] != g["phong_ban"]:
                b.w(f"dòng {d}: trùng với dòng {ma} nhưng khác phòng ban; cùng công cụ ở phòng ban khác là hai cách dùng, không phải dòng trùng")
        print(f"  {d:>2} {g['phong_ban'][:20]:<20} {g['cong_cu_ai'][:40]:<40} {pl:<11} {ma}")
    print("\n" + ", ".join(f"{k}: {dem[k]}" for k in LOAI))
    if dem["SHADOW"]:
        print("Mỗi dòng SHADOW cần một dòng trong danh-muc-ai.csv với shadow_ai = CO và ít nhất một rủi ro trong risk-register.csv.")
    return b.ket("khao-sat-phan-loai.csv")


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Chu trình 2: gắn nhãn rủi ro và giai đoạn phát sinh cho 6 sự cố AI có thật.

Đọc ngay-07/su-co.csv (ma, loai_rui_ro, giai_doan_goc, kiem_soat_le_ra, nhom_nist, muc_luat_vn).
loai_rui_ro và nhom_nist có thể nhiều giá trị, cách nhau bằng ";". muc_luat_vn: mức theo Điều 9 Luật 134/2025 nếu sự cố xảy ra ở Việt Nam.
Cách dùng: python3 scripts/kiem_su_co.py [--file ĐƯỜNG_DẪN]"""
import argparse
import sys
from collections import Counter

from _chung import GIAI_DOAN, LOAI_RUI_RO, MUC_LUAT, NHOM_NIST, Bao, doc, tach, trong, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-07/su-co.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = {r.get("ma", ""): r for r in doc(a.file)}
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    goc = {r["ma"]: r for r in doc("du-lieu/su-co.csv")}
    dem_loai, dem_gd = Counter(), Counter()
    print("Sự cố · loại rủi ro · giai đoạn phát sinh\n")
    for m, s in goc.items():
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m} ({s['su_co']})"); continue
        loai, gd = tach(r.get("loai_rui_ro")), r.get("giai_doan_goc", "")
        if trong(r.get("loai_rui_ro")):
            b.x(f"{m}: chưa gắn loai_rui_ro")
        elif [x for x in loai if x not in LOAI_RUI_RO]:
            b.x(f"{m}: loai_rui_ro không hợp lệ; dùng {', '.join(LOAI_RUI_RO)}")
        elif len(loai) > 3:
            b.w(f"{m}: gắn {len(loai)} loại; chọn 1–3 loại chính để thảo luận được")
        if trong(gd):
            b.x(f"{m}: chưa chọn giai_doan_goc")
        elif gd not in GIAI_DOAN:
            b.x(f"{m}: giai_doan_goc chỉ ghi một giá trị trong {', '.join(GIAI_DOAN)}")
        if trong(r.get("kiem_soat_le_ra")):
            b.x(f"{m}: chưa ghi kiem_soat_le_ra (kiểm soát nào lẽ ra đã chặn được)")
        nist, luat = tach(r.get("nhom_nist")), r.get("muc_luat_vn", "")
        if trong(r.get("nhom_nist")):
            b.x(f"{m}: chưa gắn nhom_nist")
        elif [x for x in nist if x not in NHOM_NIST]:
            b.x(f"{m}: nhom_nist không hợp lệ; xem danh sách trong scripts/_chung.py (NHOM_NIST)")
        elif any(not x.startswith("RMF_") for x in nist) and any(x.startswith("RMF_") for x in nist):
            b.w(f"{m}: trộn nhóm AI 600-1 (AI tạo sinh) với đặc tính AI RMF; hệ thống này có tạo sinh nội dung không?")
        if trong(luat):
            b.x(f"{m}: chưa ghi muc_luat_vn")
        elif luat not in MUC_LUAT:
            b.x(f"{m}: muc_luat_vn phải là {', '.join(MUC_LUAT)}")
        dem_loai.update(x for x in loai if x in LOAI_RUI_RO)
        if gd in GIAI_DOAN:
            dem_gd[gd] += 1
        print(f"  {m} {s['su_co'][:44]:<44} {', '.join(loai) or '·':<24} {gd or '·'}")
    if dem_loai:
        print("\nLoại rủi ro gặp nhiều nhất: " + ", ".join(f"{k} ({v})" for k, v in dem_loai.most_common(3)))
    if dem_gd:
        print("Giai đoạn phát sinh nhiều nhất: " + ", ".join(f"{k} ({v})" for k, v in dem_gd.most_common(3)))
    return b.ket("su-co.csv")


if __name__ == "__main__":
    sys.exit(main())

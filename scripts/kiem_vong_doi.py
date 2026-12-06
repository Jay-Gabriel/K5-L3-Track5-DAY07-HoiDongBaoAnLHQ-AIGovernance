#!/usr/bin/env python3
"""Chu trình 1: đặt 8 kiểm soát của Ngày 3–6 lên vòng đời AI, rồi bổ sung kiểm soát cho giai đoạn còn trống.

Đọc ngay-07/vong-doi.csv (ma, kiem_soat, giai_doan, ly_do). giai_doan có thể ghi nhiều giá trị, cách nhau bằng ";".
Dòng K1–K8 là kiểm soát cũ; dòng M1, M2… là kiểm soát mới nhóm đề xuất.
Cách dùng: python3 scripts/kiem_vong_doi.py [--file ĐƯỜNG_DẪN]"""
import argparse
import sys

from _chung import GIAI_DOAN, Bao, doc, tach, trong, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-07/vong-doi.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = doc(a.file)
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    goc = {r["ma"]: r for r in doc("du-lieu/kiem-soat.csv")}
    co = {r.get("ma", ""): r for r in ds}
    cu_theo_gd = {g: [] for g in GIAI_DOAN}
    moi_theo_gd = {g: [] for g in GIAI_DOAN}
    for m in goc:
        if m not in co:
            b.x(f"thiếu dòng {m} ({goc[m]['kiem_soat']})")
    for r in ds:
        m = r.get("ma", "")
        gds = tach(r.get("giai_doan"))
        if trong(r.get("giai_doan")):
            b.x(f"{m}: chưa chọn giai_doan"); continue
        sai = [g for g in gds if g not in GIAI_DOAN]
        if sai:
            b.x(f"{m}: giai_doan không hợp lệ {sai}; dùng {', '.join(GIAI_DOAN)}"); continue
        if len(gds) > 2:
            b.w(f"{m}: đặt vào {len(gds)} giai đoạn; chọn tối đa 2 nơi kiểm soát thật sự tác động")
        if trong(r.get("ly_do")):
            b.x(f"{m}: chưa ghi ly_do")
        if m.startswith("M") and trong(r.get("kiem_soat")):
            b.x(f"{m}: kiểm soát mới chưa có tên")
        for g in gds:
            (cu_theo_gd if m in goc else moi_theo_gd)[g].append(m)
    print("Vòng đời AI của CaseCo\n")
    trong_cu = []
    for g, mo_ta in GIAI_DOAN.items():
        cu, moi = cu_theo_gd[g], moi_theo_gd[g]
        if not cu:
            trong_cu.append(g)
        print(f"  {g:<11} {' '.join(cu) or '·':<18} {('+ ' + ' '.join(moi)) if moi else ''}")
        print(f"  {'':<11} {mo_ta}")
    n_moi = sum(1 for r in ds if r.get("ma", "").startswith("M"))
    if trong_cu:
        print(f"\nGiai đoạn chưa có kiểm soát nào của Ngày 3–6: {', '.join(trong_cu)}")
        lap = [g for g in trong_cu if moi_theo_gd[g]]
        if n_moi < 2:
            b.x("cần ít nhất 2 kiểm soát mới (M1, M2) cho các giai đoạn còn trống")
        elif not lap:
            b.x("các kiểm soát mới chưa lấp giai đoạn nào còn trống")
        else:
            print(f"Kiểm soát mới đã lấp: {', '.join(lap)}")
    return b.ket("vong-doi.csv")


if __name__ == "__main__":
    sys.exit(main())

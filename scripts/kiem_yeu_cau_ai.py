#!/usr/bin/env python3
"""Chu trình 3 và Bước 5 của Lab: biến nguyên tắc thành yêu cầu kiểm được.

Đọc ngay-07/yeu-cau-kiem-duoc.csv
(ma, nguyen_tac, cau_mo_ho, yeu_cau, chi_so, nguong, du_lieu, owner, tan_suat).
Một yêu cầu kiểm được khi có chỉ số, ngưỡng bằng con số, dữ liệu để đo, người chịu trách nhiệm và nhịp kiểm.
Cách dùng: python3 scripts/kiem_yeu_cau_ai.py [--file ĐƯỜNG_DẪN]"""
import argparse
import re
import sys

from _chung import MO_HO, NGUYEN_TAC_OECD, TAN_SUAT, Bao, doc, la_custodian, trong, utf8


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="ngay-07/yeu-cau-kiem-duoc.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = doc(a.file)
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    da_dien = 0
    phu = set()
    for r in ds:
        m = r.get("ma", "?")
        o = [c for c in ("yeu_cau", "chi_so", "nguong", "du_lieu", "owner", "tan_suat") if trong(r.get(c))]
        if len(o) == 6:
            continue  # dòng mẫu chưa đụng tới
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        da_dien += 1
        nt = r.get("nguyen_tac", "")
        if nt not in NGUYEN_TAC_OECD:
            b.x(f"{m}: nguyen_tac phải là một trong {', '.join(NGUYEN_TAC_OECD)}")
        else:
            phu.add(nt)
        if not re.search(r"\d", r["nguong"]):
            b.x(f"{m}: ngưỡng “{r['nguong']}” chưa có con số nên không kiểm được")
        if MO_HO.search(r["yeu_cau"]) and not re.search(r"\d", r["yeu_cau"] + r["nguong"]):
            b.w(f"{m}: yêu cầu vẫn dùng từ mơ hồ ({MO_HO.search(r['yeu_cau']).group(0)})")
        if la_custodian(r["owner"]):
            b.x(f"{m}: owner “{r['owner']}” là bên vận hành kỹ thuật; owner phải là người chịu trách nhiệm về quyết định")
        if r["tan_suat"] not in TAN_SUAT:
            b.x(f"{m}: tan_suat phải là một trong {', '.join(sorted(TAN_SUAT))}")
        print(f"  {m} [{nt}] {r['chi_so']} {r['nguong']} · {r['owner']} · {r['tan_suat']}")
    print(f"\n{da_dien} yêu cầu đã điền, phủ {len(phu)}/5 nguyên tắc OECD.")
    if da_dien < 4:
        b.x(f"cần ít nhất 4 yêu cầu kiểm được (Chu trình 3), hiện có {da_dien}")
    return b.ket("yeu-cau-kiem-duoc.csv")


if __name__ == "__main__":
    sys.exit(main())

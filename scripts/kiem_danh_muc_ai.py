#!/usr/bin/env python3
"""Capstone Ngày 7: danh mục hệ thống AI của CaseCo, viên gạch đầu tiên của Khung quản trị AI (Checkpoint 2).

Đọc capstone/khung-ai/danh-muc-ai.csv
(ma, he_thong, la_ai, muc_dich, du_lieu, loai_quyet_dinh, nguoi_bi_anh_huong, muc_tac_dong, nguoi_can_thiep, owner)
la_ai: CO | KHONG (quy tắc cố định viết tay)   loai_quyet_dinh: HO_TRO | TU_DONG   muc_tac_dong: THAP | TRUNG_BINH | CAO
Cách dùng: python3 scripts/kiem_danh_muc_ai.py [--file ĐƯỜNG_DẪN]"""
import argparse
import sys

from _chung import Bao, doc, la_custodian, trong, utf8

COT = ["muc_dich", "du_lieu", "loai_quyet_dinh", "nguoi_bi_anh_huong", "muc_tac_dong", "owner"]


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="capstone/khung-ai/danh-muc-ai.csv")
    a = ap.parse_args()
    b = Bao()
    try:
        ds = doc(a.file)
    except FileNotFoundError:
        print(f"✗ không thấy {a.file}"); return 1
    ai = [r for r in ds if r.get("la_ai") == "CO"]
    for r in ds:
        m = r.get("ma", "?")
        if r.get("la_ai") not in ("CO", "KHONG"):
            b.x(f"{m}: la_ai phải là CO hoặc KHONG"); continue
        if r["la_ai"] == "KHONG":
            continue
        o = [c for c in COT if trong(r.get(c))]
        if o:
            b.x(f"{m}: còn trống {', '.join(o)}"); continue
        if r["loai_quyet_dinh"] not in ("HO_TRO", "TU_DONG"):
            b.x(f"{m}: loai_quyet_dinh phải là HO_TRO hoặc TU_DONG")
        if r["muc_tac_dong"] not in ("THAP", "TRUNG_BINH", "CAO"):
            b.x(f"{m}: muc_tac_dong phải là THAP, TRUNG_BINH hoặc CAO")
        if la_custodian(r["owner"]):
            b.x(f"{m}: owner “{r['owner']}” là bên vận hành kỹ thuật, không phải người chịu trách nhiệm quyết định")
        if r["muc_tac_dong"] == "CAO" and r["loai_quyet_dinh"] == "TU_DONG" and trong(r.get("nguoi_can_thiep")):
            b.w(f"{m}: tác động CAO, quyết định tự động mà chưa ghi ai có quyền xem lại và đảo quyết định")
        print(f"  {m} {r.get('he_thong', '')[:36]:<36} {r['loai_quyet_dinh']:<8} {r['muc_tac_dong']:<10} {r['owner']}")
    print(f"\n{len(ai)} hệ thống AI, {sum(r.get('muc_tac_dong') == 'CAO' for r in ai)} hệ thống tác động cao.")
    if len(ai) < 6:
        b.x(f"danh mục cần ít nhất 6 hệ thống AI, đang có {len(ai)}")
    return b.ket("danh-muc-ai.csv")


if __name__ == "__main__":
    sys.exit(main())

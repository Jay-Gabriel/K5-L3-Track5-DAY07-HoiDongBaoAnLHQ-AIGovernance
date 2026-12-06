#!/usr/bin/env python3
"""Lab 7 · Bước 7–8: danh mục hệ thống AI của CaseCo, viên gạch đầu tiên của Khung quản trị AI (Checkpoint 2).

Đọc capstone/khung-ai/danh-muc-ai.csv
(ma, he_thong, la_ai, muc_dich, du_lieu, loai_quyet_dinh, nguoi_bi_anh_huong, muc_tac_dong, nguoi_can_thiep, owner)
la_ai: CO | KHONG (quy tắc cố định viết tay)   loai_quyet_dinh: HO_TRO | TU_DONG   muc_tac_dong: THAP | TRUNG_BINH | CAO
Cột Lab B: shadow_ai (CO | KHONG), muc_rui_ro_luat (CAO | TRUNG_BINH | THAP theo Điều 9 Luật 134/2025, NĐ 142/2026 Điều 6 khoản 3), ly_do_phan_loai
CAO chỉ khi hệ thống thuộc một mục của Danh mục QĐ 33/2026; ngoài Danh mục là TRUNG_BINH (NĐ 142 Điều 9) hoặc THAP
Cách dùng: python3 scripts/kiem_danh_muc_ai.py [--file ĐƯỜNG_DẪN]"""
import argparse
import re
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
        luat = r.get("muc_rui_ro_luat", "")
        if r.get("shadow_ai") not in ("CO", "KHONG"):
            b.x(f"{m}: shadow_ai phải là CO hoặc KHONG")
        if luat not in ("CAO", "TRUNG_BINH", "THAP"):
            b.x(f"{m}: muc_rui_ro_luat phải là CAO, TRUNG_BINH hoặc THAP (Điều 9 Luật 134/2025)")
        elif trong(r.get("ly_do_phan_loai")):
            b.x(f"{m}: chưa ghi ly_do_phan_loai: đã đối chiếu mục nào của Danh mục QĐ 33/2026, vì sao ra mức này theo NĐ 142")
        elif luat == "CAO" and not re.search(r"mục\s*[IVX]+\.\d+", r["ly_do_phan_loai"], re.I):
            b.x(f"{m}: xếp CAO thì phải chỉ ra mục của Danh mục QĐ 33/2026 (vd “mục VI.5”); ngoài Danh mục thì không phải CAO theo luật (NĐ 142 Điều 6 khoản 3)")
        elif r["muc_tac_dong"] == "CAO" and not re.search(r"33/2026|QĐ\s*33", r["ly_do_phan_loai"], re.I):
            b.x(f"{m}: tác động CAO lên {r['nguoi_bi_anh_huong']}; lý do phải cho thấy đã đối chiếu Danh mục QĐ 33/2026 trước khi xếp {luat}")
        elif luat != "CAO" and r["muc_tac_dong"] == "CAO":
            b.w(f"{m}: mức luật {luat} nhưng tác động nội bộ CAO; ghi kiểm soát trong risk register và cân nhắc đề xuất bổ sung Danh mục (NĐ 142 Điều 8 khoản 1)")
        print(f"  {m} {r.get('he_thong', '')[:34]:<34} {r['loai_quyet_dinh']:<8} {r['muc_tac_dong']:<10} {luat or '·':<10} "
              f"{'shadow ' if r.get('shadow_ai') == 'CO' else ''}{r['owner']}")
    print(f"\n{len(ai)} hệ thống AI, {sum(r.get('muc_tac_dong') == 'CAO' for r in ai)} hệ thống tác động cao.")
    print(f"Theo Luật 134 và NĐ 142: " + ", ".join(f"{k} {sum(r.get('muc_rui_ro_luat') == k for r in ai)}" for k in ("CAO", "TRUNG_BINH", "THAP"))
          + f"; {sum(r.get('shadow_ai') == 'CO' for r in ai)} công cụ shadow AI.")
    if ai and not any(r.get("shadow_ai") == "CO" for r in ai):
        b.w("chưa có dòng shadow_ai = CO; thêm các công cụ shadow tìm được ở khao-sat-phan-loai.csv")
    if len(ai) < 6:
        b.x(f"danh mục cần ít nhất 6 hệ thống AI, đang có {len(ai)}")
    return b.ket("danh-muc-ai.csv")


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Lab 7 · Bước 9: sổ rủi ro AI và bản đồ nhiệt 5×5.

Đọc ngay-07/risk-register.csv
(ma, ma_he_thong, rui_ro, nhom_nist, kha_nang, tac_dong, bang_chung, kiem_soat, owner)
kha_nang, tac_dong: số nguyên 1–5. Điểm = kha_nang × tac_dong; từ 15 trở lên là rủi ro phải có kiểm soát trước khi chạy.
nhom_nist: một mã trong NHOM_NIST (scripts/_chung.py). bang_chung: con số hoặc dòng dữ liệu cụ thể, không phải cảm nhận.
Cách dùng: python3 scripts/kiem_risk_register.py"""
import re
import sys
from collections import Counter

from _chung import NHOM_NIST, Bao, doc, la_custodian, trong, utf8

COT = ["ma_he_thong", "rui_ro", "nhom_nist", "kha_nang", "tac_dong", "bang_chung", "kiem_soat", "owner"]
NGUONG = 15


def so(v):
    return int(v) if re.fullmatch(r"[1-5]", v or "") else None


def main():
    utf8()
    b = Bao()
    try:
        ds = doc("ngay-07/risk-register.csv")
    except FileNotFoundError:
        print("✗ không thấy ngay-07/risk-register.csv"); return 1
    try:
        dm = {r.get("ma", ""): r for r in doc("capstone/khung-ai/danh-muc-ai.csv")}
    except FileNotFoundError:
        dm = {}
        b.w("không thấy capstone/khung-ai/danh-muc-ai.csv nên chưa đối chiếu được ma_he_thong")
    o = Counter()
    hop_le = []
    for r in ds:
        m = r.get("ma", "?")
        thieu = [c for c in COT if trong(r.get(c))]
        if thieu:
            b.x(f"{m}: còn trống {', '.join(thieu)}"); continue
        k, t = so(r["kha_nang"]), so(r["tac_dong"])
        if k is None or t is None:
            b.x(f"{m}: kha_nang và tac_dong là số nguyên 1–5"); continue
        if r["nhom_nist"] not in NHOM_NIST:
            b.x(f"{m}: nhom_nist “{r['nhom_nist']}” không có trong NHOM_NIST"); continue
        if dm and r["ma_he_thong"] not in dm:
            b.x(f"{m}: ma_he_thong “{r['ma_he_thong']}” không có trong danh-muc-ai.csv")
        if la_custodian(r["owner"]):
            b.x(f"{m}: owner “{r['owner']}” là bên vận hành kỹ thuật, không phải người chịu trách nhiệm rủi ro")
        if not re.search(r"\d", r["bang_chung"]):
            b.w(f"{m}: bang_chung chưa có con số hay mã dòng dữ liệu nào")
        o[(k, t)] += 1
        hop_le.append((k * t, m, r))
    he = {r["ma_he_thong"] for _, _, r in hop_le}
    if len(ds) < 8:
        b.x(f"sổ rủi ro cần ít nhất 8 rủi ro, đang có {len(ds)}")
    if hop_le and "A10" not in he:
        b.x("chưa có rủi ro nào cho DriverFast (A10), hệ thống vừa làm datasheet")
    if dm and hop_le:
        if not any(dm.get(x, {}).get("shadow_ai") == "CO" for x in he):
            b.w("chưa có rủi ro nào cho một công cụ shadow AI")
        cao = [x for x, r in dm.items() if r.get("la_ai") == "CO" and r.get("muc_tac_dong") == "CAO" and x != "A10"]
        if cao and not set(cao) & he:
            b.w("ngoài DriverFast, chưa có rủi ro cho hệ thống nào nhóm ghi tác động CAO")
    for d, m, r in hop_le:
        if d >= NGUONG and len(r["kiem_soat"]) < 15:
            b.w(f"{m}: điểm {d} mà kiểm soát quá ngắn; ghi rõ làm gì, ai làm, khi nào")
    if hop_le:
        print("Bản đồ nhiệt (số rủi ro mỗi ô; dòng = tác động, cột = khả năng)\n")
        print("        " + "".join(f"  K{k} " for k in range(1, 6)))
        for t in range(5, 0, -1):
            o_dong = []
            for k in range(1, 6):
                n = o[(k, t)]
                o_dong.append(f"{'[' if k * t >= NGUONG else ' '}{n if n else '·':>2}{']' if k * t >= NGUONG else ' '} ")
            print(f"  T{t}    " + "".join(o_dong))
        print(f"\n  [ ] ô có điểm ≥ {NGUONG}: phải có kiểm soát trước khi chạy")
        print("\nBa rủi ro điểm cao nhất:")
        for d, m, r in sorted(hop_le, key=lambda x: -x[0])[:3]:
            print(f"  {m} {r['ma_he_thong']} điểm {d:>2} · {r['nhom_nist']} · {r['rui_ro'][:60]}")
        print(f"\n{len(hop_le)} rủi ro hợp lệ trên {len(he)} hệ thống, {sum(d >= NGUONG for d, _, _ in hop_le)} rủi ro điểm ≥ {NGUONG}.")
    return b.ket("risk-register.csv")


if __name__ == "__main__":
    sys.exit(main())

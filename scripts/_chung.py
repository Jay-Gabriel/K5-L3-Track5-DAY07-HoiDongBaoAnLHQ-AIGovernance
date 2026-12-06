"""Hàm dùng chung cho các script Ngày 7 (chỉ thư viện chuẩn Python)."""
import csv
import math
import re
import sys
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent

GIAI_DOAN = {
    "DINH_HINH": "Định hình bài toán: mục đích, người bị ảnh hưởng, có nên dùng AI không",
    "DU_LIEU": "Thu thập và chuẩn bị dữ liệu, gán nhãn",
    "XAY_DUNG": "Chọn đặc trưng, huấn luyện, ghi lại phiên bản",
    "KIEM_DINH": "Kiểm định trước phát hành: độ chính xác, công bằng, độ bền",
    "TRIEN_KHAI": "Đưa vào sử dụng: người dùng, giao diện, quyền con người can thiệp",
    "GIAM_SAT": "Theo dõi khi chạy thật: trôi dạt, khiếu nại, sự cố",
    "THU_HOI": "Ngừng dùng, thay thế, xóa mô hình và dữ liệu",
}
LOAI_RUI_RO = {
    "CONG_BANG": "Thiên lệch, phân biệt đối xử giữa các nhóm người",
    "GIAI_THICH": "Không minh bạch, không giải thích được quyết định",
    "BEN_VUNG": "Sai khi gặp tình huống lạ, gây mất an toàn",
    "RIENG_TU": "Xâm phạm dữ liệu cá nhân, thu thập không có cơ sở",
    "AN_NINH": "Bị tấn công, đầu độc dữ liệu, lạm dụng",
    "AO_GIAC": "Đưa ra thông tin sai nhưng nghe như đúng",
    "SO_HUU_TRI_TUE": "Dùng dữ liệu hay nội dung không có quyền",
    "TRACH_NHIEM": "Không ai chịu trách nhiệm, đổ lỗi cho máy",
}
NGUYEN_TAC_OECD = {
    "TANG_TRUONG_BAO_TRUM": "1.1 Tăng trưởng bao trùm, phát triển bền vững và phúc lợi",
    "QUYEN_CON_NGUOI": "1.2 Pháp quyền, quyền con người, giá trị dân chủ, gồm công bằng và quyền riêng tư",
    "MINH_BACH": "1.3 Minh bạch và giải thích được",
    "AN_TOAN": "1.4 Bền vững, an ninh và an toàn",
    "TRACH_NHIEM": "1.5 Trách nhiệm giải trình",
}
# Nhóm rủi ro theo NIST. Hệ thống AI tạo sinh (chatbot, công cụ viết, dịch, tóm tắt) dùng 12 nhóm của NIST AI 600-1 (2024, mục 2.1–2.12).
# Hệ thống AI không tạo sinh (chấm điểm, phân loại, dự báo) dùng 7 đặc tính đáng tin cậy của NIST AI RMF 1.0 (tiền tố RMF_).
NHOM_NIST = {
    "CBRN": "600-1 · 2.1 CBRN Information or Capabilities",
    "CONFABULATION": "600-1 · 2.2 Confabulation (bịa thông tin)",
    "DANGEROUS_CONTENT": "600-1 · 2.3 Dangerous, Violent, or Hateful Content",
    "DATA_PRIVACY": "600-1 · 2.4 Data Privacy",
    "ENVIRONMENTAL": "600-1 · 2.5 Environmental Impacts",
    "HARMFUL_BIAS": "600-1 · 2.6 Harmful Bias and Homogenization",
    "HUMAN_AI_CONFIG": "600-1 · 2.7 Human-AI Configuration",
    "INFO_INTEGRITY": "600-1 · 2.8 Information Integrity",
    "INFO_SECURITY": "600-1 · 2.9 Information Security",
    "INTELLECTUAL_PROPERTY": "600-1 · 2.10 Intellectual Property",
    "OBSCENE_CONTENT": "600-1 · 2.11 Obscene, Degrading, and/or Abusive Content",
    "VALUE_CHAIN": "600-1 · 2.12 Value Chain and Component Integration",
    "RMF_VALID_RELIABLE": "AI RMF · Valid and Reliable (đúng, tin cậy)",
    "RMF_SAFE": "AI RMF · Safe (an toàn)",
    "RMF_SECURE_RESILIENT": "AI RMF · Secure and Resilient (an ninh, chống chịu)",
    "RMF_ACCOUNTABLE_TRANSPARENT": "AI RMF · Accountable and Transparent (giải trình, minh bạch)",
    "RMF_EXPLAINABLE": "AI RMF · Explainable and Interpretable (giải thích được)",
    "RMF_PRIVACY": "AI RMF · Privacy-Enhanced (quyền riêng tư)",
    "RMF_FAIR": "AI RMF · Fair, with Harmful Bias Managed (công bằng)",
}
# Mức rủi ro theo Luật Trí tuệ nhân tạo 134/2025/QH15, Điều 9. KHONG_AP_DUNG: quy tắc viết tay, không phải hệ thống AI.
MUC_LUAT = {
    "CAO": "Điều 9 khoản 1 điểm a: có thể gây thiệt hại đáng kể đến tính mạng, sức khỏe, quyền và lợi ích hợp pháp",
    "TRUNG_BINH": "Điều 9 khoản 1 điểm b: có thể gây nhầm lẫn, tác động hoặc thao túng người dùng không nhận biết đang tương tác với AI",
    "THAP": "Điều 9 khoản 1 điểm c: các trường hợp còn lại",
    "KHONG_AP_DUNG": "Không phải hệ thống AI (quy tắc cố định viết tay); vẫn có thể vi phạm luật khác",
}
TAN_SUAT = {"MOI_QUYET_DINH", "MOI_PHIEN_BAN", "HANG_TUAN", "HANG_THANG", "HANG_QUY", "LIEN_TUC"}
CUSTODIAN = re.compile(r"\b(data engineering|it|phòng it|kỹ thuật|ky thuat|hạ tầng|team data|data team)\b", re.I)
# Từ "đẹp mà không đo được": một yêu cầu chỉ có những từ này và không có con số là chưa kiểm được.
MO_HO = re.compile(r"\b(công bằng|hợp lý|phù hợp|ổn định|tốt|đầy đủ|minh bạch|an toàn|kịp thời|đáng tin)\b", re.I)


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def doc(rel):
    p = GOC / rel if not Path(rel).is_absolute() else Path(rel)
    with open(p, encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]


def tach(s):
    return [x.strip() for x in (s or "").split(";") if x.strip()]


def trong(s):
    s = (s or "").strip()
    return not s or s in {"…", "...", "<...>"} or "…" in s


def la_custodian(owner):
    return bool(CUSTODIAN.search(owner or ""))


def cramers_v(a, b):
    """Độ liên kết giữa hai cột phân loại, 0 (không liên quan) đến 1 (biết cột này là đoán được cột kia)."""
    n = len(a)
    if n == 0:
        return 0.0
    ct, ca, cb = Counter(zip(a, b)), Counter(a), Counter(b)
    k = min(len(ca), len(cb))
    if k < 2:
        return 0.0
    chi = sum((ct.get((x, y), 0) - ca[x] * cb[y] / n) ** 2 / (ca[x] * cb[y] / n) for x in ca for y in cb)
    return math.sqrt(chi / n / (k - 1))


class Bao:
    """Gom lỗi (✗, phải sửa), cảnh báo (!, nên xem) và dòng thông tin."""

    def __init__(self):
        self.loi, self.canh_bao = [], []

    def x(self, s):
        self.loi.append(s)

    def w(self, s):
        self.canh_bao.append(s)

    def ket(self, ten):
        for s in self.canh_bao:
            print("! " + s)
        for s in self.loi:
            print("✗ " + s)
        if self.loi:
            print(f"\n{ten}: {len(self.loi)} lỗi hình thức cần sửa.")
            return 1
        print(f"\n{ten}: không còn lỗi hình thức." + (f" Có {len(self.canh_bao)} điểm nên xem lại (!)." if self.canh_bao else ""))
        return 0

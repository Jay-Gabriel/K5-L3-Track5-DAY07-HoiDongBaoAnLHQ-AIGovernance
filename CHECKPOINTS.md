# Các chặng và điểm tự kiểm · Ngày 7

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:28 | Chu trình 1 · Vòng đời AI | `ngay-07/vong-doi.csv`: K1–K8 có giai đoạn và lý do; M1, M2 cho giai đoạn còn trống | `python3 scripts/kiem_vong_doi.py` in `Kiểm soát mới đã lấp: …` và không còn `✗` |
| 0:28–0:46 | Chu trình 2 · Rủi ro AI | `ngay-07/su-co.csv` đủ 6 sự cố: loại rủi ro, giai đoạn, kiểm soát lẽ ra, `nhom_nist`, `muc_luat_vn` | `python3 scripts/kiem_su_co.py` in hai dòng "gặp nhiều nhất" và không còn `✗` |
| 0:46–1:04 | Chu trình 3 · Nguyên tắc → yêu cầu | `ngay-07/yeu-cau-kiem-duoc.csv` Y1–Y4 đủ chỉ số, ngưỡng số, dữ liệu, owner, nhịp | `python3 scripts/kiem_yeu_cau_ai.py` in `4 yêu cầu đã điền, phủ 4/5 nguyên tắc OECD` |
| 1:12–1:20 | Lab A · Bước 1 · Nguồn gốc | `ngay-07/quyet-dinh-nguon.csv` đủ 4 nguồn | `kiem_datasheet.py --bo-qua-datasheet` in `Tập huấn luyện sau khi lọc: … hồ sơ từ …`, không còn `!` về hồ sơ đã phản đối |
| 1:20–1:28 | Lab A · Bước 2 · Thành phần và nhãn | `datasheet.md` mục 2 có ít nhất ba con số | Nhóm nói được nhóm nào dưới 15% và nhóm nào có tỷ số tỷ lệ duyệt dưới 0,8 |
| 1:28–1:36 | Lab A · Bước 3 · Biến đại diện | `ngay-07/quyet-dinh-thuoc-tinh.csv` đủ 15 cột | Không còn `✗`; mỗi dòng `!` về biến đại diện đã được nhóm trả lời trong `ly_do` |
| 1:36–1:48 | Lab A · Bước 4 · Datasheet | `ngay-07/datasheet.md` mục 1–7 | Không còn `…` trong 7 mục |
| 1:48–1:56 | Lab A · Bước 5 · Kết luận | Dòng **Kết luận:**; Y5, Y6 trong `yeu-cau-kiem-duoc.csv` | `kiem_datasheet.py` (không cờ) và `kiem_yeu_cau_ai.py` in `6 yêu cầu đã điền` |
| 1:56–2:00 | Lab A · Bước 6 · Tự kiểm | Các file Lab A | `python3 -m labkit` không còn `✗` ở vòng đời, sự cố, yêu cầu, datasheet |
| 2:00–2:10 | Lab B · Bước 7 · Khảo sát và shadow AI | `ngay-07/khao-sat-phan-loai.csv` đủ 14 dòng; dòng shadow trong `danh-muc-ai.csv` | `python3 scripts/kiem_khao_sat.py` in số dòng mỗi loại, không còn `✗` |
| 2:10–2:20 | Lab B · Bước 8 · Phân loại theo Luật 134 | `muc_rui_ro_luat`, `ly_do_phan_loai` cho mọi hệ thống AI | `python3 scripts/kiem_danh_muc_ai.py` in `Theo Luật 134 và NĐ 142: CAO …` |
| 2:20–2:38 | Lab B · Bước 9 · Risk register | `ngay-07/risk-register.csv` ≥ 8 rủi ro | `python3 scripts/kiem_risk_register.py` in bản đồ nhiệt, không còn `✗` |
| 2:38–2:45 | Ghi chép | `ngay-07/lab-7.md` | `python3 -m labkit` in `Sẵn sàng nộp` |

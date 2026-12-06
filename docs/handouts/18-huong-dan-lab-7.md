# Handout 18 · Chu trình và Lab 7 từng bước

Mọi bài hôm nay là sửa một file trong `ngay-07/` rồi chạy một script. Mã viết hoa (như `KIEM_DINH`) phải chép đúng. Nhiều giá trị trong một ô thì nối bằng `;`.

## Mã dùng chung

**Giai đoạn vòng đời AI (`giai_doan`, `giai_doan_goc`)**

| Mã | Giai đoạn | Câu hỏi quản trị |
|---|---|---|
| `DINH_HINH` | Định hình bài toán | Có nên dùng AI không? Ai bị ảnh hưởng? Cơ sở pháp lý là gì? |
| `DU_LIEU` | Thu thập, chuẩn bị, gán nhãn | Dữ liệu từ đâu, ai gán nhãn, đại diện cho ai? |
| `XAY_DUNG` | Chọn đặc trưng, huấn luyện | Đặc trưng nào, phiên bản nào học từ dữ liệu nào? |
| `KIEM_DINH` | Kiểm định trước phát hành | Đúng không, công bằng không, chịu được tình huống lạ không? |
| `TRIEN_KHAI` | Đưa vào sử dụng | Ai dùng, người có quyền xem lại và đảo quyết định không? |
| `GIAM_SAT` | Theo dõi khi chạy thật | Có trôi dạt, khiếu nại, sự cố không? |
| `THU_HOI` | Ngừng dùng | Mô hình và dữ liệu được xóa, thay thế thế nào? |

**Loại rủi ro (`loai_rui_ro`):** `CONG_BANG`, `GIAI_THICH`, `BEN_VUNG`, `RIENG_TU`, `AN_NINH`, `AO_GIAC`, `SO_HUU_TRI_TUE`, `TRACH_NHIEM`.

**Nguyên tắc AI của OECD (`nguyen_tac`):** `TANG_TRUONG_BAO_TRUM` (1.1), `QUYEN_CON_NGUOI` (1.2, gồm công bằng và quyền riêng tư), `MINH_BACH` (1.3), `AN_TOAN` (1.4), `TRACH_NHIEM` (1.5).

## Chu trình 1 · Vòng đời AI (7 phút)

Mở `ngay-07/vong-doi.csv`. Với K1–K8 (kiểm soát nhóm đã làm ở Ngày 3–6), chọn giai đoạn nơi kiểm soát đó **tác động thật sự** (tối đa 2) và ghi lý do một câu.

```bash
python3 scripts/kiem_vong_doi.py
```

Máy in giai đoạn còn trống. Thêm M1, M2: kiểm soát mới, riêng cho AI, lấp các giai đoạn đó.

## Chu trình 2 · Rủi ro AI (7 phút)

Mở `ngay-07/su-co.csv`, đọc tóm tắt trong `du-lieu/su-co.csv`. Mỗi sự cố: 1–3 loại rủi ro chính, **một** giai đoạn nơi lỗi bắt đầu, và kiểm soát lẽ ra đã chặn được nó.

```bash
python3 scripts/kiem_su_co.py
```

Câu hỏi để thảo luận: iTutorGroup không dùng học máy, vì sao vẫn là bài học về quản trị AI?

## Chu trình 3 · Nguyên tắc thành yêu cầu (7 phút)

Mở `ngay-07/yeu-cau-kiem-duoc.csv`. Viết lại Y1–Y4 từ câu mơ hồ thành yêu cầu kiểm được.

| Cột | Viết gì | Ví dụ |
|---|---|---|
| `yeu_cau` | Điều phải đúng, nói bằng hành vi của hệ thống | Mỗi thư từ chối nêu lý do chính và cách khiếu nại |
| `chi_so` | Đại lượng đo được | Tỷ lệ thư từ chối có lý do |
| `nguong` | Con số, kèm đơn vị | 100%; trong 5 ngày làm việc |
| `du_lieu` | Đo trên dữ liệu nào | Nhật ký thư từ chối |
| `owner` | Chức danh chịu trách nhiệm | Trưởng phòng Tuyển dụng tài xế |
| `tan_suat` | `MOI_QUYET_DINH`, `MOI_PHIEN_BAN`, `HANG_TUAN`, `HANG_THANG`, `HANG_QUY`, `LIEN_TUC` | `MOI_PHIEN_BAN` |

```bash
python3 scripts/kiem_yeu_cau_ai.py
```

## Lab 7 · Datasheet cho DriverFast (50 phút)

**Bước 1 · Nguồn gốc (8′)** · `ngay-07/quyet-dinh-nguon.csv`

| Cột | Giá trị |
|---|---|
| `quyet_dinh` | `DUNG`, `DUNG_CO_DIEU_KIEN` hoặc `LOAI` |
| `can_cu` | Vì sao: sự đồng ý có cho mục đích huấn luyện không, nhãn do ai gán, dữ liệu có hợp pháp không |
| `loc_bo` | Dòng phải bỏ khỏi nguồn này, dạng `cot=gia_tri`; ví dụ `phan_doi_huan_luyen=co` |
| `ghi_chu` | Điều kiện khác, việc cần báo Pháp chế |

```bash
python3 scripts/kiem_datasheet.py --bo-qua-datasheet
```

Đọc bảng **Nguồn gốc** trong `ket-qua/so-lieu-datasheet.md`: cột "Tương quan điểm test với nhãn" gần 0 nghĩa là nhãn của nguồn đó gần như không liên quan tới năng lực đo được.

**Bước 2 · Thành phần và nhãn (8′)** · `ngay-07/datasheet.md` mục 2. Chạy lại script sau khi chốt nguồn. Ba câu cần trả lời bằng số:
- Nhóm nào chiếm dưới 15%?
- Nhóm nào có tỷ số tỷ lệ duyệt (thấp nhất / cao nhất) dưới 0,8? Điểm test của nhóm đó có thấp hơn không?
- Dữ liệu thiếu có dồn vào một nhóm không?

**Bước 3 · Biến đại diện và thuộc tính (8′)** · `ngay-07/quyet-dinh-thuoc-tinh.csv`

| `quyet_dinh` | Nghĩa |
|---|---|
| `KHOA` | Định danh, giữ để truy vết, không vào mô hình |
| `NHAN` | Nhãn mô hình học (đúng một cột) |
| `DAC_TRUNG` | Đầu vào của mô hình |
| `KIEM_DINH` | Không vào mô hình, giữ riêng để đo công bằng |
| `BO` | Không giữ trong tập huấn luyện |

Bảng **Biến đại diện** cho Cramér's V: 0 là không liên quan, 1 là biết cột này thì đoán được thuộc tính nhạy cảm. Từ 0,2 trở lên là đáng chú ý.

**Bước 4 · Viết datasheet (12′)** · `ngay-07/datasheet.md` mục 1, 3–7. Mỗi câu trả lời 1–3 câu, có số khi có thể.

**Bước 5 · Kết luận và điều kiện (8′)** · dòng `**Kết luận:**` là `DUNG_DUOC`, `DUNG_CO_DIEU_KIEN` hoặc `CHUA_DUNG_DUOC`. Nếu có điều kiện, viết thành Y5, Y6 trong `yeu-cau-kiem-duoc.csv`.

```bash
python3 scripts/kiem_datasheet.py
python3 scripts/kiem_yeu_cau_ai.py
```

**Bước 6 · Ghi chép và tự kiểm (6′)** · `ngay-07/lab-7.md`, rồi `python3 -m labkit`.

Câu hỏi để thảo luận trong nhóm: bỏ cột `gioi_tinh` rồi thì làm sao biết mô hình có thiên lệch theo giới không?

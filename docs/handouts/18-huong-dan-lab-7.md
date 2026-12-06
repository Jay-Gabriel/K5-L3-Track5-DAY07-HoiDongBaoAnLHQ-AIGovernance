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

## Lab A · Datasheet cho DriverFast (48 phút)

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

**Bước 6 · Tự kiểm (4′)** · `python3 -m labkit`. Ba file Lab B còn `✗` là bình thường.

Câu hỏi để thảo luận trong nhóm: bỏ cột `gioi_tinh` rồi thì làm sao biết mô hình có thiên lệch theo giới không?

## Lab B · Danh mục AI, Luật 134, risk register (38 phút)

**Bước 7 · Khảo sát và shadow AI (10′)** · đọc `du-lieu/khao-sat-ai.csv` (14 phản hồi), điền `ngay-07/khao-sat-phan-loai.csv`.

| `phan_loai` | Khi nào | `ma_danh_muc` |
|---|---|---|
| `CHINH_THUC` | Hệ thống đã có trong `danh-muc-ai.csv` | Mã A.. |
| `SHADOW` | Công cụ AI dùng mà chưa ai duyệt, chưa có trong danh mục | Mã A.. mới nhóm thêm vào danh mục, `shadow_ai = CO` |
| `TRUNG_LAP` | Cùng phòng ban, cùng công cụ với một dòng khác, chỉ khác tên gọi | Số dòng gốc |
| `TRANH_LUAN` | Chưa chắc là hệ thống AI | Để trống; lý do theo định nghĩa của OECD |

Cùng công cụ nhưng **khác phòng ban** là hai cách dùng, không phải trùng.

**Bước 8 · Phân loại theo Luật 134 (10′)** · `capstone/khung-ai/danh-muc-ai.csv`, cột `muc_rui_ro_luat` và `ly_do_phan_loai`.

| Mức (Luật 134 Điều 9 khoản 1; NĐ 142/2026 Điều 6 khoản 3) | Khi nào |
|---|---|
| `CAO` | Thuộc một mục của Danh mục hệ thống AI rủi ro cao kèm QĐ 33/2026/QĐ-TTg |
| `TRUNG_BINH` | Không thuộc Danh mục, nhưng có thể làm người dùng không nhận ra mình đang tương tác với AI hoặc nội dung do AI tạo (NĐ 142 Điều 9) |
| `THAP` | Các trường hợp còn lại |

Luật 134 Điều 9 khoản 2 nêu ba tiêu chí (quyền con người, lĩnh vực, quy mô), nhưng NĐ 142 dùng chúng để Thủ tướng lập Danh mục (Điều 8 khoản 1), không để nhà cung cấp tự xếp `CAO`. Vì vậy, trước hết đối chiếu **Danh mục hệ thống AI rủi ro cao** ban hành kèm Quyết định 33/2026/QĐ-TTg (hiệu lực 15/8/2026; 6 lĩnh vực: giáo dục, dân tộc và tôn giáo, y tế, ngân hàng, tố tụng, giao thông vận tải). Đọc phạm vi từng mục, không chỉ tên lĩnh vực: mục VI.5 (chấm điểm hồ sơ) chỉ áp cho quản lý nhà nước, dịch vụ công thuộc Bộ Xây dựng; mục VI.6 (sinh trắc học thời gian thực) chỉ áp tại đầu mối giao thông để xử lý vi phạm. Danh mục không có tuyển dụng. Hệ thống không thuộc mục nào thì theo luật là `TRUNG_BINH` hoặc `THAP`; nếu tác động nội bộ vẫn CAO, ghi ở `muc_tac_dong`, đưa vào risk register và ghi đó là ứng viên đề xuất bổ sung Danh mục (NĐ 142 Điều 8 khoản 1). Xếp `CAO` mà không chỉ ra mục của Danh mục là lỗi bị trừ điểm.

**Ví dụ thật trên cổng một cửa.** Cổng thông tin điện tử và cơ sở dữ liệu quốc gia về trí tuệ nhân tạo (https://ai.dda.gov.vn, Cục Công nghệ số và Trí tuệ nhân tạo, Bộ KH&CN) đang hoạt động. Muốn khai báo phân loại thì phải có tài khoản đã được Cục duyệt. Chưa có công cụ phân loại tự động mở công khai. Theo mục Câu hỏi thường gặp của cổng, nhà cung cấp tự phân loại và chịu trách nhiệm trước pháp luật. Hệ thống rủi ro trung bình hoặc cao phải lập hồ sơ thông báo cho Bộ KH&CN qua cổng. Mục "Hệ thống trí tuệ nhân tạo" công khai các hệ thống đã được duyệt công bố (ảnh chụp ngày 06/12/2026):

![Trang chủ cổng: biểu mẫu khai báo phân loại rủi ro cho cá nhân và tổ chức](../assets/cong-ai/cong-ai-trang-chu.jpg)

| Hệ thống đã công bố | Mức trên cổng | Câu hỏi cho nhóm |
|---|---|---|
| Aha AI Studio (Ahamove): tạo ảnh và video quảng cáo bằng AI | `TRUNG_BINH` | Khớp dòng nào trong bảng trên? So với A06, A13 của CaseCo |
| Carebot AI CXR (y tế, chẩn đoán hình ảnh) | `TRUNG_BINH` | Thuộc y tế mà vẫn không phải `CAO`: tra phạm vi các mục y tế của Danh mục và ngoại lệ NĐ 142 Điều 8 khoản 2 |
| Trợ lý AI xử lý thủ tục hành chính cho cán bộ (VNPT) | `CAO` | Thuộc mục nào của Danh mục? So với A10 DriverFast, vì sao hai mức khác nhau |

![Aha AI Studio, rủi ro trung bình](../assets/cong-ai/ahamove-aha-ai-studio-trung-binh.jpg)
![Carebot AI CXR, rủi ro trung bình](../assets/cong-ai/carebot-ai-cxr-trung-binh.jpg)
![Trợ lý AI xử lý TTHC cho cán bộ, rủi ro cao](../assets/cong-ai/vnpt-tro-ly-tthc-cao.jpg)

Mức trên cổng là mức nhà cung cấp tự khai và đã được duyệt công bố. Đó là một điểm dữ liệu để đối chiếu, không thay cho việc tự đọc Danh mục.

Nếu chưa xác định được mức rủi ro, nhà cung cấp được đề nghị Bộ KH&CN hướng dẫn phân loại trên cơ sở hồ sơ kỹ thuật (Luật 134 Điều 10 khoản 4). QĐ 367/QĐ-TTg (mục 4 điểm e) giao Bộ KH&CN làm việc này thường xuyên; trong Bộ, QĐ 2362/QĐ-BKHCN giao Viện Công nghệ số và Chuyển đổi số quốc gia chủ trì. Đến 06/12/2026 chưa thấy tài liệu hướng dẫn phân loại nào được công bố, nên lớp vẫn tự đối chiếu Danh mục QĐ 33/2026.

**Bước 9 · Risk register (18′)** · `ngay-07/risk-register.csv`, ít nhất 8 rủi ro.

| Cột | Giá trị |
|---|---|
| `nhom_nist` | Một trong 12 nhóm NIST AI 600-1 cho AI tạo sinh (`CONFABULATION`, `DATA_PRIVACY`, `INFO_SECURITY`, …) hoặc đặc tính AI RMF cho AI khác (`RMF_FAIR`, `RMF_PRIVACY`, `RMF_EXPLAINABLE`, `RMF_VALID_RELIABLE`, …); danh sách đủ trong `scripts/_chung.py` |
| `kha_nang`, `tac_dong` | Số nguyên 1–5; điểm = tích hai số |
| `bang_chung` | Có con số; rủi ro của DriverFast lấy số từ Lab A |
| `kiem_soat` | Cụ thể: ai làm gì, khi nào, ngưỡng bao nhiêu |
| `owner` | Chức danh nghiệp vụ, không phải IT hay Data Engineering |

```bash
python3 scripts/kiem_risk_register.py
python3 -m labkit
```

Câu hỏi để thảo luận: rủi ro điểm cao nhất của nhóm nằm ở DriverFast hay ở một công cụ shadow mà không ai duyệt?

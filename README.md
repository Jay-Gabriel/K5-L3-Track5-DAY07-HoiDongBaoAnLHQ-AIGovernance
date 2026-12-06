<p align="center">
  <img src="docs/assets/hero.svg" alt="Từ quản trị dữ liệu đến quản trị AI · Track 5 · Ngày 7" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%207-667085?style=flat-square">
</p>

<h3 align="center">Điều gì thay đổi khi dữ liệu thôi nằm yên<br><em>và bắt đầu ra quyết định?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), mô hình DriverFast, công ty môi giới, hãng taxi sáp nhập và mọi hồ sơ trong [`du-lieu/`](du-lieu/) là giả lập. Sáu sự cố trong [`du-lieu/su-co.csv`](du-lieu/su-co.csv) (Amazon, iTutorGroup, Microsoft Tay, Uber ở Tempe, Air Canada, Clearview AI) là sự kiện có thật, được tóm tắt lại.

Ngày 3–6 quản trị dữ liệu **khi nó nằm yên**: catalog, chất lượng, phân loại, cơ sở pháp lý. Ngày 7 hỏi điều gì đổi khi dữ liệu được dùng để **dạy một mô hình ra quyết định về người**. Nhóm đặt các kiểm soát cũ lên vòng đời AI để thấy chỗ còn trống, gắn nhãn rủi ro cho sáu sự cố thật, biến nguyên tắc AI thành yêu cầu đo được, rồi viết **datasheet** cho tập huấn luyện của DriverFast, mô hình CaseCo định dùng để duyệt nhanh hồ sơ tài xế. Cuối buổi, mỗi nhóm lập **danh mục hệ thống AI** của CaseCo, viên gạch đầu tiên của Khung quản trị AI nộp ở Checkpoint 2.

**Hình thức:** ba chu trình, Lab 7 và capstone làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. Mọi bài là sửa file CSV, Markdown rồi chạy script. Mở [`docs/lab/huong-dan-hoc-vien-ngay-7.html`](docs/lab/huong-dan-hoc-vien-ngay-7.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- chỉ ra kiểm soát nào của quản trị dữ liệu **dùng lại được** ở từng giai đoạn vòng đời AI, và giai đoạn nào **cần kiểm soát mới**;
- gắn **loại rủi ro** và **giai đoạn phát sinh** cho một sự cố AI, và nêu kiểm soát lẽ ra đã chặn được nó;
- viết lại một nguyên tắc như "AI phải công bằng" thành **yêu cầu kiểm được**: chỉ số, ngưỡng, dữ liệu, owner, nhịp kiểm;
- lập **datasheet** cho một tập huấn luyện: nguồn gốc và sự đồng ý, thành phần theo nhóm, nhãn do ai gán, **biến đại diện**, mục đích được và không được dùng.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được cả năm script của lab.

2. Mở fork Ngày 5 (phân loại, ma trận truy cập) và Ngày 6 (cơ sở pháp lý, quyền phản đối, DPIA) của nhóm: hôm nay dùng lại.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>đâu là AI?"] --> C1["0:10 Chu trình 1<br/>vòng đời AI"]
    C1 --> C2["0:28 Chu trình 2<br/>rủi ro AI, NIST, Luật 134"]
    C2 --> C3["0:46 Chu trình 3<br/>nguyên tắc → yêu cầu"]
    C3 --> L["1:12 Lab A<br/>datasheet, 48 phút"]
    L --> LB["2:00 Lab B<br/>danh mục, luật, risk register"]
    LB --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: 10 tính năng của CaseCo, tính năng nào là AI? | Câu trả lời để so lúc cuối giờ |
| 0:10–0:28 | Chu trình 1 · Vòng đời AI: đặt 8 kiểm soát của Ngày 3–6 lên 7 giai đoạn | [`ngay-07/vong-doi.csv`](ngay-07/vong-doi.csv) |
| 0:28–0:46 | Chu trình 2 · Rủi ro AI: 6 sự cố thật, loại rủi ro, nhóm NIST, mức theo Luật 134 | [`ngay-07/su-co.csv`](ngay-07/su-co.csv) |
| 0:46–1:04 | Chu trình 3 · Từ nguyên tắc đến 4 yêu cầu kiểm được | [`ngay-07/yeu-cau-kiem-duoc.csv`](ngay-07/yeu-cau-kiem-duoc.csv) (Y1–Y4) |
| 1:04–1:12 | Nghỉ | |
| 1:12–2:00 | **Lab A · Datasheet và kiểm nguồn gốc** cho DriverFast (bước 1–6) | [`ngay-07/datasheet.md`](ngay-07/datasheet.md) và hai file quyết định |
| 2:00–2:38 | **Lab B · Danh mục AI, phân loại theo luật, risk register** (bước 7–9) | `danh-muc-ai.csv`, `khao-sat-phan-loai.csv`, `risk-register.csv` |
| 2:38–2:45 | Ghi chép, `python3 -m labkit` | [`ngay-07/lab-7.md`](ngay-07/lab-7.md) |
| 2:45–3:00 | Bàn giao: phiếu ra lớp | Phiếu giấy |

Mục "Quản trị AI" của Charter làm ở nhà (handout 19).

## Lab A · Datasheet cho tập huấn luyện DriverFast (48 phút)

CaseCo muốn huấn luyện **DriverFast** từ quyết định duyệt, từ chối của nhân viên tuyển dụng, để rút thời gian duyệt hồ sơ tài xế từ 5 ngày xuống 1 ngày. Có 2.600 hồ sơ từ bốn nguồn. Đọc [`du-lieu/nguon-du-lieu.csv`](du-lieu/nguon-du-lieu.csv) và [`du-lieu/mo-ta-cot.csv`](du-lieu/mo-ta-cot.csv), rồi chạy `python3 scripts/kiem_datasheet.py --bo-qua-datasheet` sau mỗi bước. Script ghi số liệu vào `ket-qua/so-lieu-datasheet.md`.

| Giờ | Bước | File |
|---|---|---|
| 0–8′ | 1 · Nguồn gốc: mỗi nguồn dùng, dùng có điều kiện hay loại, căn cứ là gì | `ngay-07/quyet-dinh-nguon.csv` |
| 8–16′ | 2 · Thành phần và nhãn: ai ít, ai bị duyệt thấp, dữ liệu thiếu dồn vào ai | `ngay-07/datasheet.md` mục 2 |
| 16–24′ | 3 · Biến đại diện: mỗi cột làm đặc trưng, giữ để kiểm định hay bỏ | `ngay-07/quyet-dinh-thuoc-tinh.csv` |
| 24–36′ | 4 · Viết datasheet: động cơ, thu thập, gán nhãn, mục đích, phân phối, bảo trì | `ngay-07/datasheet.md` mục 1, 3–7 |
| 36–44′ | 5 · Kết luận và điều kiện: dùng được không; điều kiện viết thành yêu cầu kiểm được | `datasheet.md` dòng Kết luận; `yeu-cau-kiem-duoc.csv` Y5, Y6 |
| 44–48′ | 6 · Tự kiểm | `python3 -m labkit` (Lab B chưa làm thì còn `✗` ở ba file Lab B) |

Máy **tính số, không ra quyết định**: nó cho biết tỷ lệ duyệt theo nhóm, độ liên kết giữa các cột, nhãn của nguồn nào gần như ngẫu nhiên. Dùng hay loại một nguồn, giữ hay bỏ một cột là phán đoán của nhóm, giảng viên chấm như một hội đồng duyệt mô hình.

## Lab B · Từ một mô hình đến cả danh mục AI (38 phút)

DriverFast chỉ là một trong nhiều hệ thống AI của CaseCo. Ba bước sau đặt nó vào danh mục, xếp mức theo **Luật Trí tuệ nhân tạo 134/2025/QH15** và ghi rủi ro có bằng chứng.

| Giờ | Bước | File | Tự kiểm |
|---|---|---|---|
| 0–10′ | 7 · Khảo sát 14 phản hồi: dòng nào là hệ thống đã có, shadow AI, trùng hay còn tranh luận | `ngay-07/khao-sat-phan-loai.csv`; thêm dòng shadow vào `capstone/khung-ai/danh-muc-ai.csv` (`shadow_ai = CO`) | `python3 scripts/kiem_khao_sat.py` |
| 10–20′ | 8 · Phân loại theo luật: đối chiếu Danh mục QĐ 33/2026 trước; CAO chỉ khi thuộc một mục của Danh mục, TRUNG_BINH nếu khách có thể không nhận ra mình đang gặp AI, còn lại THAP (NĐ 142/2026 Điều 6 khoản 3) | `danh-muc-ai.csv` cột `muc_rui_ro_luat`, `ly_do_phan_loai` | `python3 scripts/kiem_danh_muc_ai.py` |
| 20–38′ | 9 · Risk register ≥ 8 rủi ro: có DriverFast (A10), một hệ thống khác có tác động CAO, một công cụ shadow; nhóm NIST, khả năng và tác động 1–5, bằng chứng có số, owner | `ngay-07/risk-register.csv` | `python3 scripts/kiem_risk_register.py` in bản đồ nhiệt 5×5 |

Bằng chứng cho rủi ro của DriverFast lấy từ Lab A: tỷ số duyệt theo vùng, V của `ten_dem`, số hồ sơ còn lại. Thủ tướng đã ban hành danh mục hệ thống AI rủi ro cao (Điều 13 khoản 4) bằng **Quyết định 33/2026/QĐ-TTg**, hiệu lực 15/8/2026, gồm 6 lĩnh vực: giáo dục, dân tộc và tôn giáo, y tế, ngân hàng, tố tụng, giao thông vận tải. Theo **Nghị định 142/2026/NĐ-CP** Điều 6 khoản 3, chỉ hệ thống thuộc Danh mục mới là `CAO`; ngoài Danh mục là `TRUNG_BINH` (Điều 9 nghị định: có thể làm người dùng không nhận ra AI) hoặc `THAP`. Lý do phải nêu đã đối chiếu mục nào của Danh mục. Mức theo luật khác tác động nội bộ: hệ thống `THAP` theo luật vẫn có thể có `muc_tac_dong = CAO` và vẫn cần kiểm soát. Ngày 8 dùng kết quả này để quyết định kiểm soát.

**Ví dụ thật từ cổng một cửa** [ai.dda.gov.vn](https://ai.dda.gov.vn) (Bộ KH&CN, ảnh chụp 06/12/2026). Cổng công khai các hệ thống AI đã được duyệt công bố, kèm mức rủi ro do nhà cung cấp tự phân loại. Câu hỏi cho từng ví dụ nằm ở [handout 18](docs/handouts/18-huong-dan-lab-7.md), bước 8.

![Trang chủ cổng thông tin điện tử và cơ sở dữ liệu quốc gia về trí tuệ nhân tạo](docs/assets/cong-ai/cong-ai-trang-chu.jpg)

| Aha AI Studio · `TRUNG_BINH` | Carebot AI CXR · `TRUNG_BINH` | Trợ lý AI xử lý TTHC (VNPT) · `CAO` |
|---|---|---|
| <img src="docs/assets/cong-ai/ahamove-aha-ai-studio-trung-binh.jpg" alt="Aha AI Studio, rủi ro trung bình" width="260"> | <img src="docs/assets/cong-ai/carebot-ai-cxr-trung-binh.jpg" alt="Carebot AI CXR, rủi ro trung bình" width="260"> | <img src="docs/assets/cong-ai/vnpt-tro-ly-tthc-cao.jpg" alt="Trợ lý AI xử lý TTHC cho cán bộ, rủi ro cao" width="260"> |

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Bỏ cột nhạy cảm không làm mô hình hết thiên lệch.** Biến đại diện và nhãn vẫn mang thông tin đó; giữ thuộc tính nhạy cảm riêng để kiểm định.
> - **Nhãn là quyết định của người.** Mô hình học từ nhãn thiên lệch sẽ lặp lại thiên lệch đó nhanh hơn.
> - **Một nguồn dữ liệu cần cơ sở pháp lý cho mục đích huấn luyện**, không chỉ cho mục đích ban đầu (Ngày 6).
> - **Yêu cầu có con số, có owner.** "Công bằng", "ổn định" không phải yêu cầu; "tỷ số tỷ lệ duyệt ≥ 0,8, Trưởng phòng Tuyển dụng kiểm mỗi phiên bản" là yêu cầu.
> - Không sửa `du-lieu/`. Không đưa dữ liệu thật vào repo hay vào trợ lý AI.

## Chấm điểm

- **Lab 7 (nhóm, 100 điểm):** ba chu trình 22 · Lab A 50 (nguồn gốc 12, thuộc tính 12, datasheet 15, kết luận 6, ghi chép 5) · Lab B 28 (danh mục và shadow 8, phân loại theo luật 8, risk register 12).
- **Capstone (nhóm):** mục "Quản trị AI" của Charter (làm ở nhà), chấm trong phần bài tập liên tục; danh mục AI của Lab B là phần đầu của Khung quản trị AI ở Checkpoint 2 (Ngày 10).
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 19](docs/handouts/19-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY07-TenNhom-AIGovernance`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit              # mốc cuối Lab 7
python3 -m labkit --capstone   # mục Quản trị AI của Charter (bài về nhà)
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 7 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 7, phiếu ra lớp và bài về nhà
du-lieu/             10 tính năng, 8 kiểm soát Ngày 3–6, 6 sự cố, 4 nguồn và 2.600 hồ sơ tài xế, mô tả cột
ngay-07/             vong-doi.csv, su-co.csv, yeu-cau-kiem-duoc.csv, quyet-dinh-nguon.csv, quyet-dinh-thuoc-tinh.csv, datasheet.md,
                     khao-sat-phan-loai.csv, risk-register.csv, lab-7.md
capstone/            khung-ai/danh-muc-ai.csv · van-hanh/charter-v0.md (mục Ngày 7)
scripts/             kiem_vong_doi.py · kiem_su_co.py · kiem_yeu_cau_ai.py · kiem_datasheet.py · kiem_danh_muc_ai.py
labkit/              python3 -m labkit [--capstone]
ket-qua/             số liệu datasheet do script ghi ra
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `giai_doan không hợp lệ` | gõ sai mã | chép đúng: `DINH_HINH`, `DU_LIEU`, `XAY_DUNG`, `KIEM_DINH`, `TRIEN_KHAI`, `GIAM_SAT`, `THU_HOI` |
| Nhiều giá trị trong một ô | phân cách sai | dùng dấu `;`, ví dụ `CONG_BANG;TRACH_NHIEM` |
| `loc_bo … phải có dạng cot=gia_tri` | điều kiện lọc viết tự do | ví dụ `phan_doi_huan_luyen=co`; nhiều điều kiện cách nhau bằng `;` |
| `ngưỡng … chưa có con số` | ngưỡng là chữ | ghi số và đơn vị: `≥ 0,8`, `≤ 5 điểm phần trăm`, `trong 3 ngày làm việc` |
| `Kết luận: phải là …` | gõ sai hay còn `…` | chọn `DUNG_DUOC`, `DUNG_CO_DIEU_KIEN` hoặc `CHUA_DUNG_DUOC` |
| Số liệu tính trên 2.600 hồ sơ | chưa quyết định nguồn nào | điền `quyet-dinh-nguon.csv` rồi chạy lại |

</details>

## Ghi công

Datasheet theo Gebru và cộng sự, *Datasheets for Datasets*, Communications of the ACM 64(12), 2021. Nguyên tắc AI của OECD (thông qua 2019, cập nhật 2024) và Khuyến nghị về Đạo đức AI của UNESCO (2021). Sự cố: Amazon theo Reuters (10/10/2018); iTutorGroup theo EEOC (2023); Uber ở Tempe theo NTSB (2019); Air Canada theo *Moffatt v. Air Canada*, 2024 BCCRT 149; Clearview AI theo cơ quan bảo vệ dữ liệu Hà Lan (2024). Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 (Điều 9, Điều 30), Bộ luật Lao động 2019 (khoản 8 Điều 3), Luật Trí tuệ nhân tạo 134/2025/QH15. Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day07**. Form không yêu cầu email, họ tên hoặc MSSV.

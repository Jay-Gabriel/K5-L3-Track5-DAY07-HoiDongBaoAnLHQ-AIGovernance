# TEAM · Track 5 · Day 07

- **Tên nhóm** Hội Đồng Bảo An LHQ
- **Lớp** AI.20K - cohort 5 (L3-4) · Track 5
- **Nhóm đọc chéo datasheet của chúng tôi** Chưa đọc chéo.

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 7 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | Jay-Gabriel | | | Hoàn thành Chu trình 1 (`ngay-07/vong-doi.csv`), Chu trình 3 và điều kiện Lab A (`ngay-07/yeu-cau-kiem-duoc.csv` Y1–Y6), Lab A Bước 1 (`ngay-07/quyet-dinh-nguon.csv` và xuất `ket-qua/so-lieu-datasheet.md`), Lab B Bước 7–8 (`ngay-07/khao-sat-phan-loai.csv`, `capstone/khung-ai/danh-muc-ai.csv`), chép nền Ngày 6 và soạn mục "Quản trị AI" trong `capstone/van-hanh/charter-v0.md`. |
| 2 | AnK17-UIT | | | Đảm nhận Chu trình 2 (`ngay-07/su-co.csv`), Lab A Bước 2–5 (`ngay-07/quyet-dinh-thuoc-tinh.csv`, hoàn thiện `ngay-07/datasheet.md` và chốt kết luận), Lab B Bước 9 (`ngay-07/risk-register.csv`), ghi chép `ngay-07/lab-7.md`, review chéo `charter-v0.md` và chạy `labkit` chốt nộp cuối buổi. |

## Vai trong ba chu trình và Lab 7

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to mô tả nguồn và sự cố, giữ giờ, đối chiếu khái niệm trên slide), **Người chạy** (chạy script, ghi kết quả vào `ngay-07/lab-7.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · vòng đời AI | Jay-Gabriel | AnK17-UIT | Jay-Gabriel |
| Chu trình 2 · rủi ro AI | AnK17-UIT | Jay-Gabriel | AnK17-UIT |
| Chu trình 3 · yêu cầu kiểm được | Jay-Gabriel | AnK17-UIT | Jay-Gabriel |
| Lab 7 | Jay-Gabriel (nguồn, Y5–Y6, khảo sát, danh mục) và AnK17-UIT (thuộc tính, datasheet, risk register, lab-7) | AnK17-UIT | Jay-Gabriel / AnK17-UIT |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @Jay-Gabriel

- Việc đã làm: Lập bản đồ kiểm soát 7 giai đoạn vòng đời AI (`ngay-07/vong-doi.csv`), viết 6 yêu cầu kiểm được kèm chỉ số và ngưỡng số (`ngay-07/yeu-cau-kiem-duoc.csv`), thẩm định nguồn gốc loại S1A/S2/S3 và lọc 23 hồ sơ phản đối trên `S1B_APP` xuất số liệu 977 hồ sơ (`ngay-07/quyet-dinh-nguon.csv`, `ket-qua/so-lieu-datasheet.md`), phân loại 14 phản hồi khảo sát phát hiện 4 công cụ shadow AI (`ngay-07/khao-sat-phan-loai.csv`), lập danh mục 15 hệ thống `A01–A15` đối chiếu QĐ 33/2026 & NĐ 142/2026 (`capstone/khung-ai/danh-muc-ai.csv`), và cập nhật mục "Quản trị AI" trong `capstone/van-hanh/charter-v0.md`.
- Điều học được: Quản trị AI đứng trên nền quản trị dữ liệu nhưng lấp khoảng trống ở `XAY_DUNG`, `KIEM_DINH`, `GIAM_SAT`; ngay cả khi đạt mốc 4/5 (`0,88` theo giới trên `S1B_APP`), nữ vẫn có điểm test trung bình cao hơn nam (`75,4` so với `73,2`) nên một ngưỡng đơn lẻ không thay được việc soi số liệu chi tiết; ngoài ra mức rủi ro thấp theo Luật 134/QĐ 33/2026 không đồng nghĩa ít tác động nội bộ, và với shadow AI thì cơ chế danh mục sống + quy trình ngoại lệ hiệu quả hơn lệnh cấm cứng nhắc.

### @AnK17-UIT

- Việc đã làm: Phân loại 6 sự cố, lập bảng quyết định cho 15 thuộc tính, hoàn thiện datasheet DriverFast, đánh giá 8 rủi ro trên 6 hệ thống và đối chiếu charter với sổ rủi ro.
- Điều học được: Mình thấy khó nhất là chọn đặc trưng khi một cột có ích cũng có thể tiết lộ tuổi hoặc giới tính. Bỏ quá nhiều cột thì mô hình còn ít dữ liệu để học. Với DriverFast, mình giữ điểm test và số vi phạm làm đầu vào dự kiến, rồi kiểm tra xem hai cột này còn mang thông tin về giới hoặc tuổi đến mức nào.

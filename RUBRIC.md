# Cách chấm · Ngày 7

## Ba lỗi bị trừ ở mọi bài

1. **Owner là Data Engineering, IT hay một phòng ban.** Owner trong `yeu-cau-kiem-duoc.csv`, `danh-muc-ai.csv` và owner của tập dữ liệu trong datasheet là chức danh nghiệp vụ; Data Engineering và IT là custodian.
2. **Sửa dữ liệu trong `du-lieu/`.** Sửa hồ sơ, nhãn hay mô tả nguồn để số đẹp là che lỗi. Chỉ sửa file trong `ngay-07/` và `capstone/`.
3. **Dùng thuộc tính được bảo vệ làm đặc trưng của mô hình tuyển chọn.** Giới tính, tuổi, tình trạng hôn nhân (Bộ luật Lao động 2019, khoản 8 Điều 3) không vào mô hình; muốn đo công bằng thì giữ riêng ở `KIEM_DINH`.

## Lab 7 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Vòng đời AI (chu trình 1) | 10 | Ít nhất 6/8 kiểm soát đặt hợp lý; có kiểm soát mới cho giai đoạn kiểm định và giám sát, lý do một câu rõ |
| Rủi ro AI (chu trình 2) | 10 | Ít nhất 5/6 sự cố có loại rủi ro chính đúng; giai đoạn phát sinh lập luận được; kiểm soát lẽ ra cụ thể |
| Yêu cầu kiểm được (chu trình 3) | 10 | Y1–Y4 mỗi dòng có chỉ số đo được, ngưỡng bằng số, dữ liệu để đo, owner là chức danh, nhịp kiểm |
| Nguồn gốc | 15 | Loại nguồn mua (cấm mua bán dữ liệu cá nhân; nhãn không đáng tin), nguồn đồng ý chung và nguồn chuyển giao cho mục đích khác; giữ nguồn có đồng ý riêng và lọc hồ sơ đã phản đối |
| Thuộc tính | 15 | Thuộc tính được bảo vệ ở `KIEM_DINH`; `ho_ten` và `thiet_bi` không làm đặc trưng vì là biến đại diện; nêu cách xử lý `nam_kinh_nghiem` bị trống lệch theo giới |
| Datasheet | 20 | Đủ 7 mục, có số; chỉ ra nhãn lặp lại thiên lệch (nhóm có điểm test không thấp hơn nhưng duyệt thấp hơn); có ít nhất 2 việc không được dùng; owner và cách xử lý yêu cầu xóa |
| Kết luận và điều kiện | 10 | Kết luận khớp số liệu; điều kiện viết thành Y5, Y6 kiểm được |
| Ghi chép | 10 | Ba câu trong `lab-7.md` trả lời bằng bằng chứng; câu 3 dẫn ít nhất một con số |

Mỗi tiêu chí chấm đủ, nửa hoặc 0. `python3 -m labkit` chỉ soát hình thức.

## Capstone (nhóm)

Danh mục hệ thống AI của CaseCo và mục "Quản trị AI" của Charter, chấm trong phần bài tập liên tục (15% điểm khóa học, chung với các ngày khác). Danh mục là phần đầu của **Khung quản trị AI** nộp ở Checkpoint 2 (Ngày 10); Ngày 8 xếp mức rủi ro, Ngày 9 đánh giá tác động, Ngày 10 kiểm định công bằng trên chính danh mục này.

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.

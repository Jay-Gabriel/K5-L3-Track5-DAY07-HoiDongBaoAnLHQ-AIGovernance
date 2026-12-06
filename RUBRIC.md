# Cách chấm · Ngày 7

## Bốn lỗi bị trừ ở mọi bài

1. **Owner là Data Engineering, IT hay một phòng ban.** Owner trong `yeu-cau-kiem-duoc.csv`, `danh-muc-ai.csv` và owner của tập dữ liệu trong datasheet là chức danh nghiệp vụ; Data Engineering và IT là custodian.
2. **Sửa dữ liệu trong `du-lieu/`.** Sửa hồ sơ, nhãn hay mô tả nguồn để số đẹp là che lỗi. Chỉ sửa file trong `ngay-07/` và `capstone/`.
3. **Dùng thuộc tính được bảo vệ làm đặc trưng của mô hình tuyển chọn.** Giới tính, tuổi, tình trạng hôn nhân (Bộ luật Lao động 2019, khoản 8 Điều 3) không vào mô hình; muốn đo công bằng thì giữ riêng ở `KIEM_DINH`.
4. **Xếp CAO theo luật mà không chỉ ra mục của Danh mục.** Theo NĐ 142/2026 Điều 6 khoản 3 điểm a, chỉ hệ thống thuộc Danh mục QĐ 33/2026 mới là `CAO`. Xếp `CAO` mà lý do không nêu mục cụ thể (vd “mục VI.5”) thì `kiem_danh_muc_ai.py` báo `✗`. Tác động nội bộ cao ghi ở `muc_tac_dong` và risk register, không ghi bằng mức luật.

## Lab 7 (nhóm, 100 điểm)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Vòng đời AI (chu trình 1) | 7 | Ít nhất 6/8 kiểm soát đặt hợp lý; có kiểm soát mới cho kiểm định và giám sát |
| Rủi ro AI (chu trình 2) | 8 | Ít nhất 5/6 sự cố đúng loại rủi ro chính; `nhom_nist` hợp lý (600-1 cho AI tạo sinh, `RMF_` cho AI khác); `muc_luat_vn` đúng ít nhất 4/6 |
| Yêu cầu kiểm được (chu trình 3) | 7 | Y1–Y4 có chỉ số, ngưỡng số, dữ liệu, owner là chức danh, nhịp kiểm |
| Lab A · Nguồn gốc | 12 | Loại S1A, S2, S3; giữ S1B và lọc hồ sơ đã phản đối |
| Lab A · Thuộc tính | 12 | Thuộc tính được bảo vệ ở `KIEM_DINH`; `ho_ten`, `thiet_bi` không làm đặc trưng; xử lý `nam_kinh_nghiem` |
| Lab A · Datasheet | 15 | Đủ 7 mục có số; chỉ ra nhãn lặp lại thiên lệch; ít nhất 2 việc không được dùng |
| Lab A · Kết luận và điều kiện | 6 | Kết luận khớp số liệu; Y5, Y6 có ngưỡng số |
| Ghi chép | 5 | Bốn câu trong `lab-7.md` có bằng chứng; câu 3 dẫn một con số |
| Lab B · Danh mục và shadow AI | 8 | Ít nhất 6/7 dòng CHINH_THUC đúng mã, 4 shadow được nhận ra và thêm vào danh mục, 2 dòng trùng trỏ đúng dòng gốc |
| Lab B · Phân loại theo Luật 134 | 8 | Mọi hệ thống AI có mức và lý do; A05, A08, A10, A11 là `THAP` theo luật (không thuộc mục nào của Danh mục, không thuộc Điều 9 NĐ 142) dù tác động nội bộ CAO; lý do của bốn hệ thống này dẫn QĐ 33/2026 và NĐ 142/2026 |
| Lab B · Risk register | 12 | ≥ 8 rủi ro, có A10, một hệ thống khác có tác động CAO, một shadow; bằng chứng có số lấy từ Lab A; rủi ro điểm ≥ 15 có kiểm soát cụ thể; owner là chức danh |

Mỗi tiêu chí chấm đủ, nửa hoặc 0. `python3 -m labkit` chỉ soát hình thức.

## Capstone (nhóm)

Mục "Quản trị AI" của Charter (làm ở nhà), chấm trong phần bài tập liên tục (15% điểm khóa học, chung với các ngày khác). Danh mục AI làm ở Lab B là phần đầu của **Khung quản trị AI** nộp ở Checkpoint 2 (Ngày 10); Ngày 8 xếp mức rủi ro, Ngày 9 đánh giá tác động, Ngày 10 kiểm định công bằng trên chính danh mục này.

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.

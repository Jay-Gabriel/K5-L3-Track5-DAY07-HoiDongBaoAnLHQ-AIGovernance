# Lab 7 · Hội Đồng Bảo An LHQ

Nhóm có hai thành viên, Jay-Gabriel và AnK17-UIT. Chưa có nhóm đọc chéo datasheet.

## Bốn câu hỏi

1. **Nội dung nhóm tranh luận nhiều nhất.** Khi xét các thuộc tính của S1B_APP, nhóm lo rằng bỏ hết các cột có thể làm biến đại diện sẽ khiến mô hình còn quá ít thông tin để học. Nếu giữ lại, mô hình vẫn có thể suy ra giới tính hoặc tuổi qua các dấu hiệu gián tiếp. Nhóm chốt bỏ họ tên và thiết bị, giữ riêng số năm kinh nghiệm để kiểm định vì chính việc để trống ô này cũng liên quan đến giới tính (V = 0,30). Hai đầu vào dự kiến là điểm bài test và số vi phạm, đều phải qua kiểm định Y5 trước khi dùng.
2. **Số liệu khiến nhóm bất ngờ.** Từ 2.600 hồ sơ ở bốn nguồn, sau khi rà soát mục đích sử dụng và căn cứ đồng ý theo Luật 91/2025, nhóm loại 900 hồ sơ S1A_APP, 450 hồ sơ môi giới và 250 hồ sơ đối tác. Trong 1.000 hồ sơ S1B_APP còn lại, 23 ứng viên đã phản đối huấn luyện. Như vậy chỉ còn 977 hồ sơ đủ điều kiện về nguồn và sự đồng ý. Nhóm dùng 977 hồ sơ này làm cơ sở đánh giá cho datasheet. Việc sử dụng còn phụ thuộc các kiểm định Y5 và Y6.
3. **Bỏ cột giới tính có đủ không?** Tên đệm có V = 1,00 với giới tính trong tập sau lọc. Ngay cả sau khi bỏ họ tên, dấu hiệu thiếu kinh nghiệm vẫn có V = 0,30. Do đó bảng thuộc tính giữ kinh nghiệm ở phần kiểm định, còn mô hình chỉ nhận điểm test và số vi phạm.
4. **Mức luật và tác động nội bộ.** Theo phân loại của lab, A10 có mức THAP nhưng một đề xuất sai có thể tước cơ hội việc làm. Mục VI.5 của Danh mục chỉ bao phủ phạm vi quản lý nhà nước, dịch vụ công nêu trong mục. Tương tự, A11 mở ca làm việc trong doanh nghiệp, còn mục VI.6 đề cập nhận dạng sinh trắc học ở đầu mối giao thông để xử lý vi phạm.

## Câu hỏi mang sang Ngày 8

Muốn đánh giá việc bổ sung tuyển dụng vào Danh mục, cần đo số người bị ảnh hưởng, thời gian mất cơ hội việc làm, tỷ lệ từ chối sai theo nhóm và tỷ lệ đảo quyết định sau khiếu nại. Để kiểm tra quyền giám sát của nhân viên có thực chất, lấy mẫu quyết định từ chối, đối chiếu thời điểm xem hồ sơ, lý do và quyền sửa với nhật ký hệ thống. Y4 đặt ngưỡng 100% có người xác nhận. Một chữ ký chưa chứng minh người duyệt đã xem bằng chứng.

## Đối chiếu charter và nguồn lập bài

Danh mục ghi 11 hệ thống AI, trong đó 6 hệ thống tác động nội bộ cao. Sổ rủi ro ưu tiên A12 (25 điểm), A13 và A10 (cùng 20 điểm). Đây là điểm đánh giá của bài lab, không phải tần suất sự cố đo được. Mục Quản trị AI của charter khớp các ngưỡng Y1–Y6 và quyết định giữ tách biệt tuổi, giới và hôn nhân. Mô tả A10 trong danh mục còn liệt kê loại xe, khu vực và kinh nghiệm trong dữ liệu đầu vào nghiệp vụ. Khi triển khai phải lấy đúng hai đặc trưng trong bảng quyết định thuộc tính.

AI hỗ trợ soạn phân loại, kiểm soát và kết luận. Căn cứ gồm [sáu tình huống S1–S6](../du-lieu/su-co.csv), [khảo sát nội bộ](../du-lieu/khao-sat-ai.csv), [số liệu sau lọc](../ket-qua/so-lieu-datasheet.md), [danh mục của nhóm](../capstone/khung-ai/danh-muc-ai.csv) và [hướng dẫn phân loại của lab](../docs/handouts/18-huong-dan-lab-7.md). S2 dùng quy tắc tuổi viết tay. S6 xét tình huống thu ảnh xây kho nhận diện, chưa có dữ kiện cho thấy triển khai tại địa điểm và mục đích thuộc VI.6.

Với giả định phân loại các tình huống theo quy định Việt Nam trong bài tập, S4 thuộc mục VI.1 vì hệ thống tự hành trực tiếp điều khiển xe trên đường, ảnh hưởng đến an toàn của người đi bộ. [Quyết định 33/2026/QĐ-TTg](https://vanban.chinhphu.vn/?docid=218658&orggroupid=3&pageid=27160)

# Datasheet tập dữ liệu DriverFast

**Nhóm:** Hội Đồng Bảo An LHQ
**Phiên bản:** S1B_APP sau lọc phản đối, 977 hồ sơ giả lập, lập ngày 08/12/2026.

## 1. Động cơ

Bộ phận Tuyển dụng tài xế CaseCo muốn rút ngắn thời gian duyệt hồ sơ. DriverFast đề xuất duyệt hoặc từ chối cho nhân viên tuyển dụng xem lại. Hồ sơ bài lab không xác định đơn vị cấp kinh phí.

## 2. Thành phần

Mỗi dòng là một lần nộp hồ sơ. Trong 977 dòng, nam chiếm 88%, nữ 12%. Theo tuổi, dưới 30 chiếm 27%, 30–39 chiếm 43%, 40–49 chiếm 26% và 50+ chiếm 4%. Theo nơi cư trú, nội thành chiếm 44%, ngoại thành 37%, tỉnh lân cận 20% (tỷ trọng làm tròn).

Hai nhóm dưới 15% là nữ và người từ 50 tuổi. Nhóm 50+ có tỷ số duyệt 0,77 dù điểm test trung bình 74,1 cao hơn nhóm 30–39 (73,0). Ở tỉnh lân cận, tỷ số là 0,66 với điểm 73,0 so với 73,6 ở cả hai vùng còn lại.

Kinh nghiệm lái xe bị bỏ trống ở 25% hồ sơ nữ và 3% hồ sơ nam. Tên đệm suy ra từ họ tên có Cramér’s V bằng 1,00 với giới, dấu hiệu trống kinh nghiệm có V bằng 0,30 với giới, còn thiết bị có V bằng 0,33 với tuổi.

## 3. Thu thập

- S1A_APP gồm 900 hồ sơ tự nộp để xét tuyển. Điều khoản cải thiện dịch vụ quá chung nên loại cả nguồn.
- S1B_APP gồm 1.000 hồ sơ tự nộp để xét tuyển, có chọn ô đồng ý riêng cho huấn luyện sau khi ẩn tên. Loại 23 hồ sơ đã phản đối.
- S2_MOI_GIOI gồm 450 hồ sơ mua từ môi giới, thiếu bằng chứng đồng ý và mục đích thu ban đầu. Loại toàn bộ. Tương quan điểm test với nhãn do môi giới gán là −0,11.
- S3_DOI_TAC gồm 250 hồ sơ chuyển giao khi sáp nhập để vận hành đội xe. Loại vì mục đích huấn luyện vượt phạm vi chuyển giao và hãng cũ dùng tiêu chí tuyển riêng.

## 4. Tiền xử lý và gán nhãn

Nhãn ket_qua ghi quyết định lịch sử của nhân viên tuyển dụng CaseCo. Nguồn S1B_APP không ghi thang chấm của từng nhân viên. Nữ có điểm trung bình 75,4 so với 73,2 ở nam nhưng tỷ lệ được duyệt là 48% so với 54%. Mô hình học lại các quyết định này có thể lặp lại chênh lệch đó.

Sau khi lọc nguồn và phản đối, bỏ họ tên, thiết bị và loại xe. Chỉ dùng điểm test và số vi phạm làm đầu vào dự kiến. Giữ mã hồ sơ để truy vết, tách tuổi, giới, hôn nhân, khu vực và dữ liệu kiểm định khỏi đầu vào. Không điền kinh nghiệm thiếu bằng 0.

## 5. Mục đích sử dụng

Dùng để nghiên cứu khả năng hỗ trợ xét tuyển tài xế sau khi đạt Y5 và Y6. Dành riêng dữ liệu kiểm thử trước khi huấn luyện và báo cáo kết quả theo nhóm. Cấm tự động từ chối ứng viên, dùng để xếp thưởng tài xế đang hoạt động hoặc tái sử dụng cho quảng cáo.

## 6. Phân phối

Áp dụng ma trận Ngày 5 theo vai trò, lớp dữ liệu và mục đích. Nhà khoa học dữ liệu chỉ nhận thống kê nhóm trong phạm vi quyền hiện có. Huấn luyện cấp hồ sơ cần quyền riêng cho DriverFast do owner phê duyệt, trong môi trường hạn chế với nhật ký truy cập. Tách bảng liên kết mã khỏi tập đặc trưng và không xuất hồ sơ ra ngoài CaseCo.

## 7. Bảo trì

Trưởng phòng Tuyển dụng tài xế chịu trách nhiệm duyệt từng phiên bản. Rà soát hằng tháng và cập nhật danh sách phản đối trước mỗi lần trích xuất. Khi có yêu cầu xóa hoặc phản đối, tra mã hồ sơ, chặn tái nhập, xử lý các bản sao theo phạm vi yêu cầu và truy vết phiên bản mô hình đã dùng dòng đó. Owner quyết định tạm dừng phiên bản bị ảnh hưởng, huấn luyện lại từ tập đã lọc và kiểm định trước khi phát hành.

**Kết luận:** DUNG_CO_DIEU_KIEN

Tỷ số duyệt theo tuổi và vùng đều dưới 0,80. Trước khi dùng, Y5 yêu cầu chênh lệch tỷ lệ duyệt trong cùng khoảng điểm tối đa 5 điểm phần trăm và V của từng đặc trưng dưới 0,20. Y6 yêu cầu không sót hồ sơ phản đối và sai lệch tối đa 5% khi chấm mù 100 hồ sơ. Chưa có kết quả kiểm thử chứng minh đã đạt hai điều kiện.

Nguồn đối chiếu gồm [bảng số liệu](../ket-qua/so-lieu-datasheet.md), [mô tả nguồn](../du-lieu/nguon-du-lieu.csv) và [Y1–Y6](yeu-cau-kiem-duoc.csv).

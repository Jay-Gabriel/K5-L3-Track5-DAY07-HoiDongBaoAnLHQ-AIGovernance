# Khung quản trị AI của CaseCo (bắt đầu từ Ngày 7)

Đây là phần thứ hai của capstone, nộp ở **Checkpoint 2 (Ngày 10)**. Thư mục này lớn dần qua các ngày:

| Ngày | Thêm vào thư mục này |
|---|---|
| 7 | `danh-muc-ai.csv`: danh mục hệ thống AI, ai bị ảnh hưởng, ai chịu trách nhiệm |
| 8 | Xếp mức rủi ro theo khung pháp lý về AI cho từng hệ thống |
| 9 | Đánh giá tác động cho hệ thống rủi ro cao nhất |
| 10 | Kiểm định công bằng, ghép thành Khung quản trị AI hoàn chỉnh |

## Cách điền `danh-muc-ai.csv`
- Lấy 10 tính năng trong `du-lieu/tinh-nang.csv`, cộng thêm hệ thống nhóm biết từ các ngày trước.
- `la_ai`: `CO` nếu hệ thống học từ dữ liệu, `KHONG` nếu là quy tắc cố định viết tay. Quy tắc vẫn ghi vào danh mục,
  vì vụ iTutorGroup cho thấy một quy tắc viết tay cũng gây phân biệt đối xử; chỉ không bắt buộc điền các cột còn lại.
- `loai_quyet_dinh`: `HO_TRO` nếu con người ra quyết định cuối, `TU_DONG` nếu hệ thống tự quyết.
- `muc_tac_dong`: `CAO` khi quyết định ảnh hưởng tới sinh kế, an toàn, quyền lợi của một người cụ thể.
- `nguoi_can_thiep`: ai có quyền xem lại và đảo quyết định. Bắt buộc với hệ thống `CAO` và `TU_DONG`.
- `owner`: người chịu trách nhiệm về quyết định, không phải Data Engineering hay IT.

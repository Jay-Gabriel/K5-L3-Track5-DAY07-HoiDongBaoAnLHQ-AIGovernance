# Khung quản trị AI của CaseCo (bắt đầu từ Ngày 7)

Đây là phần thứ hai của capstone, nộp ở **Checkpoint 2 (Ngày 10)**. Thư mục này lớn dần qua các ngày:

| Ngày | Thêm vào thư mục này |
|---|---|
| 7 | `danh-muc-ai.csv` (Lab B): danh mục hệ thống AI kể cả shadow AI, ai bị ảnh hưởng, ai chịu trách nhiệm, mức rủi ro **sơ bộ** theo Luật 134. Sau buổi: Charter quản trị AI |
| 8 | Xếp mức rủi ro chính thức, kèm bằng chứng, cho từng hệ thống |
| 9 | Đánh giá tác động cho hệ thống rủi ro cao nhất (cấu trúc theo ISO/IEC 42005) |
| 10 | Kiểm định công bằng, ghép thành Khung quản trị AI hoàn chỉnh |

## Cách điền `danh-muc-ai.csv`
- Lấy 10 tính năng trong `du-lieu/tinh-nang.csv`, cộng thêm hệ thống nhóm biết từ các ngày trước.
- `la_ai`: `CO` nếu hệ thống học từ dữ liệu, `KHONG` nếu là quy tắc cố định viết tay. Quy tắc vẫn ghi vào danh mục,
  vì vụ iTutorGroup cho thấy một quy tắc viết tay cũng gây phân biệt đối xử; chỉ không bắt buộc điền các cột còn lại.
- `loai_quyet_dinh`: `HO_TRO` nếu con người ra quyết định cuối, `TU_DONG` nếu hệ thống tự quyết.
- `muc_tac_dong`: `CAO` khi quyết định ảnh hưởng tới sinh kế, an toàn, quyền lợi của một người cụ thể.
- `nguoi_can_thiep`: ai có quyền xem lại và đảo quyết định. Bắt buộc với hệ thống `CAO` và `TU_DONG`.
- `owner`: người chịu trách nhiệm về quyết định, không phải Data Engineering hay IT.
- `shadow_ai`: `CO` nếu nhân viên đang dùng mà chưa ai duyệt (tìm ra từ `du-lieu/khao-sat-ai.csv`), `KHONG` với hệ thống chính thức.
- `muc_rui_ro_luat`: `CAO`, `TRUNG_BINH`, `THAP` theo Điều 9 khoản 1 Luật Trí tuệ nhân tạo 134/2025/QH15 và Điều 6 khoản 3 Nghị định 142/2026/NĐ-CP; `KHONG_AP_DUNG` cho quy tắc viết tay.
  Đối chiếu trước Danh mục hệ thống AI rủi ro cao kèm Quyết định 33/2026/QĐ-TTg (Điều 13 khoản 4, hiệu lực 15/8/2026). `CAO` chỉ khi thuộc một mục của danh mục, và lý do ghi số mục (vd “mục VI.5”); không ghi thì script báo ✗ và đó là lỗi bị trừ. Ngoài danh mục: `TRUNG_BINH` nếu người dùng có thể không nhận ra AI (NĐ 142 Điều 9), còn lại `THAP`.
  Hệ thống `THAP` theo luật mà `muc_tac_dong = CAO` thì lý do phải cho thấy đã đối chiếu QĐ 33/2026; vẫn quản trị như rủi ro cao trong nội bộ.
- `ly_do_phan_loai`: một câu: đã đối chiếu mục nào của QĐ 33/2026, vì sao thuộc hoặc không thuộc, mức theo NĐ 142, và (nếu tác động CAO) vì sao vẫn cần kiểm soát.

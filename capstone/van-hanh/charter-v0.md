# Charter quản trị dữ liệu CaseCo · v0 · Nhóm Hội Đồng Bảo An LHQ

> Charter này lớn dần qua 13 ngày. Chép các mục đã điền ở Ngày 2–6 từ fork Ngày 6, kể cả phần sửa theo phản hồi. Ngày 7 điền mục "Quản trị AI". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Điền ở Ngày 5: chép bảng RACI nhóm làm ở Ngày 2 vào đây (bắt buộc cho Checkpoint 1). Ngày 12 rà lại.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4 (chép từ fork Ngày 4).

> Thay dòng "Điền ở Ngày 4." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Owner chương trình chất lượng dữ liệu (chức danh): <một chức danh, không phải đơn vị hay Data Engineering>
> - CDE trọng yếu và số quy tắc của mỗi CDE: <từ capstone/chat-luong/quy-tac-cde.md>
> - Mức sự cố 1/2/3 và SLA khoanh vùng: <từ capstone/chat-luong/sla.csv>
> - Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: <...>
> - Lineage cột và thay đổi nguồn nguy hiểm nhất: <link capstone/chat-luong/lineage-cot.md>
> - Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: <...>
> - Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): <một ví dụ của CaseCo>
> - Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): <...>
> - Nhịp rà quy tắc và ngưỡng: <...>

## Phân loại, truy cập và vòng đời

Điền ở Ngày 5.

> Thay dòng "Điền ở Ngày 5." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Bốn lớp dữ liệu của CaseCo và quy tắc xử lý tối thiểu của mỗi lớp (lưu, truyền, chia sẻ, dán vào công cụ AI): <...>
> - Cách lớp nội bộ khớp với phân loại pháp lý (dữ liệu cá nhân cơ bản, nhạy cảm; dữ liệu quan trọng, cốt lõi): <...>
> - Ai duyệt phân loại một trường mới, và trong bao lâu: <...>
> - Mô hình truy cập (RBAC, ABAC hay kết hợp) và một ví dụ điều kiện ABAC: <link ngay-05/ma-tran-truy-cap.csv>
> - Ai duyệt cấp quyền vào dữ liệu Hạn chế, và nhịp rà quyền: <...>
> - Kỹ thuật bảo vệ cho từng lớp khi lưu, khi hiển thị, khi đưa sang phân tích: <...>
> - Khóa token và khóa mã hóa do ai giữ, ở đâu: <...>
> - Lịch lưu giữ, người ký lệnh xóa, cách lưu bằng chứng xóa, và ai được đặt hoặc gỡ lệnh giữ pháp lý: <link ngay-05/lich-luu-giu.csv>
> - Một câu hỏi về căn cứ pháp lý đã gửi Pháp chế và đang chờ trả lời: <...>

## Bảo vệ dữ liệu cá nhân

- Cơ sở pháp lý cho ba hoạt động xử lý chính của CaseCo, theo Luật 91/2025 (Điều 9 hoặc Điều 19): (1) Điều phối đặt xe và chăm sóc khách hàng dựa trên thực hiện thỏa thuận với khách hàng (Điều 19 khoản 1 điểm d); (2) Lưu hóa đơn và chứng từ thanh toán trên hệ thống kế toán dựa trên quy định pháp luật khác (Điều 19 khoản 1 điểm đ — Luật Kế toán 88/2015 Điều 41); (3) Tiếp thị SMS, chạy đối tượng quảng cáo, phân tích hành vi và huấn luyện mô hình gợi ý điểm đến dựa trên sự đồng ý tách riêng theo từng mục đích (Điều 9). Không được chia sẻ dữ liệu sang đối tác bên thứ ba hoặc xuất Excel ra ngoài khi chưa có cơ sở pháp lý riêng.
- Cách xin, lưu bằng chứng và cho rút lại sự đồng ý (theo từng mục đích, không mặc định): Mỗi mục đích một ô chọn để trống (không tick sẵn, không gộp nhiều mục đích, không ép đồng ý mới cho đặt xe/nhận chuyến), thông báo rõ loại dữ liệu nhạy cảm trước khi đồng ý (Nghị định 356/2025 Điều 6). Hệ thống lưu log append-only gồm ID chủ thể, dấu thời gian, phiên bản thông báo và lựa chọn cụ thể; cho phép rút lại ngay trong Cài đặt ứng dụng (không hiệu lực hồi tố, không bắt gửi đơn giấy).
- Quy trình yêu cầu của chủ thể: kênh nhận, cách xác minh, owner chịu hạn, thời hạn theo Nghị định 356 Điều 5: Tiếp nhận qua nút trong app, email và tổng đài; xác minh danh tính qua phiên đăng nhập hoặc OTP/thông tin định danh trước khi xử lý; đối chiếu đầy đủ 9 hệ thống và bản sao theo lineage trong `ngay-06/ban-do-muc-dich.csv` (do Trưởng khối Vận hành / Trưởng bộ phận Chăm sóc khách hàng / Trưởng Marketing chịu hạn theo miền dữ liệu, với sự giám sát của Người phụ trách bảo vệ dữ liệu). Thời hạn: phản hồi trong 2 ngày làm việc; thực hiện xem/sửa/cung cấp trong 10 ngày (15 ngày nếu có bên ngoài), rút đồng ý/hạn chế/phản đối trong 15 ngày (20 ngày nếu có bên ngoài), xóa trong 20 ngày (30 ngày nếu có bên ngoài), gia hạn tối đa 1 lần và có log bằng chứng xóa.
- Danh sách các chặng chuyển dữ liệu ra nước ngoài và tình trạng hồ sơ đánh giá: (1) Đồng bộ tệp đối tượng quảng cáo sang nền tảng bên thứ ba ở nước ngoài và sao lưu hằng tuần cơ sở dữ liệu vận hành lên đám mây vùng Singapore; (2) Trong dự án FaceCheck/SafeScore: gửi `anh_khuon_mat`, `anh_cccd` sang API FaceCheck Pte. Ltd. (Singapore), sao lưu hằng đêm kho tài xế sang Singapore, và luồng SDK phân tích bên thứ ba chưa rõ vị trí máy chủ (xếp diện nước ngoài cho tới khi xác minh). Tình trạng: chưa mở chạy thực tế — bắt buộc lập và nộp hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài (Mẫu 09 kèm hợp đồng xử lý dữ liệu theo Nghị định 356 Điều 18) tới A05 Bộ Công an trong 60 ngày kể từ ngày chuyển đầu tiên (Luật 91 Điều 20).
- DPIA đã làm, kết luận, rủi ro còn lại và người ký: Nhóm đã lập DPIA 6 bước cho tính năng FaceCheck và SafeScore tại `ngay-06/dpia.md` cùng bảng rủi ro 8 mục; rủi ro còn lại cao nhất hiện ở mức điểm 4 (`QUYET_DINH_TU_DONG` khi khóa/hạ ưu tiên chuyến và `KHONG_MINH_BACH` về cơ sở pháp lý/đồng ý khi nhận chuyến), kết luận DUNG đối với cấu hình hiện tại cho tới khi tắt SDK thu thừa, cắt điều khoản FaceCheck dùng ảnh train model, xin ý kiến Pháp chế và hoàn tất hồ sơ Mẫu 09/10; người ký nghiệp vụ: Trưởng khối Vận hành & Trưởng nhóm Quản lý tài xế cùng Người phụ trách bảo vệ dữ liệu.
- Kỹ thuật tăng cường quyền riêng tư cho dữ liệu chia sẻ, công bố (k, l, ngưỡng gộp tối thiểu): Áp dụng khái quát hóa cột gần định danh theo cấu hình tại `ngay-06/khai-quat.json`, kiểm soát đạt `k`-ẩn danh (`k ≥ 3` với tập 12 dòng và `k ≥ 5` với tập 300 chuyến), kiểm tra `l`-đa dạng (`l ≥ 2`) để chống lộ thuộc tính nhạy cảm ở các nhóm đồng nhất, kết hợp loại bỏ nhóm nhỏ vượt ngưỡng tối đa 5% số dòng và không công bố định danh trực tiếp.
- Nhân sự bảo vệ dữ liệu cá nhân và người nhận báo cáo vi phạm: Người phụ trách bảo vệ dữ liệu (DPO) là đầu mối tiếp nhận báo cáo sự cố, phối hợp với Trưởng khối Vận hành và Trưởng nhóm Quản lý tài xế kích hoạt quy trình ứng phó: bên xử lý báo ngay cho CaseCo, CaseCo lập biên bản, thông báo cơ quan chuyên trách (A05) theo Mẫu 08 (Nghị định 356 Điều 28) và thông báo trực tiếp tới chủ thể bị ảnh hưởng chậm nhất trong 72 giờ kể từ khi phát hiện nếu liên quan dữ liệu vị trí hoặc sinh trắc học (Nghị định 356 Điều 29), lưu hồ sơ vi phạm tối thiểu 5 năm sau khi khắc phục.

## Quản trị AI

- Số hệ thống AI trong danh mục, số hệ thống tác động cao, hệ thống ưu tiên quản trị trước và vì sao: Danh mục tại [capstone/khung-ai/danh-muc-ai.csv](../khung-ai/danh-muc-ai.csv) ghi nhận 15 công cụ/quy tắc, gồm **11 hệ thống AI** (7 chính thức và 4 shadow AI: `A12–A15`) và 4 quy tắc viết tay (`A02, A04, A07, A09` — lưu ý `A07` loại trên 60 tuổi tuy không phải AI vẫn cần loại bỏ vì rủi ro phân biệt đối xử). Trong 11 hệ thống AI có **6 hệ thống tác động `CAO`**: 4 hệ thống chính thức ảnh hưởng trực tiếp sinh kế (`A10 DriverFast`, `A11 FaceCheck`, `A08 SafeScore`, `A05 Phát hiện gian lận`) và 2 shadow AI làm rò rỉ bí mật DB/PII (`A12 Trợ lý lập trình`, `A13 ChatMau`). Theo Luật 134/2025 và NĐ 142/2026: 0 hệ thống `CAO` thuộc Danh mục QĐ 33/2026, 2 hệ thống `TRUNG_BINH` (`A06`, `A13` theo Điều 9 NĐ 142) và 9 `THAP`. Ưu tiên xử lý ngay các công cụ shadow lộ dữ liệu thật (`A12, A13`) kèm ban hành chính sách AI + quy trình ngoại lệ (cho `A14, A15`) và áp kiểm soát nội bộ mức cao cho `A10, A11, A08, A05` (đồng thời cân nhắc đề xuất bổ sung nhóm tuyển dụng vào Danh mục QĐ 33/2026 theo NĐ 142 Điều 8 khoản 1).
- Kiểm soát của quản trị dữ liệu (Ngày 3–6) được dùng lại ở giai đoạn nào của vòng đời AI: Theo bản đồ tại [ngay-07/vong-doi.csv](../../ngay-07/vong-doi.csv), tám kiểm soát Ngày 3–6 phủ tốt hai đầu vòng đời: `DINH_HINH` (`K6` cơ sở pháp lý & đồng ý riêng cho huấn luyện, `K7` DPIA), `DU_LIEU` (`K1` catalog/lineage, `K2` chất lượng, `K3` phân loại trường, `K4` ma trận truy cập), `TRIEN_KHAI` (`K4` phân quyền can thiệp quyết định), `GIAM_SAT` (`K2` chất lượng dữ liệu chạy thật, `K8` quyền xóa/phản đối của chủ thể) và `THU_HOI` (`K5` lịch lưu giữ/tiêu hủy có bằng chứng).
- Kiểm soát mới riêng cho AI và giai đoạn của nó (ví dụ kiểm định trước phát hành, giám sát trôi dạt): Bổ sung 3 kiểm soát mới cho phần lõi của mô hình AI trong [ngay-07/vong-doi.csv](../../ngay-07/vong-doi.csv): `M2` ở giai đoạn `XAY_DUNG` (lập model card, sổ đăng ký phiên bản mô hình gắn nguồn dữ liệu và kiểm tra/loại biến đại diện có Cramér's V ≥ 0,20); `M1` ở giai đoạn `KIEM_DINH` (đo độ chính xác, công bằng và độ bền theo nhóm trên tập kiểm thử giữ riêng trước khi ký phát hành từng phiên bản); `M3` ở giai đoạn `GIAM_SAT` (giám sát trôi dạt phân bố `PSI < 0,20`, tỷ lệ duyệt theo nhóm và khiếu nại hằng tháng kèm ngưỡng tạm dừng khẩn cấp).
- Quy tắc bắt buộc datasheet trước khi một tập dữ liệu được dùng để huấn luyện, và ai duyệt datasheet: Mọi tập dữ liệu huấn luyện phải có datasheet 7 mục hoàn chỉnh ([ngay-07/datasheet.md](../../ngay-07/datasheet.md)) chứng minh nguồn hợp pháp, có đồng ý riêng cho huấn luyện và đã lọc sạch bản ghi phản đối (`S1B_APP` sau lọc còn 977 hồ sơ, loại 23 hồ sơ phản đối cùng toàn bộ `S1A_APP`, `S2_MOI_GIOI`, `S3_DOI_TAC` theo `ngay-07/quyet-dinh-nguon.csv`). Chữ ký duyệt datasheet và quyết định sử dụng tập dữ liệu thuộc về **Owner tập dữ liệu / Owner nghiệp vụ** (ví dụ Trưởng phòng Tuyển dụng tài xế đối với DriverFast), không giao cho Data Engineering hay IT.
- Thuộc tính nhạy cảm được giữ riêng để kiểm định thay vì đưa vào mô hình: Các thuộc tính được bảo vệ (`gioi_tinh`, `tuoi`, `hon_nhan` theo Bộ luật Lao động 2019 khoản 8 Điều 3) tuyệt đối không đưa vào tập đặc trưng huấn luyện mô hình tuyển chọn nhưng không xóa hẳn mà phân loại `KIEM_DINH` trong [ngay-07/quyet-dinh-thuoc-tinh.csv](../../ngay-07/quyet-dinh-thuoc-tinh.csv), lưu tách biệt có phân quyền hạn chế để đo lường công bằng trước phát hành và ở Ngày 10; đồng thời xử lý các biến đại diện như `ho_ten` (tên đệm có Cramér's V = 1,00 với giới tính), `thiet_bi` (V = 0,33 với nhóm tuổi) và cơ chế thiếu dữ liệu `nam_kinh_nghiem` (trống 25% ở nữ so với 3% ở nam, V = 0,30).
- Bốn yêu cầu kiểm được rút từ nguyên tắc AI của OECD (chỉ số, ngưỡng, owner, nhịp kiểm): Chi tiết tại [ngay-07/yeu-cau-kiem-duoc.csv](../../ngay-07/yeu-cau-kiem-duoc.csv): (1) `Y1` Quyền con người — tỷ số tỷ lệ duyệt giữa nhóm thấp nhất và cao nhất ≥ 0,80 với nhóm ≥ 30 hồ sơ, Trưởng phòng Tuyển dụng tài xế kiểm mỗi phiên bản (kèm điều kiện `Y5` chênh lệch theo cùng khoảng điểm test ≤ 5 điểm phần trăm và V < 0,20); (2) `Y2` Minh bạch — 100% thư từ chối nêu 2–3 lý do chính + kênh khiếu nại và phản hồi trong ≤ 3 ngày làm việc, Trưởng phòng Tuyển dụng kiểm hằng tháng; (3) `Y3` An toàn — F1-score giảm ≤ 3 điểm phần trăm và `PSI < 0,20`, Trưởng khối Vận hành kiểm hằng tháng; (4) `Y4` Trách nhiệm — 100% quyết định từ chối có nhân viên tuyển dụng xác nhận cuối và 100% phiên bản có chữ ký phát hành, Trưởng phòng Tuyển dụng kiểm mỗi phiên bản (kèm `Y6` lọc 0 hồ sơ phản đối và sai lệch chấm mù ≤ 5%).

Đối chiếu với [sổ rủi ro](../../ngay-07/risk-register.csv), R06 (A12) đạt 25/25 điểm. CISO thu hồi tiện ích và rà soát bí mật đã gửi. R01 (A10) và R07 (A13) cùng đạt 20/25 điểm. Trưởng phòng Tuyển dụng kiểm Y1, Y5 trước phát hành, còn Trưởng phòng Marketing dừng gửi phản hồi có tên và số điện thoại đến ChatMau. Mọi dòng từ 15 điểm trở lên phải có kiểm soát trước khi chạy.

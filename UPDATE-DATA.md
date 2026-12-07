# Quy trình cập nhật dữ liệu hằng ngày (dành cho Claude chạy tự động)

Chạy mỗi sáng lúc 7:00 giờ Việt Nam. Chỉ sửa file `data/projects.js`, không sửa `index.html`.

## 1. Thu thập

Với từng dự án trong `projects`, tìm thông tin **mới trong 7 ngày gần nhất**:

| Tiêu chí | Tìm gì | Kênh ưu tiên |
|---|---|---|
| gia | Giá rao bán sơ cấp và thứ cấp theo loại sản phẩm (tr/m², tỷ/căn), chính sách chiết khấu, hỗ trợ lãi | batdongsan.com.vn, nhatot.com (Chợ Tốt Nhà), alonhadat.com.vn, homedy.com, bảng giá của đại lý lớn |
| khan | Số căn mở bán mới, quỹ hàng còn lại, dự án cạnh tranh mới ra hàng | Báo chí (CafeF, CafeLand, VnExpress, Dân trí), thông báo của Sở Xây dựng |
| tk | Số tin rao bán lại, giá thuê, tỷ lệ cư dân, tốc độ bán | batdongsan.com.vn (cho thuê), nhatot.com, báo chí |
| tang | Tiến độ hạ tầng (cầu, đường, metro) có mốc ngày cụ thể | Báo chí chính thống, cổng thông tin của tỉnh, thành phố |
| phap | Đủ điều kiện bán, giấy phép, điều chỉnh quy hoạch, tiến độ bàn giao | Sở Xây dựng, báo chí |
| dong | Lãi vay mua nhà thả nổi, lợi suất cho thuê | Báo cáo của CTCK (VNDirect, SSI), CafeF |

Cập nhật luôn mảng `MKT` (mặt bằng thị trường) khi CBRE, Savills hoặc Cushman & Wakefield ra báo cáo mới.

**Cách đọc giá rao:** lấy ít nhất 5 tin cùng loại sản phẩm, bỏ tin cao nhất và thấp nhất, ghi khoảng giá còn lại. Luôn ghi là "giá rao". Không dùng tin không có diện tích hoặc không có giá.

Nếu một trang chặn truy cập thì dùng kết quả tìm kiếm và báo chí, không cố vượt qua chặn.

## 2. Chấm lại điểm

- Chỉ đổi điểm khi có số liệu mới có nguồn. Không có gì mới thì giữ nguyên.
- Mỗi lần đổi một tiêu chí: sửa luôn câu lý do và các chỉ số `[tên, giá trị]` cho khớp, thêm link vào `src` nếu là nguồn mới.
- Giữ nguyên các nguyên tắc: không cam kết tăng giá hay lợi suất, không tạo khan hiếm giả, không đưa dữ liệu nội bộ (quỹ hàng HSG) vào.
- Sửa `updated` thành ngày hôm nay (định dạng `YYYY-MM-DD`).
- Nếu tổng điểm đổi ngưỡng kết luận (75 / 65 / 50), sửa luôn `big`, `text`, `fit` cho khớp.

Điểm tổng = Σ(điểm × trọng số)/100, trọng số: gia 20, khan 15, tk 20, tang 15, sp 5, phap 10, dong 15.

## 3. Đăng hay chờ duyệt

So với bản trước, tính điểm tổng mới của từng dự án:

- **Tự đăng** (commit thẳng vào nhánh `main`) khi mọi dự án đổi **không quá 5 điểm tổng** và **không đổi kết luận**.
- **Chờ anh Tâm duyệt** (mở Pull Request, không commit vào `main`) khi có dự án đổi trên 5 điểm, đổi kết luận, hoặc thêm hay bớt dự án. Tiêu đề PR: `Cần duyệt: <dự án> <điểm cũ> → <điểm mới>`. Nội dung PR liệt kê từng thay đổi kèm nguồn.

Nội dung commit hoặc PR luôn có bảng: dự án, điểm cũ, điểm mới, tiêu chí đổi, lý do, link nguồn.

## 4. Kiểm tra trước khi đăng

- File vẫn là JavaScript hợp lệ: `window.DXT_DATA = {...};`, không thiếu dấu phẩy, ngoặc.
- Mỗi dự án đủ 7 khóa trong `s`: gia, khan, tk, tang, sp, phap, dong.
- Điểm là số nguyên 0–100.

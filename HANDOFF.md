# Bàn giao: Công cụ chấm điểm dự án BĐS và thu lead

Cập nhật: 05/12/2026 · Người làm: Claude Code · Chủ dự án: Văn Tâm (Thành Phát)

## 0. Thay đổi phiên 2 (05/12/2026, máy mới)

- Tên trang: **Điểm Xuống Tiền – by Nguyễn Tâm Thành Phát**. Có thanh thương hiệu, khối cộng đồng Zalo, link website, Fanpage, Facebook cá nhân, TikTok. Có ảnh xem trước khi chia sẻ (`og.png`).
- Dữ liệu tách sang `data/projects.js` để cập nhật hằng ngày (quy trình trong `UPDATE-DATA.md`).
- Form thêm loại sản phẩm (cao tầng, thấp tầng), loại căn hộ (Studio đến Sky villa) và loại thấp tầng (liền kề, shophouse, song lập, đơn lập...). Kết quả tự lọc mục "nên mua" theo loại khách chọn.
- Ghi nhận mọi lượt tìm dự án, nguồn truy cập (`?src=`), link mở thẳng dự án (`?p=op2`).
- Apps Script mới: 4 tab Khách hàng (gộp theo SĐT), Tìm kiếm, Nhật ký, Thống kê. Khi khách bấm "Nhờ Nguyễn Tâm gọi lại", hệ thống gửi tin qua Zalo Bot (bot-api.zaloplatforms.com) và mở chat Zalo kèm nội dung đã soạn sẵn.
- Hosting đã chọn: GitHub (Private) + Netlify, link dự kiến https://diem-xuong-tien.netlify.app. Cách làm xem `HUONG-DAN.md`.
- Bản cũ trên claude.ai không dùng làm link cho khách nữa vì khách phải đăng nhập.

## 1. Mục tiêu

Một đường link cho khách hàng: nhập tên dự án → để lại họ tên + SĐT hoặc email → nhận bảng chấm điểm đầu tư (mỗi tiêu chí thang 100, kèm lý do và con số) → kết luận có nên mua → nút tư vấn 1:1 với Nguyễn Tâm. Mục tiêu cuối: gom khách vào phễu để bán hàng.

## 2. Các file trong gói

| File | Công dụng |
|---|---|
| `index.html` | Toàn bộ trang (HTML + CSS + JS + dữ liệu 6 dự án). Mở trực tiếp bằng trình duyệt là chạy. |
| `apps-script.gs` | Google Apps Script nhận lead, ghi vào Google Sheet (tab `Leads`). |
| `HANDOFF.md` | Tài liệu này. |
| `claude-config/CLAUDE.md` | Bản sao hướng dẫn chung của Claude (quy tắc đọc và lưu Notion). Chép vào `C:\Users\<tên>\.claude\CLAUDE.md` trên máy mới nếu muốn Claude làm việc giống máy cũ. |
| `transcript/session-export.zip` | Toàn bộ hội thoại gốc với Claude (xuất từ ứng dụng). |

## 3. Link và nơi lưu

- Trang online (riêng tư, tài khoản claude.ai của bạn): https://claude.ai/artifact/NSJkkhcwvVB9u7XovuyqzN
  - Slug để Claude cập nhật đè lên link cũ: `ad987297-d010-4e24-bef2-7e3e539d765f`
  - Trên máy mới, đăng nhập cùng tài khoản Claude rồi bảo Claude "cập nhật artifact Chấm điểm dự án BĐS" là giữ được link.
- Notion (Second Brain):
  - Mục Bất động sản → phần "Công cụ chấm điểm dự án BĐS (thang 100)" và "Bản 2: 7 tiêu chí"
  - Trang con code: https://app.notion.com/p/42dfd92e2f76819da0a1d14c1d55ded5
  - Mục Theo dõi thị trường → "Lãi vay mua nhà và nguồn cung nhà ở Hà Nội — cập nhật 2026-12-05"

## 4. Cách chấm điểm (đã chốt trong bản hiện tại)

| Tiêu chí | Trọng số |
|---|---|
| Giá so với khu vực (sơ cấp, thứ cấp, chuẩn bàn giao, thời gian nhận nhà) | 20% |
| Số lượng sản phẩm và độ khan hiếm | 15% |
| Thanh khoản (bán lại cho ai, ai thuê) | 20% |
| Tiềm năng tăng giá (nhu cầu mua lại, hạ tầng) | 15% |
| Dòng sản phẩm nên mua | 5% |
| Pháp lý, chủ đầu tư, tiến độ (bổ sung) | 10% |
| Dòng tiền và sức chịu lãi suất 12–14%/năm (bổ sung) | 15% |

Điểm tổng = trung bình có trọng số. Ngưỡng: ≥75 nên mua · 65–74 mua chọn lọc · 50–64 chờ, chỉ mua căn tốt · <50 chưa nên xuống tiền.

Muốn đổi trọng số: sửa mảng `CRIT` trong `index.html` (tổng `w` phải bằng 100).

## 5. Kết quả hiện tại (dữ liệu 05/12/2026, giá rao/dự kiến, cần xác minh)

| Dự án | Điểm | Kết luận |
|---|---|---|
| Vinhomes Ocean Park 1 | 70 | Mua chọn lọc: căn nhỏ cho thuê, vay ít |
| Lumière Hanoi Seasons Garden (Masterise Cao Xà Lá) | 67 | Mua chọn lọc: ở thực, giữ dài hạn |
| Vinhomes Ocean Park 2 | 55 | Chờ, chỉ liền kề trục chính giá tốt |
| Vinhomes Ocean Park 3 | 50 | Chờ, chỉ liền kề dưới 130 tr/m² |
| Vinhomes Hạ Long Xanh (Global Gate) | 47 | Chưa nên mua bằng vốn vay |
| Vinhomes Olympic (Global Sportia) | 40 | Chưa nên xuống tiền, chờ bảng giá |

Điểm từng tiêu chí, lý do, con số và link nguồn nằm trong mảng `P` của `index.html`.

## 6. Quyết định và nguyên tắc đã thống nhất

- Trang công khai chỉ dùng dữ liệu công khai; **không** đưa file quỹ hàng nội bộ HSG (Cao Xà Lá) vào trang.
- Không tạo khan hiếm giả, không cam kết tăng giá hay lợi suất; ghi rõ giá rao/giá dự kiến và độ tin cậy dữ liệu.
- Kết quả bị làm mờ cho đến khi khách để lại thông tin. Bắt buộc có ô đồng ý theo Nghị định 13/2023/NĐ-CP.
- Dự án chưa có trong dữ liệu: vẫn thu lead và hẹn gửi bản đánh giá trong 24 giờ.

## 7. Hạn chế đã biết

- **Lưu lead trên claude.ai:** chỉ lưu được khách **đã đăng nhập Claude** (khách thường không đăng nhập). Trang claude.ai cũng chặn gửi dữ liệu ra Google Sheet. → Phải đưa lên hosting riêng để thu lead thật.
- Nút Zalo đang ẩn vì chưa có số.
- Giá phần lớn là giá rao hoặc giá dự kiến của môi giới; Olympic chưa có bảng giá chính thức.

## 8. Việc cần làm tiếp

1. Điền `CONFIG` ở đầu script trong `index.html`: `ZALO`, `HOTLINE` (số của Nguyễn Tâm).
2. Tạo Google Sheet → Tiện ích mở rộng → Apps Script → dán `apps-script.gs` → Triển khai ứng dụng web (Thực thi: Tôi; Truy cập: Bất kỳ ai) → copy URL vào `CONFIG.LEAD_ENDPOINT`.
3. Đưa `index.html` lên hosting miễn phí (Netlify Drop: kéo thả thư mục; hoặc GitHub Pages), gắn tên miền nếu có.
4. Gửi thử 1 lead, kiểm tra dòng mới trong Google Sheet.
5. Định kỳ (gợi ý mỗi tháng) cập nhật giá, chính sách, tiến độ trong mảng `P` và `MKT`, đổi ngày "Cập nhật 05/12/2026" trong code.
6. Ý tưởng mở rộng: thêm câu hỏi form "thời gian nắm giữ", "đã sở hữu bao nhiêu BĐS"; thêm dự án mới vào mảng `P`.

## 9. Tiếp tục với Claude trên máy mới

1. Giải nén gói vào một thư mục, mở thư mục đó trong Claude Code.
2. (Tuỳ chọn) chép `claude-config/CLAUDE.md` vào thư mục `.claude` của người dùng, kết nối Notion và Claude Artifacts.
3. Nhắn Claude: *"Đọc HANDOFF.md và tiếp tục phát triển công cụ chấm điểm dự án BĐS."*

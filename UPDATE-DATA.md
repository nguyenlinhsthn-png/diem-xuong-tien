# Quy trình cập nhật dữ liệu hằng ngày (dành cho Claude chạy tự động)

Chạy mỗi sáng lúc 9:00 giờ Việt Nam. Chỉ sửa file `data/projects.js`, không sửa `index.html`.

## 0. Batdongsan.com.vn (đã chạy thử 08/12/2026 với Ocean Park 2)

Mở bằng trình duyệt (trang chặn máy chủ tự động bằng Cloudflare). Mỗi dự án đọc 2 trang, cách nhau ít nhất 10 giây:

- Bán: `https://batdongsan.com.vn/ban-nha-biet-thu-lien-ke-<ten-du-an>` hoặc `ban-can-ho-chung-cu-<ten-du-an>`
- Cho thuê: thay `ban-` bằng `cho-thue-`
- Không biết slug: vào `/du-an-bat-dong-san`, gõ tên dự án vào ô "Tìm kiếm dự án".

Lấy ở cuối trang: khoảng giá tr/m², số tin, giá theo 2PN/3PN, "% giá bán đã giảm/tăng trong 1 năm". Lấy ở danh sách: đơn giá từng tin (tr/m²), chia theo loại căn, bỏ tin cao nhất, thấp nhất và tin của dự án khác.

Theo điều khoản của batdongsan (mục 2), không chép nội dung tin, ảnh, số điện thoại. Chỉ ghi con số tổng hợp, ghi "giá rao" và dẫn link trang. Gặp CAPTCHA hoặc trang chặn thì dừng, không vượt.

## 1. Thu thập

Với từng dự án trong `projects`, tìm thông tin **mới trong 7 ngày gần nhất**:

| Tiêu chí | Tìm gì | Kênh ưu tiên |
|---|---|---|
| gia | Giá rao bán sơ cấp và thứ cấp theo loại sản phẩm (tr/m², tỷ/căn), % thay đổi 12 tháng, chính sách chiết khấu, hỗ trợ lãi | batdongsan.com.vn (giá rao, lịch sử giá), nhatot.com (Chợ Tốt Nhà), bảng giá chủ đầu tư do đội sale nhập từ SalePro |
| khan | Số căn mở bán mới, quỹ hàng còn lại, số tin rao bán lại, dự án cạnh tranh mới ra hàng | Báo cáo quý CBRE, Savills, Cushman & Wakefield, DKRA, JLL; batdongsan (số tin bán); báo chí (CafeF, VnExpress) |
| tk | Giá thuê, tỷ lệ tin cho thuê/tin bán, tin "cắt lỗ", tỷ lệ cư dân | batdongsan.com.vn và nhatot.com (cho thuê), báo chí |
| tang | Tiến độ hạ tầng (cầu, đường, metro) có mốc ngày cụ thể | Cổng thông tin UBND tỉnh/TP, Sở Xây dựng, báo chí chính thống (VnExpress, Tiền Phong, Báo Chính phủ) |
| phap | Đủ điều kiện bán nhà hình thành trong tương lai, quy hoạch, tiến độ bàn giao | Thông báo của Sở Xây dựng, cổng quy hoạch của tỉnh/TP, báo chí |
| dong | Lãi vay mua nhà thả nổi, lợi suất cho thuê | Biểu lãi suất trên website ngân hàng (Vietcombank, BIDV, Techcombank, VPBank), báo cáo CTCK (VNDirect, SSI), CafeF |

Cập nhật luôn mảng `MKT` (mặt bằng thị trường) khi CBRE, Savills hoặc Cushman & Wakefield ra báo cáo mới.

**Cách đọc giá rao:** lấy ít nhất 5 tin cùng loại sản phẩm, bỏ tin cao nhất và thấp nhất, ghi khoảng giá còn lại. Luôn ghi là "giá rao". Không dùng tin không có diện tích hoặc không có giá.

Nếu một trang chặn truy cập thì dùng kết quả tìm kiếm và báo chí, không cố vượt qua chặn.

## 2. Chấm lại điểm

- Chỉ đổi điểm khi có số liệu mới có nguồn. Không có gì mới thì giữ nguyên.
- Mỗi lần đổi một tiêu chí: sửa luôn câu lý do và các chỉ số `[tên, giá trị]` cho khớp, thêm link vào `src` nếu là nguồn mới.
- Giữ nguyên các nguyên tắc: không cam kết tăng giá hay lợi suất, không tạo khan hiếm giả, không đưa dữ liệu nội bộ (quỹ hàng HSG) vào.
- Sửa `updated` thành ngày hôm nay (định dạng `YYYY-MM-DD`).
- Nếu tổng điểm đổi ngưỡng kết luận (75 / 65 / 50), sửa luôn `big`, `text`, `fit` cho khớp.

Điểm tổng (từ 08/12/2026, "cách 2") = trung bình cộng các tiêu chí đã có điểm trong phiếu 15 tiêu chí theo mục đích khách chọn (chưa chọn thì phiếu Đầu tư), trọng số bằng nhau. Tiêu chí chưa có căn cứ bỏ ra khỏi phép chia, không chấm 0. Kiểm tra nhanh trong console: `scoresOf(p)`.

## 3. Đăng hay chờ duyệt

So với bản trước, tính điểm tổng mới của từng dự án:

- **Tự đăng** (commit thẳng vào nhánh `main`) khi mọi dự án đổi **không quá 5 điểm tổng** và **không đổi kết luận**.
- **Chờ anh Tâm duyệt** (mở Pull Request, không commit vào `main`) khi có dự án đổi trên 5 điểm, đổi kết luận, hoặc thêm hay bớt dự án. Tiêu đề PR: `Cần duyệt: <dự án> <điểm cũ> → <điểm mới>`. Nội dung PR liệt kê từng thay đổi kèm nguồn.

Nội dung commit hoặc PR luôn có bảng: dự án, điểm cũ, điểm mới, tiêu chí đổi, lý do, link nguồn.

## Phiếu 15 tiêu chí (bộ tiêu chí Nguyễn Tâm)

Trang tự hiện phiếu 15 tiêu chí theo mục đích (Ở / Đầu tư / Tích lũy) và loại hình (cao tầng / thấp tầng). 7 tiêu chí lấy điểm từ `s` (pháp lý, giá vốn, thanh khoản, tăng giá, khan hiếm dự án, dòng căn, dòng tiền). `khancan` và `vtcan` tính ngay trên trang (xem `KHAN`, `VT_DIR`, `VT_FLOOR`, `VT_LOT` trong `index.html`); `chuky` để trống cho tới khi anh Tâm chốt cách chấm. Các tiêu chí còn lại lấy từ `data/projects-q15.js`. Khi có số liệu thật (khảo sát, hồ sơ), thêm vào dự án khóa `q15`, ví dụ `q15:{vitri:[78,"Lý do + nguồn"], cd:[70,"..."]}`. Khóa hợp lệ xem `QC` trong `index.html`. Không tự chấm khi chưa có căn cứ; không chấm 0 thay cho thiếu dữ liệu.

### Thang tự chấm tiêu chí bổ sung (file `data/projects-q15.js`)

- `vitri`: đo bằng Google Maps (ô tô) tới trung tâm (Hồ Gươm, chợ Bến Thành, trung tâm tỉnh). Điểm = trung bình thang quãng đường (≤5 km 90, ≤10 80, ≤15 70, ≤20 60, ≤30 50, xa hơn 35) và thang thời gian (≤15 phút 90, ≤25 80, ≤35 70, ≤45 60, ≤60 50, ≤90 40, lâu hơn 30). Ga metro đang chạy sát dự án +5; dự án trên đảo −10.
- `cdt`: Vinhomes 85, Masterise 85.
- `chuky` = trung bình 2 phần. (A) Giá rao 12 tháng của dự án; nếu không có thì lấy thị trường (căn hộ thứ cấp Hà Nội −8%, TP.HCM đi ngang, CBRE Q3/2026): giảm ≥30% 55 (giảm quá sâu, chưa rõ đáy), giảm 10–30% 75, giảm 3–10% 65, ±3% 55, tăng 3–10% 50, tăng ≥10% 40. (B) Chính sách bán / sức ép bán: sơ cấp chiết khấu ≥7% hoặc lãi 0% 75, chính sách chung Vinhomes 70; thứ cấp ≥500 tin rao 70, 60–499 tin 60, dưới 60 tin 50. Chưa mở bán thì để trống. Không mặc định giá giảm là đáy.
- `vtcan` (trên trang): trung bình các mục khách chọn: hướng, tầng (thấp tầng: vị trí lô), view (mặt nước 90, công viên 85, thành phố 80, đường lớn 60, nội khu kín 55, gần trạm điện/rác/công trường 40).
- **Chấm theo dòng căn** (file `data/projects-units.js`, sinh bằng `tools/gen_units.py`): mỗi dự án có giá rao bán (tỷ/căn) hoặc đơn giá đất, giá thuê rao, đánh giá dòng (ok/warn/bad) theo từng dòng: Studio, 1PN, 2PN, 3PN, Liền kề, Shophouse, Song lập, Tứ lập, Đơn lập. Các tiêu chí đổi theo dòng khách chọn:
  - `cong`: dòng nên mua 80, cân nhắc 55, không ưu tiên 35.
  - `tk`: điểm thanh khoản dự án cộng/trừ theo tổng tiền (cao tầng ≤3 tỷ +5, ≤5 +3, ≤8 0, ≤12 −5, cao hơn −10; thấp tầng ≤10 tỷ +5, ≤20 0, ≤40 −8, cao hơn −15), dòng không ưu tiên −5.
  - `thue`: lợi suất ròng từ giá thuê / giá bán của đúng dòng (cùng thang như trên).
  - `von`: tiền lãi theo mức vay khách khai (13%/năm, thử 16%), so với tiền thuê; vượt ngân sách −10.
  - Thấp tầng chỉ có đơn giá đất thì ước tổng giá theo diện tích phổ biến (liền kề 80 m², shophouse 90, tứ lập 130, song lập 170, đơn lập 300), ghi "khoảng".
  - Dòng chưa có số liệu thì ghi rõ và chấm chung cả dự án, không lấy số dự án khác.
- Số liệu chưa xác thực 100% thì viết "khoảng" (trang tự đổi ký hiệu "~" thành "khoảng").
- `cpsh` (cao tầng, phí quản lý chưa VAT/m²): ≤10.000 đ 85, ≤15.000 75, ≤20.000 65, cao hơn 55; thấp tầng 70. Phí chưa có nguồn thì ghi "ước tính".
- `qh`: chấm riêng dựa trên cùng căn cứ hạ tầng với `tang` (văn bản phê duyệt, vốn, mốc hoàn thành).
- `giugia`: suy từ các dự án trước của chủ đầu tư: căn hộ đô thị lớn 80 (khu mới chưa có dân 70); thấp tầng HN đã hình thành 80; thấp tầng ven đô mới 55; tỉnh 65; nghỉ dưỡng, xa trung tâm 45.
- `lapnay` (số năm từ lần bàn giao đầu): ≥8 85, ≥5 80, ≥3 70, ≥1 55, dưới 1 năm 40; người mua chủ yếu đầu tư −15. Chưa bàn giao thì để trống.
- `cd`: ≥5 năm 80, ≥3 70, ≥1 60, dưới 1 năm 50; chủ yếu đầu tư −10. Chưa bàn giao thì để trống.
- `xd`: Masterise 85, Vinhomes 75; dự án ≥10 năm −5; chưa bàn giao 80 / 70.
- `kd` (thấp tầng đầu tư): đã đông dân 75, 3–4 năm 65, mới hoặc chủ yếu đầu tư 45.
- Sinh lại file: script `tools/gen_q15.py` (chạy: `python tools/gen_q15.py data/projects-q15.js`) (bảng số liệu từng dự án nằm đầu script); sửa tay trực tiếp file JS cũng được.
- `ngoai`: khu đã hình thành 85, ven trung tâm có dân 75, khu mới 55, xa trung tâm 45.
- `noi`: đại đô thị đang vận hành 85, dự án vừa 75, vận hành một phần 70. Chưa vận hành thì để trống.
- `laptl`: bàn giao nhiều năm 85; đang bàn giao 50–75 tùy mức đông dân; chưa hình thành 35–45.
- `thue`: lợi suất ròng = gộp × 0,825 − 0,3% (thuế 10%, trống 1 tháng, phí sửa chữa). ≥4% 85, ≥3% 70, ≥2,5% 60, ≥2% 50, ≥1,5% 40, ≥1% 30, thấp hơn 20. Không có giá thuê thì để trống.
- `rr`: mặc định 65 (60 nếu đang xây); trừ khi báo chí nêu ngập, môi trường, tranh chấp. Không trừ lặp tiến độ hay giá (đã tính ở pháp lý, giá vốn).

## Định dạng cần giữ

- Ghi rõ loại sản phẩm (Studio, 1PN, 2PN, 3PN, liền kề, shophouse, song lập, đơn lập...) trong tên chỉ số, `buy`, `risk`. Trang dựa vào các từ này để chỉ hiện phần đúng loại khách chọn.
- `comp` (dự án xung quanh): `[tên, loại hình, mức giá, vị trí so với dự án đang xem, vì sao, khu vực]`. Vị trí là `"cao"` (đắt hơn), `"ngang"`, `"thap"` (rẻ hơn) hoặc `"tk"` (chỉ tham khảo, khác đơn vị giá). Mỗi dự án nên có ít nhất 1 dự án đắt hơn, 1 ngang giá, 1 rẻ hơn, cùng loại hình, cùng khu vực. Câu "vì sao" viết cho người không làm BĐS cũng hiểu.
- `big` viết theo hướng hành động: nói rõ nên mua căn nào, trong điều kiện nào. Không đổi điểm để kết luận đẹp hơn.

## 4. Kiểm tra trước khi đăng

- File vẫn là JavaScript hợp lệ: `window.DXT_DATA = {...};`, không thiếu dấu phẩy, ngoặc.
- Mỗi dự án đủ 7 khóa trong `s`: gia, khan, tk, tang, sp, phap, dong.
- Điểm là số nguyên 0–100.

## Cập nhật 09/12/2026: chủ đầu tư, hạ tầng, giá theo dòng, view

Dữ liệu ở `data/projects-deep.js`. Sửa trong `tools/gen_deep.py` rồi chạy: `python tools/gen_deep.py data/projects-deep.js`.

- **Uy tín chủ đầu tư (cdt)**: chấm theo 5 nhóm, tổng 100 điểm: tài chính 25, lịch sử bàn giao 25, cấp sổ hồng 15, tranh chấp và khiếu nại 15, minh bạch và tầm nhìn 20.
  - Mỗi chủ đầu tư có hồ sơ: vị thế, thành tựu, tiến độ các dự án trước, sổ hồng, điểm cần lưu ý, tầm nhìn.
  - Từng dự án được cộng hoặc trừ riêng trong `ADJ`, ví dụ dự án chưa bàn giao, bị phản biện môi trường, cấp sổ chậm.
- **Tiềm năng tăng giá (tang)**: trung bình của điểm thị trường cũ và điểm hạ tầng. Cách tính điểm hạ tầng:
  - Nền 45 điểm.
  - Công trình đang xây, mốc xong đến 2027: +10 nếu cách dưới 5 km, +6 nếu cách dưới 15 km, +3 nếu xa hơn.
  - Công trình đang xây, mốc xong sau 2027: +6, +4, +2 theo cùng các mức khoảng cách.
  - Công trình quy hoạch hoặc đề xuất: +2 nếu gần, +1 nếu xa.
  - Công trình đã đưa vào dùng: +1 nếu cách dưới 5 km (coi như đã vào giá).
  - Khu công nghiệp, khu công nghệ cao, đại học, sân bay, cảng, trung tâm triển lãm đang hoạt động trong 15 km: +3 mỗi nơi, tối đa +6.
  - Trần 92 điểm.
  - Danh sách hạ tầng nằm trong `INFRA`, cũng hiện ở mục "Quy hoạch và hạ tầng tương lai".
- **Giá vốn (gia) theo dòng khách chọn**:
  - So với cùng dòng ở các dự án cùng cụm (`CL`). Cụm có dưới 2 dự án để so thì mở rộng ra cùng thành phố.
  - Căn hộ so theo tổng tiền; thấp tầng có đơn giá đất thì so theo triệu/m² đất.
  - Thang điểm theo tỷ lệ giá dự án / giá giữa của nhóm so sánh: ≤0,75 được 85; ≤0,9 được 75; ≤1 được 68; ≤1,1 được 60; ≤1,25 được 50; ≤1,5 được 42; cao hơn được 35.
  - Điểm cuối = trung bình với điểm mặt bằng giá chung của dự án.
- **Dự án không có số liệu dòng khách chọn**:
  - Nếu dự án có phân khu chứa dòng đó (`mix`) thì lấy số liệu phân khu, ví dụ Ocean Park 2 lấy Masteri Grand Coast, Lumière SpringBay.
  - Nếu không, ước theo giá giữa cùng dòng ở các dự án cùng cụm, ghi "khoảng".
  - Nhận định chung của dự án tự bỏ các câu nói về loại căn khác.
- **Cho thuê ròng khi thiếu giá thuê**: thử lần lượt các cách sau, ghi rõ nguồn và độ tin cậy.
  1. Ước theo lợi suất cùng dòng ở dự án cùng cụm, rồi cùng thành phố, rồi vùng khác.
  2. Thấp tầng không có số liệu cùng dòng: dùng lợi suất thấp tầng có giá thuê, giảm 20%.
  3. Không có giá dòng này: dùng lợi suất các dòng khác của chính dự án.
- **Vị trí căn (vtcan)**:
  - Mỗi dự án có danh sách view riêng (`VIEWS`), lấy theo mặt bằng và ảnh chủ đầu tư công bố. Căn cụ thể vẫn phải xem tại chỗ.
  - Khách chưa chọn căn thì chấm tạm theo căn trung bình: hướng trung bình, tầng 6–25 hoặc lô nội khu thường, view trung vị của dự án.
- **Dự án chưa bàn giao**: chấm theo kịch bản thay vì để trống.
  - Lấp đầy hiện tại: 30.
  - Cộng đồng: 50, hoặc 60 nếu nằm trong đại đô thị đã có cư dân.
  - Tiện ích nội khu: 55 (mới có trên thiết kế).
  - Khai thác shophouse: 35.
- **Khách chọn loại căn dự án không bán**: các mục theo dòng hiện "Không có dòng này" thay vì "Chưa chấm".
- **Lựa chọn thay thế**:
  - Mốc tiền lấy theo thứ tự: giá dòng ở dự án, rồi giá giữa của dòng ở cùng cụm, rồi ngân sách khách chọn.
  - Ưu tiên dự án cùng cụm, sau đó tới dự án cùng thành phố gần tầm tiền nhất.

# Sinh data/projects-deep.js: hồ sơ chủ đầu tư, hạ tầng quanh dự án, view theo mặt bằng từng dự án, cụm khu vực so giá.
# Chạy: python tools/gen_deep.py data/projects-deep.js
# Số chưa xác thực 100% ghi "khoảng". Khoảng cách là đường chim bay ước theo bản đồ, ghi "khoảng".
import json, sys
out = sys.argv[1]

# ===== 1. HỒ SƠ CHỦ ĐẦU TƯ =====
# Thang 100 = tài chính 25 + lịch sử bàn giao 25 + sổ hồng 15 + tranh chấp/khiếu nại 15 + minh bạch, tầm nhìn 20
DEV = {
 "vh": {
  "name": "Vinhomes (VHM, Tập đoàn Vingroup)",
  "parts": [["Năng lực tài chính", 24, 25], ["Lịch sử bàn giao", 22, 25], ["Cấp sổ hồng", 10, 15], ["Tranh chấp, khiếu nại", 10, 15], ["Minh bạch, tầm nhìn", 16, 20]],
  "sum": "Chủ đầu tư niêm yết lớn nhất Việt Nam, tài chính mạnh, xây nhanh. Điểm trừ: cấp sổ chậm ở vài tòa, tin rà soát tiến độ phần chưa bán (12/2026), một số dự án mới bị phản biện môi trường.",
  "info": [
   ["Vị thế", "Quỹ đất ở khoảng 368,8 triệu m², khoảng 83% chưa phát triển. Từ 6/2026 dừng gom thêm quỹ đất, tập trung khai thác dự án đang có."],
   ["Thành tựu", "Năm 2025: doanh thu thuần hợp nhất khoảng 183.900 tỷ (+30%), lợi nhuận sau thuế khoảng 42.100 tỷ, cao nhất từ trước tới nay; doanh số đã bán chưa ghi nhận khoảng 186.400 tỷ cuối 2025. Tổng tài sản khoảng 786.400 tỷ, vốn chủ khoảng 247.900 tỷ."],
   ["Tiến độ dự án trước", "Ocean Park 1 khởi công 10/2018, tới 7/2020 đã bàn giao gần 9.000 căn hộ và khoảng 1.300 căn thấp tầng (nhanh). Ocean Park 2: shophouse đầu tiên bàn giao hơn 4 tháng sau mở bán. Smart City khởi công 2018, bàn giao 2020."],
   ["Sổ hồng", "Grand Park: chủ đầu tư nêu mục tiêu khoảng 20.000 sổ tới 31/12/2025; riêng 1.084 căn hộ và 30 shop block C, D vướng pháp lý, tới 15/5/2026 tổ công tác TP.HCM mới thống nhất cấp sổ. Nên hỏi rõ mốc nhận sổ của đúng tòa."],
   ["Điểm cần lưu ý", "3/12/2026 báo chí đưa tin giãn tiến độ nhiều dự án; Vinhomes nói chỉ rà soát phần chưa bán, phần đã bán giữ cam kết (lời chủ đầu tư, chưa có số liệu độc lập). Cần Giờ, Làng Vân bị chuyên gia phản biện tác động môi trường (RFA 11/2026). Từng tranh chấp với cư dân Central Park về quản lý, phí (RFA 2022). Gói lãi 0% thường được cộng vào giá."],
   ["Tầm nhìn", "Mục tiêu 2026 khoảng 285.000 tỷ doanh thu, 60.000 tỷ lợi nhuận sau thuế; mở các đại đô thị ở tỉnh (Hải Vân Bay, Quang Hanh, Cam Ranh), làm nhà ở xã hội (Happy Home Tràng Cát, Hải Phòng)."]
  ],
  "src": [
   ["VnExpress (12/2026): Vinhomes không chậm tiến độ dự án đã bán", "https://vnexpress.net/vinhomes-khong-cham-tien-do-tai-cac-du-an-da-ban-5151983.html"],
   ["Thời báo Tài chính: Vinhomes lãi 42,1 nghìn tỷ năm 2025", "https://thoibaotaichinhvietnam.vn/vinhomes-ghi-nhan-421-nghin-ty-dong-loi-nhuan-sau-thue-vuot-ke-hoach-nam-2025-191676.html"],
   ["Người Đô Thị: kết quả kinh doanh 2025", "https://nguoidothi.net.vn/vinhomes-khep-lai-nam-2025-voi-doanh-thu-loi-nhuan-cao-ky-luc-51563.html"],
   ["Người Quan Sát: dừng gom quỹ đất", "https://nguoiquansat.vn/ty-phu-pham-nhat-vuong-chi-dao-vinhomes-dung-gom-them-quy-dat-cua-de-danh-van-du-dung-trong-20-nam-298617.html"],
   ["VietNamNet: Ocean Park bàn giao gần 9.000 căn", "https://vietnamnet.vn/vinhomes-ocean-park-ban-giao-gan-9000-can-ho-665484.html"],
   ["Người Quan Sát: gỡ vướng sổ hồng Grand Park", "https://nguoiquansat.vn/tp-hcm-go-vuong-so-hong-tai-du-an-ty-usd-cua-vinhomes-hon-1-000-can-ho-sap-duoc-cap-292117.html"],
   ["RFA (2022): cư dân Central Park và chủ đầu tư", "https://www.rfa.org/vietnamese/news/comment/blog/fight-between-vinhomes-and-residents-02172022075016.html"]
  ]
 },
 "mh": {
  "name": "Masterise Homes (Masterise Group)",
  "parts": [["Năng lực tài chính", 18, 25], ["Lịch sử bàn giao", 22, 25], ["Cấp sổ hồng", 13, 15], ["Tranh chấp, khiếu nại", 13, 15], ["Minh bạch, tầm nhìn", 14, 20]],
  "sum": "Bàn giao đúng hẹn, chuẩn hoàn thiện cao, sổ hồng ra khá nhanh. Điểm trừ: không niêm yết nên ít công bố tài chính; nhóm công ty liên quan huy động trái phiếu rất lớn năm 2026.",
  "info": [
   ["Vị thế", "Thương hiệu căn hộ cao cấp Masteri, Lumière, hàng hiệu Marriott (Grand Marina Saigon); phát triển phân khu cao tầng trong các đại đô thị Vinhomes và The Global City."],
   ["Thành tựu", "Năm 2023 bàn giao 7 dự án ở Hà Nội và TP.HCM. Grand Marina Saigon là dự án căn hộ hàng hiệu Marriott lớn nhất thế giới theo công bố; giải Asia Architecture Design Awards 2023, 2025."],
   ["Tiến độ dự án trước", "Lumière Riverside bàn giao 9/12/2023; Lumière Boulevard, Masteri Centre Point bàn giao đầu 2024; Lumière Evergreen bàn giao từ 5/2026. Chưa thấy báo chí nêu dự án nào chậm bàn giao."],
   ["Sổ hồng", "Lumière Riverside: sổ đợt đầu 24/8/2024, khoảng 8 tháng sau bàn giao. Masteri Centre Point: trao sổ 16/5/2025, dự án thứ 6 của Masterise có sổ. Soho The Global City đã có sổ."],
   ["Điểm cần lưu ý", "Công ty không niêm yết, không công bố báo cáo tài chính hợp nhất như Vinhomes. Năm 2026 nhóm pháp nhân liên quan huy động khoảng 23.000–30.000 tỷ trái phiếu (lãi khoảng 10,6%/năm) để mua một phần Hạ Long Xanh: báo chí đặt câu hỏi về đòn bẩy. Phần lớn tin tích cực về Masterise là bài truyền thông của doanh nghiệp."],
   ["Tầm nhìn", "Tập trung căn hộ cao cấp, hàng hiệu và hợp tác với Vinhomes ở các đại đô thị (Ocean Park, Smart City, Global Gate, Grand Park, Hạ Long Xanh)."]
  ],
  "src": [
   ["Thời báo Tài chính: sổ hồng Lumière Riverside đúng cam kết", "https://thoibaotaichinhvietnam.vn/masterise-homes-ban-giao-so-hong-cho-cu-dan-lumiere-riverside-theo-dung-cam-ket-158236.html"],
   ["VietNamNet: sổ hồng Masteri Centre Point, Soho The Global City", "https://vietnamnet.vn/loat-du-an-khu-dong-tp-hcm-ban-giao-so-hong-2403024.html"],
   ["Nhà Đầu Tư: Masterise bàn giao 7 dự án năm 2023", "https://nhadautu.vn/masterise-homes-ban-giao-7-du-an-tai-ha-noi-va-tphcm-nam-2023-d88157.html"],
   ["VietTimes: 23.000 tỷ trái phiếu nhóm liên quan Masterise", "https://viettimes.vn/23000-ty-dong-trai-phieu-cua-nhom-lien-quan-masterise-be-phong-von-hay-ap-luc-don-bay-post206098.html"],
   ["Báo Đầu Tư: Masterise dẫn đầu phát hành trái phiếu 9/2026", "https://baodautu.vn/trai-phieu-bat-dong-san-bat-ngo-soi-dong-tro-lai-masterise-dan-dau-ve-luong-phat-hanh-d703812.html"],
   ["VnExpress: bàn giao Lumière Evergreen", "https://vnexpress.net/masterise-homes-ban-giao-can-ho-lumiere-evergreen-5077979.html"]
  ]
 }
}
# Điều chỉnh theo từng dự án: (điểm cộng/trừ, ghi chú)
ADJ = {
 "oly": (-6, "Dự án chưa mở bán lẻ, tiến độ toàn khu kéo tới khoảng 2036: rủi ro tiến độ cao hơn dự án đã bàn giao."),
 "vgpd": (-6, "Dự án lấn biển, báo cáo môi trường bị chuyên gia phản biện; tiến độ phụ thuộc cầu Cần Giờ, đường Rừng Sác."),
 "vhvb": (-5, "Báo cáo môi trường dự án Làng Vân bị phản biện; dự án mới, chưa bàn giao."),
 "hlx": (-3, "Mới bắt đầu bàn giao từng phân khu; chủ đầu tư chuyển nhượng một phần cho nhóm liên quan Masterise."),
 "cxl": (-3, "Chưa bàn giao (dự kiến khoảng 2029–2030), chưa kiểm chứng được tiến độ thực tế."),
 "mga": (-2, "Đang xây, chưa bàn giao."), "mpp": (-2, "Đang xây, dự kiến bàn giao khoảng 2028."),
 "vgp": (-3, "Một số tòa cấp sổ chậm, mới gỡ vướng 5/2026."),
 "vtl": (-3, "Khu Nam An Khánh ngập sâu nhiều lần do thoát nước chưa hoàn chỉnh."),
 "vcp": (-2, "Từng tranh chấp với cư dân về quản lý, phí (2022)."),
 "ggcl": (-2, "Đang bàn giao theo phân khu, nhiều hạng mục chưa xong."), "vwc": (-2, "Mới bàn giao từ 2026, nhiều hạng mục chưa xong."),
 "op3": (-2, "Đang bàn giao theo phân khu."), "vgc": (-3, "Dự án mới, xa trung tâm, chưa bàn giao."),
}

# ===== 2. HẠ TẦNG VÀ TIỆN ÍCH LỚN QUANH DỰ ÁN =====
# [loại, tên, khoảng cách km (None = trong dự án/sát), trạng thái "run" | "build:YYYY" | "plan", ghi chú]
NGOCHOI = ["Cầu", "Cầu Ngọc Hồi (Vành đai 3,5) nối Thanh Trì – Gia Lâm", None, "build:2027", "khoảng 25,5% (10/2026), mục tiêu 7/2027"]
MESO = ["Vành đai", "Vành đai 4, cầu Mễ Sở qua sông Hồng", 8, "build:2027", "khoảng 50% (10/2026), dự kiến thông xe kỹ thuật 7–10/2027"]
HONGHA = ["Vành đai", "Vành đai 4, cầu Hồng Hà qua sông Hồng", None, "build:2027", "vượt kế hoạch điều chỉnh (11/2026), mục tiêu trước APEC 2027"]
SONGHANH = ["Vành đai", "Đường song hành Vành đai 4", None, "run", "thông xe kỹ thuật 6/2026"]
THD = ["Cầu", "Cầu Trần Hưng Đạo (Hoàn Kiếm – Long Biên)", None, "build:2027", "đang thi công, giải phóng mặt bằng xong khoảng 11/2026"]
TULIEN = ["Cầu", "Cầu Tứ Liên (Tây Hồ – Đông Anh)", None, "build:2027", "khoảng 27% giá trị hợp đồng (12/2026), dự kiến thông xe quý II–IV/2027"]
HNHP = ["Cao tốc", "Cao tốc Hà Nội – Hải Phòng", None, "run", "đang khai thác"]
VT2 = ["Cầu", "Cầu Vĩnh Tuy 2", 6, "run", "thông xe 2023"]
METRO5 = ["Metro", "Metro số 5 Văn Cao – Hòa Lạc (dọc Đại lộ Thăng Long)", None, "build:2030", "khởi công 12/2025, chưa có mốc chạy tàu chính thức"]
DLTL = ["Đường lớn", "Đại lộ Thăng Long, Vành đai 3 trên cao", None, "run", "đang khai thác"]
MYDINH = ["Thể thao", "Sân vận động Quốc gia Mỹ Đình, Trung tâm Hội nghị Quốc gia", None, "run", "đang hoạt động"]
TRONGDONG = ["Thể thao", "Sân vận động VinFast – Trống Đồng 135.000 chỗ", None, "build:2027", "khởi công 12/2025, dự kiến xong khoảng 7/2027"]
METRO1 = ["Metro", "Metro số 1 Bến Thành – Suối Tiên", None, "run", "chạy từ 12/2024"]
VD3 = ["Vành đai", "Vành đai 3 TP.HCM", None, "build:2026", "mục tiêu hoàn thành 12/2026; nút giao cao tốc Bến Lức – Long Thành quý I/2027"]
LT = ["Sân bay", "Sân bay quốc tế Long Thành", None, "build:2026", "dự kiến khai thác thương mại 24/12/2026, giai đoạn đầu 20–30 chuyến/ngày"]
HCMLT = ["Cao tốc", "Cao tốc TP.HCM – Long Thành – Dầu Giây", None, "run", "đang khai thác"]
TT4 = ["Cầu", "Cầu Thủ Thiêm 4 (Thủ Thiêm – quận 7 cũ)", None, "plan", "thông qua chủ trương 2/2026, dự kiến khởi công cuối 2026, xong quý IV/2028"]
def L(*items): return [list(x) for x in items]
def near(item, km): x=list(item); x[2]=km; return x
INFRA = {
 "op1": L(near(NGOCHOI,6), near(THD,10), near(VT2,6), HNHP, ["Đại học","Đại học VinUni, Học viện Nông nghiệp Việt Nam",2,"run","đang hoạt động"], ["Thương mại","Vincom Mega Mall Ocean Park, trường Vinschool",None,"run","trong khu"], ["Khu công nghiệp","Các KCN Phố Nối, Như Quỳnh (Hưng Yên)",15,"run","nguồn người thuê là chuyên gia, công nhân kỹ thuật"]),
 "op2": L(near(NGOCHOI,8), MESO, HNHP, ["Thương mại","Công viên nước, Vincom trong khu Ocean Park 2",None,"run","một phần đang vận hành"], ["Đại học","Đại học VinUni (Ocean Park 1)",8,"run","đang hoạt động"], ["Khu công nghiệp","Các KCN Phố Nối, Như Quỳnh (Hưng Yên)",15,"run","đang hoạt động"]),
 "op3": L(near(NGOCHOI,10), near(MESO,8), HNHP, ["Đại học","Đại học VinUni (Ocean Park 1)",8,"run","đang hoạt động"], ["Khu công nghiệp","Các KCN Phố Nối, Như Quỳnh (Hưng Yên)",12,"run","đang hoạt động"]),
 "hlx": L(["Cao tốc","Cao tốc Hạ Long – Hải Phòng, Hà Nội – Hải Phòng",None,"run","đang khai thác"], ["Đường lớn","Cầu vượt QL18 và đại lộ 51 m vào dự án",None,"build:2027","cầu vượt đã thông xe kỹ thuật, đại lộ đang thi công"], ["Đường sắt","Đường sắt tốc độ cao Hà Nội – Quảng Ninh, ga Hạ Long Xanh",None,"plan","VinSpeed đăng ký đầu tư, chưa có mốc"], ["Sân bay","Sân bay quốc tế Vân Đồn",60,"run","đang khai thác"], ["Khu công nghiệp","Các KCN ở Quảng Yên (Sông Khoai, Bắc Tiền Phong)",10,"run","đang lấp đầy"]),
 "oly": L(TRONGDONG, near(NGOCHOI,3), ["Cao tốc","Cao tốc Pháp Vân – Cầu Giẽ, Vành đai 3",3,"run","đang khai thác"], near(MESO,10), ["Đường sắt","Đường sắt tốc độ cao Bắc – Nam, ga Ngọc Hồi",3,"plan","đã có chủ trương, chưa thi công đoạn này"]),
 "smc": L(near(METRO5,1), DLTL, SONGHANH, near(MYDINH,4), ["Thương mại","Vincom Mega Mall Smart City, Vinschool, trường quốc tế",None,"run","trong khu"]),
 "mwh": L(near(METRO5,1), DLTL, SONGHANH, near(MYDINH,4), ["Thương mại","Tiện ích đại đô thị Smart City",None,"run","dùng chung"]),
 "lev": L(near(METRO5,1), DLTL, SONGHANH, near(MYDINH,4), ["Thương mại","Tiện ích đại đô thị Smart City",None,"run","dùng chung"]),
 "wpt": L(near(MYDINH,1), near(METRO5,3), ["Metro","Metro số 3 Nhổn – Ga Hà Nội (đoạn trên cao)",3,"run","chạy từ 2024"], ["Thương mại","Keangnam, tòa văn phòng Phạm Hùng",1,"run","khu văn phòng lớn, nhiều người thuê"]),
 "gbay": L(near(METRO5,1), DLTL, near(MYDINH,2), ["Thương mại","Khu văn phòng Phạm Hùng, Keangnam",2,"run","nhiều người thuê là nhân viên văn phòng"]),
 "gard": L(["Metro","Metro số 3 Nhổn – Ga Hà Nội, ga Phú Diễn",2,"run","chạy từ 2024"], near(MYDINH,2), ["Đại học","Khu các trường đại học Cầu Giấy, Bắc Từ Liêm",3,"run","đang hoạt động"]),
 "skl": L(near(MYDINH,1), ["Công viên","Công viên Cầu Giấy",None,"run","sát dự án"], ["Metro","Metro số 3 Nhổn – Ga Hà Nội",3,"run","chạy từ 2024"], ["Thương mại","Khu văn phòng Phạm Hùng, Keangnam",1,"run","nhiều người thuê"]),
 "metro": L(["Thương mại","Lotte Center, khu ngoại giao đoàn Kim Mã – Liễu Giai",1,"run","nhiều người nước ngoài thuê"], ["Metro","Metro số 2 Nam Thăng Long – Trần Hưng Đạo",1,"plan","đang chuẩn bị, chưa có mốc chạy"], ["Công viên","Công viên Thủ Lệ, hồ Tây",None,"run","sát dự án"]),
 "cxl": L(["Metro","Metro 2A Cát Linh – Hà Đông, ga Thượng Đình",1,"run","chạy từ 2021"], ["Vành đai","Vành đai 2 trên cao (Trường Chinh – Ngã Tư Sở)",1,"run","thông xe 2024"], ["Đại học","Đại học Quốc gia Hà Nội cơ sở Nguyễn Trãi",1,"run","đang hoạt động"]),
 "tch": L(["Bệnh viện","Bệnh viện Vinmec Times City",None,"run","trong khu"], ["Đường lớn","Vành đai 2,5 và đường Minh Khai",None,"run","đã khai thác phần lớn"], ["Đại học","Khu Đại học Bách khoa, Kinh tế Quốc dân",3,"run","đang hoạt động"]),
 "symp": L(near(THD,4), near(TULIEN,7), near(VT2,6), ["Thương mại","Aeon Mall Long Biên, khu Vinhomes Riverside",3,"run","đang hoạt động"]),
 "rvs": L(near(THD,5), near(TULIEN,7), near(VT2,6), ["Thương mại","Aeon Mall Long Biên",3,"run","đang hoạt động"]),
 "ggcl": L(near(TULIEN,5), near(THD,10), ["Triển lãm","Trung tâm Hội chợ Triển lãm Quốc gia (VEC), Đông Anh",5,"run","khai trương 2025"], ["Vành đai","Vành đai 3, cầu Thăng Long",5,"run","đang khai thác"], ["Sân bay","Sân bay Nội Bài",15,"run","đang khai thác"]),
 "mga": L(near(TULIEN,5), ["Triển lãm","Trung tâm Hội chợ Triển lãm Quốc gia (VEC)",5,"run","khai trương 2025"], ["Sân bay","Sân bay Nội Bài",15,"run","đang khai thác"]),
 "vtl": L(near(METRO5,1), DLTL, SONGHANH),
 "vwc": L(near(HONGHA,3), SONGHANH, near(METRO5,6)),
 "mwf": L(near(NGOCHOI,6), near(THD,10), HNHP, ["Đại học","Đại học VinUni",1,"run","trong khu Ocean Park 1"], ["Thương mại","Vincom Mega Mall Ocean Park",None,"run","trong khu"]),
 "mls": L(near(NGOCHOI,6), near(THD,10), HNHP, ["Đại học","Đại học VinUni",1,"run","trong khu Ocean Park 1"]),
 "mpp": L(near(NGOCHOI,6), near(THD,10), HNHP, ["Đại học","Đại học VinUni",1,"run","trong khu Ocean Park 1"]),
 "lsb": L(near(NGOCHOI,8), MESO, HNHP, ["Khu công nghiệp","Các KCN Phố Nối, Như Quỳnh",15,"run","đang hoạt động"]),
 "mgc": L(near(NGOCHOI,8), MESO, HNHP, ["Khu công nghiệp","Các KCN Phố Nối, Như Quỳnh",15,"run","đang hoạt động"]),
 "imhp": L(["Cầu","Cầu Hoàng Văn Thụ sang Thủy Nguyên",1,"run","thông xe 2020"], ["Hành chính","Trung tâm hành chính mới Bắc sông Cấm",3,"build:2027","đang xây"], ["Thương mại","Vincom Imperia, trung tâm cũ Hải Phòng",None,"run","đang hoạt động"]),
 "vri": L(["Cầu","Cầu Vũ Yên 1 sang Thủy Nguyên",None,"run","đang khai thác"], ["Cầu","Cầu Nguyễn Trãi nối đảo Vũ Yên",None,"build:2026","mục tiêu 2026 (một nguồn, chưa đối chiếu)"], ["Hành chính","Trung tâm hành chính mới Bắc sông Cấm",5,"build:2027","đang xây"], ["Khu công nghiệp","KCN VSIP Hải Phòng, Nam Đình Vũ",10,"run","đang hoạt động"]),
 "vmar": L(["Sân bay","Sân bay Cát Bi",5,"run","đang khai thác"], ["Thương mại","Aeon Mall Hải Phòng Lê Chân",2,"run","đang hoạt động"], ["Hành chính","Trung tâm hành chính mới Bắc sông Cấm",6,"build:2027","đang xây"]),
 "vsc": L(["Đường lớn","Đại lộ Lê Lợi, trung tâm Thanh Hóa",None,"run","đang khai thác"], ["Cao tốc","Cao tốc Bắc – Nam qua Thanh Hóa",10,"run","đang khai thác"], ["Sân bay","Sân bay Thọ Xuân",45,"run","đang khai thác"], ["Vành đai","Vành đai 3 nhánh Đông",None,"plan","đang nghiên cứu"]),
 "vdb": L(["Cầu","Cầu Bãi Cháy, trung tâm Hạ Long",None,"run","đang khai thác"], ["Cao tốc","Cao tốc Hạ Long – Hải Phòng",8,"run","đang khai thác"], ["Sân bay","Sân bay Vân Đồn",50,"run","đang khai thác"]),
 "vhvb": L(["Cảng","Cảng Liên Chiểu",8,"build:2030","khởi công 4/2026"], ["Đường lớn","Đường tránh Nam Hải Vân mở rộng 6 làn",None,"plan","duyệt chủ trương 1/2026"], ["Hầm","Hầm Hải Vân 1, 2",None,"run","đang khai thác"], ["Khu kinh tế","Khu thương mại tự do Đà Nẵng",None,"plan","đang chuẩn bị"], ["Sân bay","Sân bay Đà Nẵng",20,"run","đang khai thác"]),
 "vcp": L(near(METRO1,0.5), ["Bệnh viện","Bệnh viện Vinmec Central Park",None,"run","trong khu"], ["Thương mại","Landmark 81, Vincom",None,"run","trong khu"], near(TT4,4)),
 "vgp": L(near(VD3,1), near(METRO1,4), near(LT,30), ["Công nghệ cao","Khu Công nghệ cao TP.HCM",3,"run","nguồn người thuê là kỹ sư, chuyên gia"], ["Đại học","Đại học Quốc gia TP.HCM",5,"run","đang hoạt động"], ["Thương mại","Vincom Mega Mall Grand Park, công viên 36 ha",None,"run","trong khu"]),
 "mcp": L(near(VD3,1), near(METRO1,4), near(LT,30), ["Công nghệ cao","Khu Công nghệ cao TP.HCM",3,"run","đang hoạt động"], ["Đại học","Đại học Quốc gia TP.HCM",5,"run","đang hoạt động"]),
 "lbv": L(near(VD3,1), near(METRO1,4), near(LT,30), ["Công nghệ cao","Khu Công nghệ cao TP.HCM",3,"run","đang hoạt động"], ["Đại học","Đại học Quốc gia TP.HCM",5,"run","đang hoạt động"]),
 "vgr": L(["Metro","Metro số 1, ga Ba Son",None,"run","chạy từ 12/2024"], ["Cầu","Cầu Thủ Thiêm 2",None,"run","thông xe 2022"], near(TT4,3)),
 "mtd": L(["Metro","Metro số 1, ga Thảo Điền",None,"run","chạy từ 12/2024"], near(HCMLT,1), near(LT,35), ["Trường học","Các trường quốc tế Thảo Điền, An Phú",2,"run","nhiều người nước ngoài thuê"]),
 "lrs": L(["Metro","Metro số 1, ga Thảo Điền – An Phú",None,"run","chạy từ 12/2024"], near(HCMLT,1), near(LT,35)),
 "tgc": L(near(HCMLT,1), near(METRO1,2), near(TT4,5), near(LT,33), ["Thương mại","Trung tâm thương mại và kênh nhạc nước The Global City",None,"build:2027","đang xây"]),
 "vgpd": L(["Cầu","Cầu Cần Giờ thay phà Bình Khánh",None,"plan","kế hoạch khởi công quý III/2026, xong khoảng giữa 2028; chưa thấy tin khởi công"], ["Đường lớn","Mở rộng đường Rừng Sác",None,"plan","chấp thuận 4/2026"], ["Cảng","Cảng trung chuyển quốc tế Cần Giờ",None,"plan","đang chuẩn bị"]),
 "vgc": L(["Cao tốc","Cao tốc TP.HCM – Mộc Bài",5,"plan","mục tiêu khởi công 2026, chưa xác nhận đã khởi công"], ["Vành đai","Vành đai 3 TP.HCM đoạn Long An",15,"build:2026","mục tiêu 12/2026"], ["Khu công nghiệp","Cụm KCN Đức Hòa (Long An)",5,"run","nguồn người thuê là công nhân, chuyên gia"]),
}
INFRA_SRC = [
 ["VOV: cầu Mễ Sở gấp rút về đích trước APEC 2027", "http://vov.vn/xa-hoi/cau-me-so-vuon-minh-giua-song-hong-gap-rut-ve-dich-truoc-apec-2027-post1348736.vov"],
 ["Nhân Dân: tiến độ cầu Trần Hưng Đạo, Hồng Hà, Mễ Sở", "https://nhandan.vn/ba-du-an-xay-dung-cau-tran-hung-dao-hong-ha-va-me-so-co-tien-do-xay-lap-vuot-ke-hoach-dieu-chinh-post1001662.html"],
 ["Báo Xây dựng: cầu Tứ Liên vượt mốc 2.500 tỷ", "https://baoxaydung.vn/ha-noi-cau-tu-lien-vuot-moc-2500-ty-dong-san-luong-xay-lap-192261114115034239.htm"],
 ["Bộ Xây dựng: đường song hành Vành đai 4", "https://moc.gov.vn/vn/tin-tuc/1184/93610/du-an-vanh-dai-4--vung-thu-do-thong-xe-ky-thuat-duong-song-hanh-ngay-trong-thang-62026.aspx"],
 ["Znews: sân vận động VinFast – Trống Đồng", "https://znews.vn/toan-canh-dai-cong-truong-san-van-dong-vinfast-trong-dong-135000-cho-ngoi-post1697603.html"],
 ["Soha: sân bay Long Thành khai thác 24/12/2026", "https://soha.vn/san-bay-long-thanh-khai-thac-thuong-mai-ngay-24-12-moi-ngay-20-30-chuyen-bay-198261119230947646.htm"],
 ["Znews: cầu Thủ Thiêm 4", "https://znews.vn/cau-thu-thiem-4-hon-5000-ty-se-khoi-cong-quy-iv2026-post1614131.html"],
 ["Tuổi Trẻ: cao tốc TP.HCM – Mộc Bài", "https://tuoitre.vn/plo/thong-tin-moi-nhat-ve-tien-do-cao-toc-tphcm-moc-bai-post897008.html"],
 ["Tiền Phong: hạ tầng Vũ Yên, Hải Phòng", "https://tienphong.vn/ha-tang-chien-luoc-mo-rong-ban-do-do-thi-hai-phong-dua-vu-yen-buoc-len-vi-tri-trung-tam-moi-post1870505.tpo"],
 ["Tuổi Trẻ: đường nối cảng Liên Chiểu", "https://tuoitre.vn/da-nang-rot-gan-2-000-ti-mo-rong-tuyen-duong-chien-luoc-6-lan-xe-ket-noi-cang-lien-chieu-20260120185103482.htm"]
]

# ===== 3. VIEW THEO MẶT BẰNG TỪNG DỰ ÁN =====
# [tên view, điểm, ghi chú]. Lấy theo mặt bằng, ảnh phối cảnh và ảnh thực tế chủ đầu tư công bố;
# căn cụ thể phải xem tại chỗ (tòa, tầng, hướng nhìn có bị che không).
W, G, C, R, K = 90, 85, 80, 60, 55   # mặt nước, công viên, thành phố, đường lớn, nội khu kín
def V(water=(), green=(), city=None, road=None, extra=()):
    o=[[n, s, nt] for n, s, nt in water]+[[n, s, nt] for n, s, nt in green]
    if city: o.append([city, C, "thoáng, ít bị che chắn"])
    o += [list(x) for x in extra]
    if road: o.append([road, R, "thoáng nhưng ồn, bụi"])
    o.append(["Nội khu kín, sát tòa đối diện", K, "ít riêng tư, thiếu sáng"])
    return o
VIEWS = {
 "op1": V([["Hồ trung tâm khoảng 24,5 ha", 92, "mặt nước lớn nhất khu, giữ giá tốt"], ["Biển hồ nước mặn khoảng 6,1 ha", W, "đẹp nhưng cuối tuần đông, ồn"]], [["Công viên, sân thể thao nội khu", G, "xanh, thoáng"]], "Nhìn về nội đô, sông Hồng (tầng cao hướng Tây)", "Cao tốc Hà Nội – Hải Phòng, đường lớn"),
 "mwf": V([["Biển hồ nước mặn Ocean Park 1", W, "phân khu Waterfront hướng ra biển hồ"]], [["Công viên nội khu", G, "xanh"]], "Thành phố, Ocean Park nhìn xa", "Đường lớn trong khu"),
 "mls": V([["Hồ trung tâm Ocean Park 1", 92, "phân khu Lakeside hướng ra hồ"]], [["Công viên nội khu", G, "xanh"]], "Thành phố nhìn xa", "Đường lớn trong khu"),
 "mpp": V([["Hồ, biển hồ Ocean Park 1 (nhìn xa)", 85, "tùy tòa, cần xem sa bàn"]], [["Công viên nội khu Park Place", G, "xanh, yên tĩnh"]], "Thành phố nhìn xa", "Đường lớn trong khu"),
 "op2": V([["Biển hồ, công viên nước, kênh nội khu", W, "lô ven mặt nước giữ giá tốt"]], [["Công viên, vườn nội khu", G, "xanh"]], None, "Trục đường chính, đại lộ"),
 "lsb": V([["Biển hồ, kênh Ocean Park 2", W, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Nhìn xa về sông Hồng, nội đô", "Trục đường chính"),
 "mgc": V([["Biển hồ, công viên nước Ocean Park 2", W, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Nhìn xa, thoáng", "Trục đường chính"),
 "op3": V([["Hồ, kênh nội khu", W, "lô ven mặt nước"]], [["Công viên nội khu", G, "xanh"]], None, "Trục đường chính"),
 "hlx": V([["Biển, vịnh Hạ Long – Quảng Yên", 93, "lô ven biển, khan hiếm"], ["Sông, kênh nội khu", 85, "mát, thoáng"]], [["Đồi núi, công viên", G, "xanh"]], None, "Quốc lộ 18, đại lộ 51 m"),
 "oly": V([["Hồ, công viên nội khu", 88, "xanh, thoáng"]], [], None, "Vành đai 3,5, quốc lộ 1A", [["Sân vận động Trống Đồng", 70, "điểm nhấn nhưng ồn, kẹt xe ngày có sự kiện"]]),
 "smc": V([["Hồ trung tâm, công viên Nhật Bản", 88, "xanh, thoáng"]], [["Công viên nội khu", G, "xanh"]], "Thành phố, Mỹ Đình nhìn xa", "Đại lộ Thăng Long"),
 "mwh": V([["Hồ điều hòa, công viên Smart City", 85, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Thành phố nhìn xa", "Đường lớn quanh khu"),
 "lev": V([["Công viên trung tâm, hồ Smart City", 88, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Thành phố nhìn xa", "Đại lộ Thăng Long"),
 "tch": V([["Hồ nước, công viên trung tâm Times City", 88, "xanh, thoáng"]], [["Công viên Park Hill", G, "xanh"]], "Thành phố nhìn xa", "Đường Minh Khai, Vành đai 2,5"),
 "wpt": V([], [], "Thành phố, Trung tâm Hội nghị Quốc gia (tầng cao)", "Đường Phạm Hùng"),
 "gbay": V([["Hồ điều hòa, công viên", 85, "xanh, thoáng"]], [], "Thành phố, Mỹ Đình nhìn xa", "Đại lộ Thăng Long"),
 "gard": V([], [["Công viên nội khu Gardenia", G, "xanh"]], "Thành phố, sân vận động Mỹ Đình", "Đường Hàm Nghi"),
 "skl": V([["Hồ, công viên Cầu Giấy", 92, "mặt nước và cây xanh sát dự án"]], [], "Thành phố nhìn xa", "Đường Phạm Hùng"),
 "metro": V([["Hồ Thủ Lệ, công viên Thủ Lệ", 92, "mặt nước sát dự án"], ["Hồ Tây nhìn xa (tầng cao)", 88, "hiếm"]], [], "Thành phố, lõi Ba Đình", "Đường Liễu Giai, Kim Mã"),
 "cxl": V([], [["Công viên nội khu dự án", G, "dự án nhỏ nên mảng xanh hạn chế"]], "Thành phố nhìn xa (tầng cao)", "Đường Nguyễn Trãi, metro trên cao (ồn)"),
 "symp": V([["Sông Đuống", 88, "thoáng, mát"], ["Kênh, hồ nội khu", W, "xanh"]], [], None, "Trục đường lớn"),
 "rvs": V([["Kênh đào, hồ nội khu Riverside", 92, "nét riêng của khu"], ["Sông Đuống (nhìn xa)", 85, "thoáng"]], [["Công viên, cây xanh lâu năm", G, "xanh"]], None, "Trục đường lớn"),
 "ggcl": V([["Hồ trung tâm, kênh nội khu", W, "tùy phân khu"]], [["Công viên nội khu", G, "xanh"]], None, "Vành đai 3, trục đường lớn", [["Khu di tích Cổ Loa", 80, "cảnh quan lịch sử"]]),
 "mga": V([["Hồ, kênh Global Gate", 88, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Thành phố nhìn xa, cầu Tứ Liên", "Trục đường lớn"),
 "vtl": V([["Hồ, kênh nội khu", W, "lô ven mặt nước"]], [["Công viên nội khu", G, "xanh"]], None, "Đại lộ Thăng Long"),
 "vwc": V([["Hồ, kênh nội khu", W, "lô ven mặt nước"]], [["Công viên nội khu", G, "xanh"]], None, "Đường lớn, Vành đai 4"),
 "imhp": V([["Sông Cấm", 88, "thoáng, mát"]], [["Công viên nội khu", G, "xanh"]], None, "Đường lớn"),
 "vri": V([["Sông Cấm, sông Bạch Đằng", 93, "lô ven sông, khan hiếm"], ["Biển hồ, kênh nội khu", W, "xanh"]], [], None, "Trục đường chính"),
 "vmar": V([["Hồ, kênh nội khu, bến du thuyền", W, "lô ven mặt nước"]], [["Công viên nội khu", G, "xanh"]], None, "Đường lớn"),
 "vsc": V([["Hồ, công viên trung tâm Star City", 88, "xanh"]], [["Công viên nội khu", G, "xanh"]], None, "Đại lộ Lê Lợi"),
 "vdb": V([["Vịnh Hạ Long, biển", 95, "khan hiếm nhưng giá rao đang giảm mạnh"]], [["Đồi núi", G, "xanh"]], None, "Đường lớn ven biển"),
 "vhvb": V([["Biển, vịnh Đà Nẵng", 95, "khan hiếm"], ["Núi, đèo Hải Vân", 85, "xanh, nhưng chú ý sạt lở"]], [], None, "Đường ven biển"),
 "vcp": V([["Sông Sài Gòn", 92, "thoáng, khan hiếm"], ["Công viên ven sông khoảng 14 ha", 88, "xanh"]], [], "Landmark 81, thành phố", "Đường Điện Biên Phủ, Nguyễn Hữu Cảnh"),
 "vgp": V([["Công viên khoảng 36 ha, hồ nội khu", 88, "xanh, thoáng"], ["Sông Tắc, sông Đồng Nai (nhìn xa)", 85, "thoáng"]], [], None, "Đường Nguyễn Xiển, Vành đai 3"),
 "mcp": V([["Công viên 36 ha Grand Park", 88, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Sông, thành phố nhìn xa", "Đường lớn, Vành đai 3"),
 "lbv": V([["Công viên 36 ha Grand Park", 88, "tùy tòa"]], [["Công viên nội khu", G, "xanh"]], "Sông, thành phố nhìn xa", "Đường lớn, Vành đai 3"),
 "vgr": V([["Sông Sài Gòn, Thủ Thiêm", 95, "khan hiếm"]], [], "Quận 1, thành phố", "Đường Tôn Đức Thắng"),
 "mtd": V([["Sông Sài Gòn", 92, "thoáng"]], [], "Thành phố, Quận 1, Thủ Thiêm", "Xa lộ Hà Nội, metro trên cao (ồn)"),
 "lrs": V([["Sông Sài Gòn", 92, "thoáng"]], [], "Thành phố, Thủ Thiêm", "Xa lộ Hà Nội, metro trên cao (ồn)"),
 "tgc": V([["Kênh, hồ nhạc nước trung tâm", 88, "điểm nhấn của khu"], ["Sông Giồng Ông Tố (nhìn xa)", 85, "thoáng"]], [["Công viên nội khu", G, "xanh"]], "Thủ Thiêm, thành phố nhìn xa", "Đường Đỗ Xuân Hợp, Liên Phường"),
 "vgpd": V([["Biển Cần Giờ", 93, "lô mặt biển"], ["Biển hồ nội khu", W, "xanh"]], [["Rừng ngập mặn, công viên", G, "xanh"]], None, "Đường Rừng Sác"),
 "vgc": V([["Hồ, kênh nội khu", 85, "xanh"]], [["Công viên nội khu", G, "xanh"]], None, "Tỉnh lộ, đường lớn"),
}

# ===== 4. CỤM KHU VỰC SO GIÁ =====
CL = {}
for c, ids in {"Hà Nội phía Đông":"op1 mwf mls mpp op2 op3 lsb mgc symp rvs", "Hà Nội phía Tây":"smc mwh lev wpt gbay gard skl vtl vwc",
 "nội đô Hà Nội":"cxl tch metro", "Hà Nội phía Bắc":"ggcl mga", "Hà Nội phía Nam":"oly", "TP.HCM phía Đông (Thủ Đức)":"vgp mcp lbv",
 "An Phú – Thảo Điền":"mtd lrs tgc", "trung tâm TP.HCM":"vcp vgr", "ven TP.HCM":"vgpd vgc", "Hải Phòng":"imhp vri vmar",
 "Quảng Ninh":"hlx vdb", "Thanh Hóa":"vsc", "Đà Nẵng":"vhvb"}.items():
    for i in ids.split(): CL[i] = c
CITY = {"hn": [k for k, v in CL.items() if "Hà Nội" in v], "hcm": [k for k, v in CL.items() if "TP.HCM" in v or "Thảo Điền" in v]}

ids = set(VIEWS) | set(INFRA)
assert set(VIEWS) == set(INFRA) == set(CL), (set(VIEWS) ^ set(INFRA), set(CL) ^ set(VIEWS))
data = {"dev": DEV, "adj": ADJ, "infra": INFRA, "infraSrc": INFRA_SRC, "views": VIEWS, "cl": CL, "city": CITY}
js = ("/* Hồ sơ chủ đầu tư, hạ tầng quanh dự án, view theo mặt bằng, cụm so giá. Cập nhật 2026-12-09.\n"
      "   Sinh bằng tools/gen_deep.py, sửa trong file Python rồi chạy lại. */\nwindow.DXT_DEEP=" + json.dumps(data, ensure_ascii=False) + ";\n")
open(out, "w", encoding="utf-8").write(js)
print(len(ids), "dự án")

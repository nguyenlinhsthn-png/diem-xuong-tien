# Sinh data/projects-q15.js: điểm tự chấm các tiêu chí bổ sung (phiếu 15 tiêu chí), thang cố định.
import json, sys
out = sys.argv[1]
C_HN="Hồ Gươm"; C_HCM="chợ Bến Thành"; C_HP="Nhà hát Lớn Hải Phòng"; C_HL="Quảng trường 30-10 Hạ Long"; C_TH="Quảng trường Lam Sơn"; C_DN="Cầu Rồng"
# Google Maps đo 08/12/2026, xe ô tô, giờ lúc đo: (km, phút, điểm đến)
MAP={"op1":(14.7,33,C_HN),"cxl":(10.9,31,C_HN),"op2":(19.1,36,C_HN),"op3":(20.0,37,C_HN),"hlx":(16.6,22,C_HL),"oly":(11.2,38,C_HN),
"smc":(16.3,44,C_HN),"tch":(6.7,18,C_HN),"wpt":(10.8,40,C_HN),"gbay":(11.8,38,C_HN),"gard":(12.4,43,C_HN),"skl":(11.9,39,C_HN),"metro":(6.1,25,C_HN),
"symp":(12.4,28,C_HN),"ggcl":(8.9,28,C_HN),"rvs":(12.6,28,C_HN),"vtl":(20.9,50,C_HN),"vwc":(22.8,53,C_HN),"mwh":(17.0,46,C_HN),"lev":(16.3,44,C_HN),
"mga":(11.0,26,C_HN),"mwf":(14.7,34,C_HN),"mls":(14.7,33,C_HN),"mpp":(14.7,33,C_HN),"lsb":(20.3,38,C_HN),"mgc":(19.1,36,C_HN),
"imhp":(3.2,9,C_HP),"vri":(5.9,12,C_HP),"vmar":(6.4,17,C_HP),"vsc":(4.6,13,C_TH),"vdb":(3.7,5,C_HL),"vhvb":(18.7,38,C_DN),
"vcp":(5.7,19,C_HCM),"vgp":(24.0,54,C_HCM),"vgr":(3.1,13,C_HCM),"vgpd":(62.8,128,C_HCM),"vgc":(51.6,109,C_HCM),"mtd":(8.0,22,C_HCM),
"mcp":(24.0,54,C_HCM),"lrs":(9.0,24,C_HCM),"lbv":(24.0,54,C_HCM),"tgc":(12.3,28,C_HCM)}
NEAR={"lev":"đo theo Vinhomes Smart City","mls":"đo theo Vinhomes Ocean Park 1","mpp":"đo theo Vinhomes Ocean Park 1","mgc":"đo theo Vinhomes Ocean Park 2","mcp":"đo theo Vinhomes Grand Park","lbv":"đo theo Vinhomes Grand Park","vhvb":"đo tới phường Hòa Hiệp Bắc; Làng Vân nằm sâu hơn dưới chân đèo Hải Vân","vgpd":"đo tới bãi biển Cần Giờ","vgc":"đo tới thị trấn Hậu Nghĩa"}
# id: dev, ngoai, noi, laptl-cls, gross yield, rent note, risk, năm bàn giao đầu (số năm tới 2026, None = chưa bàn giao), đầu tư nhiều, giugia seg, phí (thấp,cao nghìn đ/m2 | None=thấp tầng), phí ghi chú, qh
D={
"op1":("vh","ven","mega","mature",(4,5),"căn nhỏ",None,7,0,"cc",(8,16.5),"Sapphire ~8.000, các tòa khác ~16.500 đ/m²",(75,"Cầu Ngọc Hồi (Vành đai 4) dự kiến 2027 rút ngắn đường sang phía Nam; khu đã đủ đường nội đô.")),
"cxl":("mh","noi",None,"cxl",None,"",None,None,0,"cc",(20,25),"ước tính theo dự án Masterise cùng phân khúc (Masteri Waterfront ~20.700 đ/m²)",(70,"Metro 2A Cát Linh – Hà Đông đã chạy dọc Nguyễn Trãi; không có công trình lớn mới quanh dự án.")),
"op2":("vh","moi","part","grow65",(0.9,0.9),"liền kề",None,4,1,"ven",None,"",(80,"Cầu Ngọc Hồi (Vành đai 3,5) và cầu Mễ Sở (Vành đai 4) có quyết định đầu tư, vốn và mốc 2027.")),
"op3":("vh","moi","part","grow55",None,"",None,4,1,"ven",None,"",(80,"Hưởng cùng cầu Mễ Sở (Vành đai 4) và cầu Ngọc Hồi như Ocean Park 2, mốc 2027.")),
"hlx":("vh","moi",None,"notyet45",None,"",None,None,1,"nd",None,"",(70,"Cầu vượt QL18 đã thông xe kỹ thuật, đại lộ 51 m đang thi công.")),
"oly":("vh","moi",None,"oly",None,"",None,None,1,"ven",None,"",(80,"Cầu Ngọc Hồi (mốc 7/2027) và sân vận động Trống Đồng (dự kiến 7/2027) đang xây; tiến độ dự án kéo dài tới 2036.")),
"smc":("vh","ven","mega","mature",(3.3,3.8),"2PN",None,7,0,"cc",(8,18),"Sapphire ~8.000 (có thể tăng ~14.300 sau hỗ trợ), Ruby ~18.000 đ/m²",(80,"Metro số 5 Văn Cao – Hòa Lạc khởi công 12/2025; đường song hành Vành đai 4 đã thông tới Đại lộ Thăng Long.")),
"tch":("vh","noi","mega","mature",(2.5,2.8),"2PN",None,13,0,"cc",(12,17),"12.000–17.000 đ/m²",(65,"Khu nội đô đã hoàn thiện hạ tầng, không có công trình lớn mới.")),
"wpt":("vh","noi","compact","mature",(3.1,3.4),"2PN",None,6,0,"cc",(15,18),"ước tính 15.000–18.000 đ/m² theo dự án Vinhomes cùng phân khúc",(75,"Hưởng metro số 5 phía Tây (khởi công 12/2025).")),
"gbay":("vh","ven","compact","mature",(2.7,3.1),"2PN",None,9,0,"cc",(17,17),"căn hộ 17.000 đ/m²",(75,"Hưởng metro số 5 và Đại lộ Thăng Long.")),
"gard":("vh","noi","compact","mature",(2.6,2.9),"2PN",None,9,0,"cc",(15,18),"ước tính 15.000–18.000 đ/m²",(70,"Khu đã hoàn thiện, hưởng gián tiếp hạ tầng phía Tây.")),
"skl":("vh","noi","compact","mature",(2.8,3.3),"2PN",None,8,0,"cc",(15,18),"ước tính 15.000–18.000 đ/m²",(70,"Khu đã hoàn thiện, không có công trình lớn mới.")),
"metro":("vh","noi","compact","mature",(2.2,2.4),"2PN",None,8,0,"cc",(18.7,20),"18.700–20.000 đ/m²",(65,"Khu lõi nội đô đã hoàn thiện, không có công trình lớn mới.")),
"symp":("vh","ven","mega","mature",(2,3),"2PN",None,8,0,"cc",(15,17),"ước tính 15.000–17.000 đ/m²",(70,"Hạ tầng phía Đông tiếp tục cải thiện, chưa có công trình lớn có mốc gần.")),
"ggcl":("vh","moi","part","grow50",(1,1),"liền kề",None,1,1,"ven",None,"",(60,"Phía Bắc Hà Nội đang đầu tư hạ tầng nhưng chưa có công trình lớn có mốc trong 12 tháng tới.")),
"rvs":("vh","ven","mega","mature",(1,1.5),"biệt thự",None,14,0,"tthn",None,"",(65,"Khu đã hoàn thiện hạ tầng.")),
"vtl":("vh","ven","compact","mature",(1,1.5),"thấp tầng","flood",10,0,"tthn",None,"",(80,"Metro số 5 (khởi công 12/2025) và đường song hành Vành đai 4 chạy cạnh Đại lộ Thăng Long.")),
"vwc":("vh","moi","part","grow55w",(1,1),"liền kề",None,0,1,"ven",None,"",(80,"Cầu Hồng Hà (Vành đai 4) dự kiến thông xe kỹ thuật 7/2027; song hành Vành đai 4 đã thông tới Đại lộ Thăng Long.")),
"mwh":("mh","ven","mega","mature",(3.7,3.8),"2PN",None,3,0,"cc",(16,20),"ước tính 16.000–20.000 đ/m² theo dự án Masteri khác",(80,"Hưởng metro số 5 và Vành đai 4 như Smart City.")),
"lev":("mh","ven","mega","grow75",(2.5,3),"2PN (ước tính)",None,None,0,"cc",(20,25),"ước tính theo dự án Lumière cùng phân khúc",(80,"Hưởng metro số 5 và Vành đai 4.")),
"mga":("mh","moi",None,"grow50",None,"",None,None,1,"cc2",(18,22),"ước tính theo dự án Masteri khác",(60,"Hạ tầng phía Bắc đang đầu tư, chưa có mốc lớn trong 12 tháng tới.")),
"mwf":("mh","ven","mega","mature",(3.1,3.3),"2PN",None,4,0,"cc",(20.7,20.7),"16.000 phí quản lý Masteri + 4.700 tiện ích Vinhomes = 20.700 đ/m²",(75,"Hưởng cầu Ngọc Hồi 2027 phía Đông.")),
"mls":("mh","ven","mega","grow70",(3,3),"2PN (ước tính)",None,None,0,"cc",(20,21),"ước tính như Masteri Waterfront ~20.700 đ/m²",(75,"Hưởng hạ tầng phía Đông.")),
"mpp":("mh","ven","mega","grow70",(1.5,2),"2PN (ước tính)",None,None,0,"cc",(20,21),"ước tính như Masteri Waterfront ~20.700 đ/m²",(75,"Hưởng hạ tầng phía Đông.")),
"lsb":("mh","moi",None,"grow55",None,"",None,None,1,"cc2",(18,22),"ước tính theo dự án Masterise khác",(80,"Hưởng cầu Ngọc Hồi và cầu Mễ Sở (Vành đai 4), mốc 2027.")),
"mgc":("mh","moi",None,"grow55",None,"",None,None,1,"cc2",(18,22),"ước tính theo dự án Masterise khác",(80,"Hưởng cầu Ngọc Hồi và cầu Mễ Sở (Vành đai 4), mốc 2027.")),
"imhp":("vh","noi","compact","mature",(1,1.5),"thấp tầng",None,8,0,"tinh",(12,15),"ước tính 12.000–15.000 đ/m²",(65,"Khu trung tâm đã hoàn thiện hạ tầng.")),
"vri":("vh","moi","part","grow55",(1,1),"thấp tầng","island",3,1,"tinh",None,"",(65,"Thủy Nguyên là khu phát triển mới của Hải Phòng, nối trung tâm bằng cầu.")),
"vmar":("vh","noi","compact","mature",(1,1.5),"thấp tầng",None,7,0,"tinh",None,"",(65,"Khu đã hình thành, hạ tầng ổn định.")),
"vsc":("vh","noi","compact","mature",(1,1.5),"thấp tầng",None,8,0,"tinh",None,"",(65,"Khu đã hình thành, hạ tầng ổn định.")),
"vdb":("vh","noi","compact","vdb",(1,1.4),"thấp tầng",None,9,1,"nd",None,"",(60,"Hạ tầng đã có; cạnh tranh nguồn cung với Hạ Long Xanh.")),
"vhvb":("vh","xa",None,"notyet35",None,"","env_lv",None,1,"nd",None,"",(50,"Xa trung tâm Đà Nẵng, phụ thuộc tuyến đường ven biển và hầm Hải Vân hiện có.")),
"vcp":("vh","noi","mega","mature",(2.7,2.8),"2PN","metro",10,0,"cc",(19,19),"căn hộ 19.000 đ/m²",(70,"Metro số 1 đã chạy, ga Tân Cảng sát dự án.")),
"vgp":("vh","ven","mega","mature",(3.3,3.8),"2PN",None,6,0,"cc",(8,15),"Sapphire ~8.000; The Beverly, Masteri 15.000–20.000 đ/m²",(80,"Vành đai 3 đoạn trên cao Tân Vạn – Long Thành đi qua dự án, dự kiến xong 2026.")),
"vgr":("vh","noi","compact","mature",(2,3),"2PN (ước tính)","metro",8,0,"cc",(20,25),"ước tính theo dự án hạng sang cùng khu",(70,"Ga metro Ba Son sát dự án đã chạy.")),
"vgpd":("vh","xa",None,"notyet35",None,"","env_cg",None,1,"nd",None,"",(45,"Cầu Cần Giờ mới là kế hoạch (khởi công Q3/2026, xong giữa 2028); đường Rừng Sác mở rộng mới được chấp thuận 4/2026.")),
"vgc":("vh","xa",None,"notyet45",None,"",None,None,1,"nd",None,"",(50,"Xa trung tâm TP.HCM, phụ thuộc các tuyến kết nối Long An – TP.HCM chưa có mốc rõ.")),
"mtd":("mh","noi","compact","mature",(3.3,3.6),"2PN","metro",10,0,"cc",(18,18),"18.000 đ/m²",(70,"Ga metro số 1 Thảo Điền sát dự án đã chạy.")),
"mcp":("mh","ven","mega","mature",(2.5,3),"2PN (ước tính)",None,3,0,"cc",(15,20),"15.000–20.000 đ/m²",(80,"Hưởng metro số 1 và Vành đai 3.")),
"lrs":("mh","noi","compact","mature",(3.3,4.2),"2PN","metro",3,0,"cc",(20,25),"ước tính theo dự án Lumière cùng phân khúc",(70,"Gần ga metro An Phú, Thảo Điền đã chạy.")),
"lbv":("mh","ven","mega","mature",(2.5,3),"2PN (ước tính)",None,2,0,"cc",(15,20),"ước tính như Masteri Centre Point 15.000–20.000 đ/m²",(80,"Hưởng metro số 1 và Vành đai 3.")),
"tgc":("mh","noi","part","grow65",None,"",None,1,0,"cc",(18,22),"ước tính theo dự án Masterise khác",(75,"Gần Thủ Thiêm, Vành đai 2, cao tốc Long Thành.")),
}
fmt=lambda x:(("%.1f"%x).rstrip("0").rstrip(".")).replace(".",",")
def vitri(k):
    km,mn,c=MAP[k]
    sd=90 if km<=5 else 80 if km<=10 else 70 if km<=15 else 60 if km<=20 else 50 if km<=30 else 35
    st=90 if mn<=15 else 80 if mn<=25 else 70 if mn<=35 else 60 if mn<=45 else 50 if mn<=60 else 40 if mn<=90 else 30
    s=round((sd+st)/2); flag=D[k][6]
    tm=f"{mn//60} giờ {mn%60} phút" if mn>=60 else f"{mn} phút"
    why=f"Google Maps (08/12/2026): {fmt(km)} km, khoảng {tm} lái xe tới {c}"+(f" ({NEAR[k]})" if k in NEAR else "")+"."
    if flag=="metro": s=min(95,s+5); why+=" Có ga metro đang chạy sát dự án (+5)."
    if flag=="island": s-=10; why+=" Nằm trên đảo, vào trung tâm phụ thuộc cầu (−10)."
    return [s, why+" Điểm = trung bình thang quãng đường và thang thời gian; giờ cao điểm thường lâu hơn."]
NGOAI={"noi":[85,"Khu đô thị đã hình thành: trường, bệnh viện, chợ, siêu thị có sẵn quanh dự án."],
 "ven":[75,"Khu ven trung tâm đã có dân cư; trường, bệnh viện, siêu thị trong bán kính vài km, một phần nằm trong đại đô thị."],
 "moi":[55,"Khu phát triển mới: tiện ích ngoài dự án còn mỏng, phần lớn trông vào tiện ích nội khu và hạ tầng đang làm."],
 "xa":[45,"Xa trung tâm, tiện ích ngoài dự án còn rất ít; trường, bệnh viện lớn cách xa."]}
NOI={"mega":[85,"Đại đô thị đang vận hành: công viên lớn, hồ, trường học, bệnh viện, trung tâm thương mại trong khu."],
 "compact":[75,"Dự án quy mô vừa, có hồ bơi, công viên, an ninh, thương mại chân đế; ít tiện ích lớn như bệnh viện, trường trong khu."],
 "part":[70,"Tiện ích đã vận hành một phần, phần còn lại đang xây theo quy hoạch."],
 "plan":[55,"Chưa bàn giao: tiện ích mới có trên thiết kế (hồ bơi, công viên, thương mại), chưa kiểm chứng được chất lượng và chi phí sử dụng thực tế."]}
LAP={"mature":[85,"Đã bàn giao nhiều năm, cư dân ở thực đông."],"grow75":[75,"Dự án mới trong đại đô thị đã đông dân, dòng dân dịch chuyển về sẵn có."],
 "grow70":[70,"Dự án mới nằm trong đại đô thị đã có cư dân; cần theo dõi tiến độ bàn giao từng tòa."],"grow65":[65,"Đang bàn giao theo đợt, cư dân tăng dần nhưng chưa dày."],
 "grow55":[55,"Mới bàn giao một phần, khu vực còn ít dân; tốc độ lấp đầy phụ thuộc hạ tầng và việc làm quanh đó."],"grow55w":[55,"Cư dân đầu tiên về từ 3/2026, hàng trăm căn bàn giao 4/2026; phần lớn còn trống."],
 "grow50":[50,"Đang xây và bàn giao theo phân khu, người mua chủ yếu là nhà đầu tư."],"cxl":[70,"Chưa bàn giao (dự kiến 2029–2030), nhưng nằm giữa khu nội đô đông dân, nhu cầu ở thực sẵn có."],
 "oly":[40,"Chưa mở bán lẻ, tiến độ toàn dự án kéo tới 2036; lấp đầy còn rất xa."],"notyet45":[45,"Chưa hình thành dân cư; lấp đầy phụ thuộc tốc độ xây và hạ tầng kết nối."],
 "notyet35":[35,"Dự án nghỉ dưỡng hoặc xa trung tâm, người mua chủ yếu đầu tư; ở thực sẽ hình thành chậm."],"vdb":[45,"Đã bàn giao nhưng giá rao giảm ~45% trong 12 tháng, nhiều căn rao bán lại; ở thực còn mỏng."]}
def thue(g,note):
    lo,hi=g; f=lambda x:max(0,x*0.825-0.3); n1,n2=f(lo),f(hi); m=(n1+n2)/2
    s=85 if m>=4 else 70 if m>=3 else 60 if m>=2.5 else 50 if m>=2 else 40 if m>=1.5 else 30 if m>=1 else 20
    rng=fmt(n1) if abs(n1-n2)<0.05 else f"{fmt(n1)}–{fmt(n2)}"; gr=fmt(lo) if lo==hi else f"{fmt(lo)}–{fmt(hi)}"
    return [s,f"Lợi suất gộp {note} ~{gr}%/năm; trừ thuế cho thuê 10%, trống 1 tháng/năm, phí và sửa chữa ~0,3% giá trị: ròng ~{rng}%/năm, thấp hơn nhiều lãi vay 12–14%. Giá thuê là giá rao."]
RR={None:[65,"Chưa thấy báo chí nêu rủi ro lớn về ngập, tranh chấp hay môi trường. Vẫn cần kiểm tra ngập cục bộ và tình trạng pháp lý từng căn."],
 "flood":[40,"Khu Nam An Khánh ngập sâu nhiều lần khi mưa lớn (9/2024 sau bão Yagi, 8/2025) do thoát nước chưa hoàn chỉnh. Kiểm tra cao độ lô và lịch sử ngập từng tuyến đường."],
 "island":[60,"Dự án trên đảo, kết nối vào trung tâm phụ thuộc cầu; cần kiểm tra cao độ nền và phương án chống ngập khi triều cường, bão."],
 "env_cg":[40,"Dự án lấn biển; báo cáo tác động môi trường bị chuyên gia phản biện về xói lở, sụt lún (RFA 11/2026). Kết nối phụ thuộc cầu Cần Giờ và đường Rừng Sác mở rộng, đều chưa xong."],
 "env_lv":[45,"Báo cáo tác động môi trường dự án Làng Vân bị chuyên gia phản biện (RFA 11/2026); địa hình đồi núi ven biển, cần kiểm tra rủi ro sạt lở, bão."]}
RR["metro"]=RR[None]
GIU={"cc":[80,"Căn hộ Vinhomes, Masterise ở đô thị lớn giữ giá tốt qua chu kỳ: giá rao Royal City, Symphony, Times City tăng bình quân 19–22%/năm trong 5 năm; Masteri Thảo Điền mở bán ~35 tr/m² (2014), nay rao 50–85 tr/m²."],
 "cc2":[70,"Căn hộ của chủ đầu tư giữ giá tốt ở đô thị lớn, nhưng nằm ở khu mới chưa hình thành dân cư, chưa có lịch sử giá."],
 "tthn":[80,"Biệt thự, liền kề Vinhomes trong khu đã hình thành ở Hà Nội giữ giá tốt (Riverside, The Harmony giá rao tăng ~20% trong 1 năm)."],
 "ven":[55,"Thấp tầng Vinhomes ở đại đô thị ven đô mới đang điều chỉnh: giá rao Ocean Park 2 giảm ~22,7%, Ocean Park 3 giảm ~17,9% trong 12 tháng."],
 "tinh":[65,"Dự án Vinhomes ở trung tâm tỉnh giữ giá trung bình; thị trường mua lại hẹp hơn Hà Nội, TP.HCM."],
 "nd":[45,"Sản phẩm nghỉ dưỡng hoặc xa trung tâm của chủ đầu tư giữ giá kém: giá rao Vinhomes Dragon Bay giảm ~44,9% trong 12 tháng."]}
def cpsh(fee,note):
    if fee is None: return [70,"Thấp tầng: phí quản lý tính theo m² đất (tham khảo Green Bay ~12.000 đ/m² đất), chi phí lớn là tự bảo trì, sửa chữa nhà. Kiểm tra phí thực tế với ban quản lý."]
    m=(fee[0]+fee[1])/2; s=85 if m<=10 else 75 if m<=15 else 65 if m<=20 else 55
    return [s,f"Phí quản lý {note} (chưa VAT; nguồn: trang môi giới, chưa phải biểu phí chính thức). Thêm gửi xe, bảo trì, nội thất. Thang: ≤10.000 85, ≤15.000 75, ≤20.000 65, cao hơn 55."]
def lapnay(y,inv,k):
    if y is None: return [30,"Chưa bàn giao nên hiện chưa có người ở. Mua để ở phải chờ tới khi nhận nhà, và 1–2 năm đầu sau bàn giao khu thường còn vắng."]
    s=85 if y>=8 else 80 if y>=5 else 70 if y>=3 else 55 if y>=1 else 40
    why=f"Bàn giao đợt đầu khoảng {y} năm trước" if y>=1 else "Mới bàn giao từ 2026"
    if inv: s-=15; why+="; người mua chủ yếu đầu tư, nhiều căn chưa có người ở"
    if k=="vdb": s-=10; why+="; giá rao giảm ~45%, nhiều căn rao bán lại"
    return [s,why+". Ước theo số năm vận hành, chưa khảo sát tại chỗ."]
def cd(y,inv,big):
    if y is None: return [60 if big else 50,"Chưa bàn giao nên chưa có cộng đồng để khảo sát. "+("Dự án nằm trong đại đô thị đã có cư dân, sẽ dùng chung cộng đồng và ban quản lý khu." if big else "Cộng đồng hình thành dần sau bàn giao; giai đoạn đầu nhiều căn của nhà đầu tư, ít người ở thực.")]
    s=80 if y>=5 else 70 if y>=3 else 60 if y>=1 else 50
    if inv: s-=10
    return [s,f"Cộng đồng {'đã ổn định' if y>=5 else 'đang hình thành'} sau ~{max(y,0)} năm vận hành{', quy mô đại đô thị' if big else ''}; ban quản lý của chủ đầu tư vận hành an ninh. Ước theo thời gian vận hành và tỷ lệ ở thực, chưa khảo sát tại chỗ."]
def xd(dev,y):
    base=85 if dev=="mh" else 75
    if y is None: return [base-5,("Masterise" if dev=="mh" else "Vinhomes")+" bàn giao theo chuẩn các dự án trước; dự án này chưa bàn giao nên chưa kiểm chứng."]
    s=base-(5 if y>=10 else 0)
    return [s,("Masterise bàn giao chuẩn cao, quản lý vận hành riêng" if dev=="mh" else "Vinhomes tự quản lý vận hành, chuẩn bàn giao ổn định")+(f"; dự án đã {y} năm, cần kiểm tra mức xuống cấp" if y>=10 else "")+"."]
def kd(y,inv):
    if y is None: return [35,"Kinh doanh shophouse phụ thuộc cư dân thực: dự án chưa có cư dân. Kịch bản thường gặp: 2–3 năm đầu sau bàn giao mặt bằng khó cho thuê, phải giảm giá thuê hoặc để trống."]
    s=75 if y>=5 and not inv else 65 if y>=3 and not inv else 45 if y>=1 else 35
    return [s,"Kinh doanh shophouse phụ thuộc cư dân thực: "+("đã đông dân, mặt bằng có khách." if s>=75 else "dân cư đang tăng, nhiều mặt bằng còn trống." if s>=65 else "cư dân còn mỏng, mặt bằng khó cho thuê.")]
CDT={"vh":[85,"Vinhomes: chủ đầu tư lớn nhất Việt Nam, đã bàn giao hàng chục khu đô thị."],"mh":[85,"Masterise Homes: thương hiệu Masteri, Lumière, nhiều dự án đã bàn giao đúng chuẩn."]}
# Phí tra cứu lại 08/12/2026. Số chưa xác thực 100% thì ghi "khoảng".
VH_OLD="khoảng 15.000–17.000 đ/m², chưa có biểu phí công bố; tham chiếu các tòa Vinhomes cùng thời ở Hà Nội"
MH_GEN="khoảng 18.000–22.000 đ/m², mức thường gặp ở dự án Masterise (trang môi giới), chưa có biểu phí riêng"
FEE2={"wpt":((15,17),VH_OLD),"gard":((15,17),VH_OLD),"skl":((15,17),VH_OLD),"symp":((15,17),VH_OLD),
 "cxl":((18,22),MH_GEN),"mwh":((18,22),MH_GEN),"lev":((18,22),MH_GEN),"lsb":((18,22),MH_GEN),"mgc":((18,22),MH_GEN),"lrs":((18,22),MH_GEN),"tgc":((18,22),MH_GEN),
 "mga":((20,20),"khoảng 20.000 đ/m² (trang môi giới khu Cổ Loa, chưa VAT)"),
 "mls":((20,21),"khoảng 20.000–21.000 đ/m², theo mức Masteri Waterfront cùng khu"),"mpp":((20,21),"khoảng 20.000–21.000 đ/m², theo mức Masteri Waterfront cùng khu"),
 "lbv":((15,20),"khoảng 15.000–20.000 đ/m², theo mức Masteri Centre Point cùng khu"),
 "imhp":((12,15),"khoảng 12.000–15.000 đ/m², chưa có biểu phí công bố"),
 "vgr":((21,23.1),"21.000–23.100 đ/m² (các trang môi giới ghi khác nhau)"),
 "smc":((8,18),"Sapphire khoảng 8.000, Ruby khoảng 18.000 đ/m²"),"op1":((8,16.5),"Sapphire khoảng 8.000, các tòa khác khoảng 13.000–16.500 đ/m²")}
# Chu kỳ = trung bình (A) giá rao 12 tháng và (B) chính sách bán / sức ép bán.
HN_MKT=(-8,"thị trường căn hộ thứ cấp Hà Nội giảm khoảng 8% so với cùng kỳ (CBRE Q3/2026)")
HCM_MKT=(0,"thị trường căn hộ thứ cấp TP.HCM gần như đi ngang so với cùng kỳ (CBRE Q3/2026)")
VH_POL=(70,"Hàng sơ cấp Vinhomes đang có lãi 0% 18–36 tháng hoặc chiết khấu trả sớm (khoảng 11%/năm); lưu ý gói 0% thường cộng thêm vào giá.")
MH_POL=(75,"Masterise đang hỗ trợ lãi 0% giai đoạn đầu, trần lãi khoảng 7,5%/năm 24 tháng tiếp theo, miễn phí quản lý; lợi thế đàm phán qua chính sách chủ đầu tư.")
def sec(n): return (70,f"Khoảng {n} tin rao bán lại: sức ép bán lớn, dễ trả giá.") if n>=500 else (60,f"Khoảng {n} tin rao bán lại: có dư địa trả giá vừa phải.") if n>=60 else (50,f"Chỉ khoảng {n} tin rao bán lại: ít hàng, khó ép giá.")
CHU={"op1":(HN_MKT,sec(887)),"cxl":(HN_MKT,MH_POL),"op2":((-22.7,None),(75,"Chính sách 8–9/2026: chiết khấu trả sớm 9%, hỗ trợ lãi 0% 18 tháng, vay 70%.")),
 "op3":((-17.9,None),VH_POL),"hlx":((-1.7,None),(75,"Chính sách từ 19/11/2026: chiết khấu 7,5%, vay 70–80%.")),"oly":(None,(50,"Chưa mở bán lẻ, chưa có giá giao dịch để so; chấm trung tính.")),
 "smc":(HN_MKT,sec(808)),"tch":(HN_MKT,sec(126)),"wpt":(HN_MKT,sec(53)),"gbay":(HN_MKT,sec(26)),"gard":(HN_MKT,sec(98)),"skl":(HN_MKT,sec(97)),"metro":(HN_MKT,sec(62)),"symp":(HN_MKT,sec(31)),
 "ggcl":((-16.6,None),VH_POL),"rvs":((-12.5,None),(60,"Hàng thứ cấp, giá rao đã điều chỉnh; có dư địa trả giá vừa phải.")),"vtl":((-1.4,None),(60,"Hàng thứ cấp; giá rao gần như đi ngang, ít sức ép bán.")),
 "vwc":((-13.9,None),VH_POL),"mwh":(HN_MKT,sec(102)),"lev":(HN_MKT,sec(84)),"mga":(HN_MKT,MH_POL),"mwf":(HN_MKT,sec(97)),"mls":(HN_MKT,sec(22)),"mpp":(HN_MKT,sec(40)),
 "lsb":(HN_MKT,MH_POL),"mgc":(HN_MKT,MH_POL),"imhp":((-13.2,None),(60,"Hàng thứ cấp; giá rao đã điều chỉnh.")),"vri":((5.4,None),VH_POL),
 "vmar":((-15,None),(60,"Hàng thứ cấp; giá rao đã điều chỉnh.")),"vsc":((-15.6,None),(60,"Hàng thứ cấp; giá rao đã điều chỉnh.")),
 "vdb":((-44.9,None),(70,"Nhiều căn rao bán lại, người bán chịu áp lực.")),"vhvb":((16.7,None),VH_POL),
 "vcp":(HCM_MKT,sec(213)),"vgp":(HCM_MKT,sec(787)),"vgr":(HCM_MKT,sec(94)),
 "vgpd":((14.6,None),(75,"Chính sách từ 19/11/2026: chiết khấu trả sớm 7,5%, lãi 0% 18–36 tháng (kèm khoản cộng thêm 3,5–19,5% vào giá), vay 70–80%.")),
 "vgc":((9,None),VH_POL),"mtd":(HCM_MKT,sec(98)),"mcp":(HCM_MKT,sec(72)),"lrs":(HCM_MKT,sec(46)),"lbv":(HCM_MKT,sec(52)),
 "tgc":((-8.6,"giá rao nhà phố giảm khoảng 8,6% trong 12 tháng"),(75,"Lumière Midtown (11/2026): chiết khấu thanh toán tới 15%, hỗ trợ lãi 0% giai đoạn đầu."))}
def chuky(k):
    a,b=CHU[k]
    if not a and not b: return None
    parts=[];sc=[]
    if a:
        pct,txt=a
        s=55 if pct<=-30 else 75 if pct<=-10 else 65 if pct<=-3 else 55 if pct<3 else 50 if pct<10 else 40
        if txt is None: txt=("giá rao giảm" if pct<0 else "giá rao tăng")+f" khoảng {fmt(abs(pct))}% trong 12 tháng"
        note=" (giảm rất sâu: lợi thế đàm phán lớn nhưng sức cầu yếu, chưa xác nhận đáy)" if pct<=-30 else " (đang có lợi thế đàm phán)" if pct<=-3 else " (giá đã tăng, mua đuổi giá)" if pct>=3 else ""
        parts.append(txt[0].upper()+txt[1:]+note+"."); sc.append(s)
    if b: parts.append(b[1]); sc.append(b[0])
    return [round(sum(sc)/len(sc))," ".join(parts)+" Không mặc định giá giảm là đáy."]
res={}
for k,(dev,ng,noi,lap,g,tn,flag,y,inv,seg,fee,fnote,qh) in D.items():
    if k in FEE2: fee,fnote=FEE2[k]
    ck=chuky(k)
    q={"vitri":vitri(k),"ngoai":list(NGOAI[ng]),"laptl":list(LAP[lap]),"cdt":list(CDT[dev]),"giugia":list(GIU[seg]),"cpsh":cpsh(fee,fnote),"qh":[qh[0],qh[1]],"xd":xd(dev,y)}
    if ck: q["chuky"]=ck
    q["noi"]=list(NOI[noi or ("part" if k in ("lsb","mgc","mga") else "plan")])
    if g: q["thue"]=thue(g,tn)
    r=list(RR.get(flag,RR[None]))
    if flag in (None,"metro") and y is None: r=[60,"Đang xây dựng: chưa thấy báo chí nêu rủi ro lớn về ngập, tranh chấp hay môi trường."]
    q["rr"]=r
    for key,val in (("lapnay",lapnay(y,inv,k)),("cd",cd(y,inv,noi=="mega" or k in ("lsb","mgc","mga","mls","mpp","lev"))),("kd",kd(y,inv))):
        if val: q[key]=val
    q["_small"]=1 if (noi=="compact" and MAP[k][0]<=13) else 0
    res[k]=q
SRC={"vtl":[["Lao Động: khu biệt thự Nam An Khánh lại ngập sâu","https://news.laodong.vn/xa-hoi/khu-nha-lien-ke-trieu-do-o-ha-noi-lai-ngap-sau-trong-nuoc-1587327.ldo"],["Tiền Phong: Mua nhà triệu USD vẫn loay hoay chống ngập","https://tienphong.vn/mua-nha-trieu-usd-van-loay-hoay-chong-ngap-post1877748.tpo"]],
 "vgpd":[["RFA (11/2026): Cần Giờ còn gì dưới bãi bồi","https://rfa.org/vietnamese/trong-nuoc/2026/11/28/vin-can-gio-du-an-vinhomes-vingroup/"]],
 "vhvb":[["RFA (11/2026): ĐTM Vinhomes Làng Vân","https://rfa.org/vietnamese/trong-nuoc/2026/11/09/vinhomes-lang-van-deo-hai-van-vingroup/"]],
 "vwc":[["VietnamFinance: Vinhomes Wonder City tăng tốc (cư dân từ 3/2026)","https://vietnamfinance.vn/vinhomes-wonder-city-tang-toc-cung-cu-hich-ha-tang-va-ban-le-phia-tay-ha-noi-d145147.html"]],
 "vgp":[["VTC News (1/2026): Vành đai 3 và Vinhomes Grand Park, hơn 70.000 cư dân","https://vtcnews.vn/duong-vanh-dai-3-tai-dinh-vi-vinhomes-grand-park-tren-ban-do-megacity-moi-ar1000199.html"]],
 "smc":[["Phí dịch vụ Vinhomes Smart City (trang môi giới)","https://camnangvinhomes.com/tong-hop-cac-loai-phi-dich-vu-tai-vinhomes-smart-city-hang-thang.html"]],
 "mwf":[["Ocean City: phí quản lý Masteri Waterfront","https://myoceancity.vn/help-center/masteri-waterfront-c1132.html"]],
 "vcp":[["Phí quản lý Vinhomes Central Park (trang môi giới)","https://chothuevinhomescentralpark.com/phi-quan-ly-vinhomes-central-park/"]],
 "tch":[["Phí dịch vụ Times City (trang môi giới)","https://vinhomesland.vn/phi-dich-vu-vinhomes-times-city/"]],
 "metro":[["Phí dịch vụ Vinhomes Metropolis (OneHousing)","https://onehousing.vn/blog/phi-dich-vu-chung-cu-vinhomes-metropolis-la-bao-nhieu-n17t"]],
 "gbay":[["Phí dịch vụ Vinhomes Green Bay (An Việt Land)","https://anvietland.vn/thong-tin-chi-tiet-ve-phi-dich-vu-tai-vinhomes-green-bay-me-tri/"]],
 "mtd":[["OneHousing: phí dịch vụ các dự án Masterise","https://onehousing.vn/thong-tin-va-doi-song/tham-khao-phi-dich-vu-tai-cac-du-an-masterise-homes"],["VnExpress (2014): mở bán Masteri Thảo Điền","https://vnexpress.net/mo-ban-du-an-masteri-thao-dien-3098302.html"]],
 "tthn_":[]}
GEN_SRC=[["VnEconomy: dự án Vingroup trong cuộc đua ngược dòng (giá tăng 19–22%/năm)","https://vneconomy.vn/du-an-cua-vingroup-trong-cuoc-dua-nguoc-dong.htm"],
 ["CafeF: giá thứ cấp Hà Nội giảm 8% so với cùng kỳ (CBRE Q3/2026)","https://cafef.vn/thanh-khoan-chung-cu-lao-doc-gia-thu-cap-tai-ha-noi-quay-dau-giam-188261118114059863.chn"],
 ["Tiền Phong: giá căn hộ thứ cấp Hà Nội, TP.HCM về khoảng 60 triệu/m²","https://tienphong.vn/gia-binh-quan-can-ho-thu-cap-ha-noi-tphcm-giam-ve-60-trieum2-post1898829.tpo"],
 ["VnExpress: Hà Nội áp trần giá dịch vụ chung cư 16.500 đ/m²","https://vnexpress.net/ha-noi-tiep-tuc-ap-tran-gia-dich-vu-chung-cu-16-500-dong-mot-m2-4877080.html"]]
for k,v in {"vgr":[["Thư Viện Nhà Đất: phí quản lý chung cư Vinhomes TP.HCM","https://thuviennhadat.vn/bat-dong-san/phi-quan-ly-chung-cu-vinhomes-tai-tphcm-2025-chi-tiet-nhat-17157.html"]],
 "mga":[["Phí dịch vụ chung cư Masterise tại Global Gate Cổ Loa (trang môi giới)","https://vinhomescoloadonganh.com.vn/phi-dich-vu-chung-cu-masterise"]],
 "vgpd":[["Chính sách bán hàng Green Paradise từ 19/11/2026 (trang môi giới)","https://vinhome.com.vn/news/chinh-sach-ban-hang-vinhomes-green-paradise-can-gio-thang-11-2026/"]],
 "hlx":[["Chính sách bán hàng Hạ Long Xanh 11/2026 (trang môi giới)","https://vinhomeshalongxanh.vn/chinh-sach-ban-hang-vinhomes-ha-long-xanh"]],
 "tgc":[["REB: giá và chính sách các phân khu The Global City (11/2026)","https://reb.vn/gia-ban-chinh-sach-ban-hang-cac-phan-khu-tai-the-global-city-cua-masterise-homes/"]],
 "cxl":[["Chính sách lãi suất Masterise Homes 2026 (trang môi giới)","https://masterisehomesland.vn/tin-tuc/chinh-sach-lai-suat-dac-quyen-masterise-homes-2026/"]]}.items(): SRC[k]=SRC.get(k,[])+v
SRC.pop("tthn_",None)
res=json.loads(json.dumps(res,ensure_ascii=False).replace("~","khoảng ").replace("ước tính","khoảng"))
js="/* Điểm tự chấm các tiêu chí bổ sung (phiếu 15 tiêu chí), cập nhật 2026-12-08.\n   Chấm theo thang cố định, xem UPDATE-DATA.md. Sinh bằng script, sửa tay được. */\n(function(){\nconst Q="+json.dumps(res,ensure_ascii=False,indent=0)+";\nconst S="+json.dumps(SRC,ensure_ascii=False)+";\nwindow.DXT_DATA.marketSrc=(window.DXT_DATA.marketSrc||[]).concat("+json.dumps(GEN_SRC,ensure_ascii=False)+");\nfor(const p of window.DXT_DATA.projects){ if(Q[p.id]) p.q15=Object.assign({},Q[p.id],p.q15||{}); if(S[p.id]) p.src=(p.src||[]).concat(S[p.id]); }\n})();\n"
open(out,"w",encoding="utf-8").write(js)
print(len(res), sorted(set(MAP)-set(D)), sorted(set(D)-set(MAP)))

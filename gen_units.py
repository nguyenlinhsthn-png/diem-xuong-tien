# Sinh data/projects-units.js: số liệu theo từng dòng căn của mỗi dự án (giá rao bán, giá thuê, đánh giá dòng).
# Nguồn: batdongsan.com.vn (giá rao tổng hợp 08/12/2026, xem data/raw), báo chí, bảng giá môi giới. Chạy: python tools/gen_units.py data/projects-units.js
import json, sys
out = sys.argv[1]
# Ký hiệu: p = giá rao bán (tỷ/căn), m = đơn giá rao (tr/m² đất, thấp tầng khi chưa có tổng giá), r = giá thuê rao (tr/tháng)
# ref = ghi chú khi số liệu lấy tham khảo / chưa xác thực đủ; k = đánh giá dòng (ok nên mua, warn cân nhắc, bad không ưu tiên)
def u(p=None,r=None,k=None,m=None,ref=None,rref=None):
    d={}
    if p: d["p"]=p
    if m: d["m"]=m
    if r: d["r"]=r
    if k: d["k"]=k
    if ref: d["ref"]=ref
    if rref: d["rref"]=rref
    return d
RW="giá thuê tham khảo Masteri Waterfront cùng khu (dự án có ít tin cho thuê)"
RL="giá thuê tham khảo Lumière SpringBay cùng khu, rất ít tin cho thuê"
D={
"op1":dict(sale=887,rentN=329,units={"Studio":u([1.6,1.9],[5,7.2],"ok"),"1PN":u([1.56,2.76],[4.97,7.23],"ok"),"2PN":u([2.6,4.69],[7.1,14.4],"ok"),"3PN":u([3.49,5.3],[10.3,12]),
  "Liền kề":u([19,24]),"Shophouse":u(k="warn"),"Đơn lập":u([53,105],k="bad")}),
"cxl":dict(sale=0,rentN=0,units={"1PN":u([6,9],k="ok",ref="khoảng, tính từ giá chào 120–180 tr/m² × diện tích 1PN+ phổ biến khoảng 50 m²"),
  "2PN":u([8.4,12.6],k="ok",ref="khoảng, tính từ giá chào × diện tích 2PN khoảng 70 m²"),"3PN":u([12,18],k="warn",ref="khoảng, tính từ giá chào × diện tích 3PN khoảng 100 m²")}),
"op2":dict(sale=258,rentN=43,mix=["mgc","lsb"],units={"Liền kề":u([6.2,14.1],[6.5,9],"ok"),"Shophouse":u(m=[125,150],k="ok"),"Song lập":u(m=[97,132],k="warn"),"Tứ lập":u(m=[97,132],k="warn"),"Đơn lập":u(k="bad")}),
"op3":dict(sale=157,rentN=0,units={"Liền kề":u(m=[106.7,130],k="ok"),"Song lập":u(m=[106.7,192.6],k="bad"),"Đơn lập":u(m=[106.7,192.6])}),
"hlx":dict(sale=151,rentN=0,units={"Liền kề":u([5.04,8],k="ok"),"Shophouse":u(k="warn"),"Song lập":u([11.9,26.1]),"Đơn lập":u([19,30],ref="khoảng, giá rao từ 19 tỷ")}),
"oly":dict(sale=0,rentN=0,units={"Liền kề":u([14,30],k="ok",ref="giá dự kiến của môi giới, chưa có bảng giá chính thức"),"Song lập":u([32,43],ref="giá dự kiến, chưa có bảng giá chính thức"),"Đơn lập":u([48,62],k="bad",ref="giá dự kiến, chưa có bảng giá chính thức")}),
"smc":dict(sale=808,rentN=301,units={"1PN":u([2.41,4.08],[6.5,10],"ok"),"2PN":u([2.88,5.2],[8.03,16.19],"ok"),"3PN":u([4.23,7.17],[13,15.88],"warn")}),
"tch":dict(sale=126,rentN=92,units={"1PN":u([4.48,5],[10,14]),"2PN":u([6,8.5],[14,16.8],"ok"),"3PN":u([9.2,13.35],[17,23.95],"warn")}),
"wpt":dict(sale=53,rentN=84,units={"1PN":u(r=[11.2,14.5],k="ok"),"2PN":u([5.92,7.19],[16.5,21],"ok"),"3PN":u([8.44,11.49],[23,34.85],"warn")}),
"gbay":dict(sale=26,rentN=47,units={"1PN":u([1.86,3.81],[7.5,10.65],"warn"),"2PN":u([5,7.28],[13,16.37],"ok"),"3PN":u(r=[18,19.4])}),
"gard":dict(sale=98,rentN=52,units={"1PN":u([4.44,4.98],[12,12]),"2PN":u([5.87,6.92],[13.03,16.8],"ok"),"3PN":u([7.5,11.68],[19,23.1],"warn")}),
"skl":dict(sale=97,rentN=62,units={"1PN":u([5.07,5.92],[17.38,26.5],"ok"),"2PN":u([6.6,8.87],[18,22],"warn"),"3PN":u([9.6,14.85],[25.1,34.29],"warn")}),
"metro":dict(sale=62,rentN=72,units={"1PN":u([8.93,9.44],[17.2,23.32]),"2PN":u([12.09,15.59],[22,31],"ok"),"3PN":u([18.84,26.56],[32.4,42.56],"warn")}),
"symp":dict(sale=31,rentN=56,units={"1PN":u([3.55,3.99],[8.68,10.37],"ok"),"2PN":u([5.2,10.95],[12,15],"ok"),"3PN":u([10.88,15],[20,21],"warn")}),
"ggcl":dict(sale=262,rentN=0,mix=["mga"],units={"Liền kề":u(m=[240,350],k="warn",ref="khoảng, phần đơn giá thấp của khoảng rao 240–629 tr/m² đất"),"Song lập":u(m=[300,629],k="bad"),"Đơn lập":u(m=[300,629],k="bad")}),
"rvs":dict(sale=137,rentN=0,units={"Liền kề":u(m=[298,450],k="ok"),"Song lập":u(m=[298,595],k="ok"),"Đơn lập":u(m=[298,595],k="bad")}),
"vtl":dict(sale=46,rentN=0,units={"Liền kề":u(m=[171,250],k="ok"),"Song lập":u(m=[171,250],k="ok"),"Đơn lập":u(m=[171,250],k="warn")}),
"vwc":dict(sale=113,rentN=0,units={"Liền kề":u(m=[131.5,200],k="ok"),"Song lập":u(m=[131.5,245.3],k="warn"),"Đơn lập":u(m=[131.5,245.3],k="warn")}),
"mwh":dict(sale=102,rentN=42,units={"1PN":u([2.46,5.91],[8,13.59],"warn"),"2PN":u([3.41,4.74],[10.55,15],"ok"),"3PN":u([6.34,7.74],[10.5,17.28])}),
"lev":dict(sale=84,rentN=39,units={"1PN":u([2.6,3.76],[8,11.5],"ok"),"2PN":u([4.33,7.27],[10,15],"ok"),"3PN":u([6.8,10.78],[16,23],"warn")}),
"mga":dict(sale=20,rentN=0,units={"1PN":u([3.23,5.49],k="warn"),"2PN":u(k="bad"),"3PN":u(k="bad")}),
"mwf":dict(sale=97,rentN=50,units={"1PN":u([2.33,3.55],[7,11],"ok"),"2PN":u([3.59,5.45],[10,14],"ok"),"3PN":u([4.6,9.26],[13.5,22.35],"warn")}),
"mls":dict(sale=22,rentN=1,units={"1PN":u([2.7,3.48],[7,11],"warn",rref=RW),"2PN":u([4.13,4.74],[10,14],"ok",rref=RW),"3PN":u([5.82,6.2],[13.5,22.35],rref=RW)}),
"mpp":dict(sale=40,rentN=0,units={"1PN":u([5.9,6.91],[7,11],"warn",rref=RW),"2PN":u([8.24,10.96],[10,14],"warn",rref=RW),"3PN":u([10.72,13.17],[13.5,22.35],rref=RW)}),
"lsb":dict(sale=20,rentN=3,units={"1PN":u([2.97,3.2],[5,8],"ok",rref="chỉ 3 tin cho thuê, số liệu mỏng"),"2PN":u([4.27,5.65],[7,7],"ok",rref="chỉ 3 tin cho thuê, số liệu mỏng"),"3PN":u(k="warn")}),
"mgc":dict(sale=20,rentN=0,units={"1PN":u([2.62,3.57],[5,8],"ok",rref=RL),"2PN":u([4.22,5.14],[7,7],"ok",rref=RL),"3PN":u([6.13,7.65],k="warn")}),
"imhp":dict(sale=20,rentN=0,units={"Liền kề":u(m=[118.3,201],k="ok"),"Shophouse":u(m=[118.3,201],k="ok"),"Đơn lập":u([21.15,50.8],k="bad")}),
"vri":dict(sale=47,rentN=0,units={"Liền kề":u(m=[70,164.1],k="ok"),"Song lập":u(m=[70,164.1],k="warn"),"Đơn lập":u(m=[70,164.1],k="warn")}),
"vmar":dict(sale=31,rentN=0,units={"Liền kề":u(m=[84.9,157],k="ok"),"Song lập":u([16.94,23.35],k="bad"),"Đơn lập":u(k="bad")}),
"vsc":dict(sale=31,rentN=0,units={"Liền kề":u(m=[52.1,101.8],k="ok"),"Shophouse":u(m=[52.1,101.8],k="ok"),"Song lập":u(k="bad"),"Đơn lập":u(k="bad")}),
"vdb":dict(sale=16,rentN=0,units={"Liền kề":u(m=[83.9,159.1],k="warn"),"Song lập":u(m=[83.9,159.1],k="warn"),"Đơn lập":u(m=[83.9,159.1],k="warn")}),
"vhvb":dict(sale=142,rentN=0,units={"Liền kề":u([5.1,11.1],k="warn"),"Song lập":u(k="bad"),"Đơn lập":u(k="bad")}),
"vcp":dict(sale=213,rentN=209,units={"1PN":u([5.5,7.07],[16,21.86],"ok"),"2PN":u([8,12.9],[19,28.84]),"3PN":u([11.5,23.1],[28,48.53],"warn")}),
"vgp":dict(sale=787,rentN=274,units={"1PN":u([1.57,3.32],[4.5,7.55],"ok"),"2PN":u([2.3,3.67],[5.26,11.72],"ok"),"3PN":u([3.17,6.23],[7.5,17.8],"warn")}),
"vgr":dict(sale=94,rentN=156,units={"1PN":u([8.2,11.88],[22,24],"ok"),"2PN":u([12.11,18.58],[22,30],"ok"),"3PN":u([20.63,32.16],[35,60])}),
"vgpd":dict(sale=130,rentN=0,units={"Liền kề":u(m=[105.8,180],k="warn"),"Song lập":u(m=[105.8,296.7],k="bad"),"Đơn lập":u(m=[105.8,296.7],k="bad")}),
"vgc":dict(sale=20,rentN=0,units={"Liền kề":u(m=[50,113.2],k="warn")}),
"mtd":dict(sale=98,rentN=72,units={"1PN":u([5.36,6.5],[15.4,19.52],"ok"),"2PN":u([6.5,9],[18,27.17],"ok"),"3PN":u([9.64,15.97],[28,42.84],"warn")}),
"mcp":dict(sale=72,rentN=39,units={"1PN":u([2.64,3.33],k="ok"),"2PN":u([3.9,6.13],[8,15],"ok"),"3PN":u([6.49,8.93],[17,25],"warn")}),
"lrs":dict(sale=46,rentN=80,units={"1PN":u([8.3,9.84],[24,28]),"2PN":u([10,15.46],[35,42],"ok"),"3PN":u([16,33.06],[43,58.62],"warn")}),
"lbv":dict(sale=52,rentN=44,units={"1PN":u([3.2,3.81],[10,10],rref="chỉ 1 tin cho thuê"),"2PN":u([3.8,5.42],[11,15],"ok"),"3PN":u([5.9,9.88],[25,40],"warn")}),
"tgc":dict(sale=200,rentN=20,units={"1PN":u([3,6.93],[12,15],"ok"),"2PN":u([6.42,9.41],[18,30],"ok"),"3PN":u([8.1,12.47],[28,39]),"Liền kề":u(m=[317.4,494.5],k="warn"),"Shophouse":u(m=[317.4,494.5],k="warn")}),
}
SRC={"lbv":"cho-thue-can-ho-chung-cu-lumiere-boulevard","lev":"cho-thue-can-ho-chung-cu-lumiere-evergreen","vgr":"cho-thue-can-ho-chung-cu-vinhomes-golden-river-ba-son","tgc":"cho-thue-can-ho-chung-cu-the-global-city","mcp":"cho-thue-can-ho-chung-cu-masteri-centre-point","lsb":"cho-thue-can-ho-chung-cu-lumiere-springbay"}
js=("/* Số liệu theo dòng căn (giá rao bán tỷ/căn, giá thuê rao tr/tháng, đánh giá dòng), cập nhật 2026-12-08.\n"
    "   Sinh bằng tools/gen_units.py. Giá là giá rao, không phải giá giao dịch. */\n(function(){\nconst U="+json.dumps(D,ensure_ascii=False)+
    ";\nconst S="+json.dumps({k:[["Batdongsan – cho thuê theo số phòng ngủ (08/12/2026)","https://batdongsan.com.vn/"+v]] for k,v in SRC.items()},ensure_ascii=False)+
    ";\nfor(const p of window.DXT_DATA.projects){ if(U[p.id]) p.u=U[p.id]; if(S[p.id]) p.src=(p.src||[]).concat(S[p.id]); }\n})();\n")
open(out,"w",encoding="utf-8").write(js)
print(len(D))

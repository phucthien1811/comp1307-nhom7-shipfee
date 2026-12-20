"""Bộ ca kiểm thử hệ thống mức thấp (TC01–TC64) – nguồn dữ liệu duy nhất cho sheet TestCase, RTM và script thực thi.

Mỗi ca: mã, tiêu đề, yêu cầu, ưu tiên, kỹ thuật, tiền điều kiện, dữ liệu, các bước, kết quả mong đợi (từ đặc tả),
và phần 'kt' để script thực thi gọi API rồi so sánh (status, các trường JSON mong đợi).
"""
import json

NGAY = "2026-12-20"
TC = []


def ca(ma, tieu_de, yc, uu_tien, ky_thuat, du_lieu, mong_doi, kt, tien_dk="Ứng dụng chạy, dữ liệu mẫu đã nạp", buoc=None):
    TC.append(dict(ma=ma, tieu_de=tieu_de, yc=yc, uu_tien=uu_tien, ky_thuat=ky_thuat, tien_dk=tien_dk,
                   du_lieu=du_lieu, buoc=buoc, mong_doi=mong_doi, kt=kt))


BUOC_TINH = "1. Mở http://127.0.0.1:8000 (hoặc Postman POST /api/phi/tinh)\n2. Nhập dữ liệu như cột Dữ liệu\n3. Bấm \"Tính phí\""


def tinh(**k):
    return {"khoi_luong": 0.5, "khoang_cach": 3, "hang": "DONG", "gia_tri_don": 0, "ngay": NGAY, **k}


# ---------- R01 – Khối lượng (EP + BVA, δ = 0,1 kg), d = 3 km (không phụ phí) ----------
KL = [("TC01", 0, None, "BVA biên dưới ngoài", "Cao"), ("TC02", 0.1, 15000, "BVA biên dưới + δ", "Cao"),
      ("TC03", 1.0, 15000, "BVA mốc 1 kg", "Cao"), ("TC04", 1.1, 20000, "BVA mốc 1 kg + δ", "Cao"),
      ("TC05", 3.0, 20000, "BVA mốc 3 kg", "Cao"), ("TC06", 3.1, 25000, "BVA mốc 3 kg + δ", "Cao"),
      ("TC07", 5.0, 25000, "BVA mốc 5 kg", "Cao"), ("TC08", 5.1, 30000, "BVA mốc 5 kg + δ", "Cao"),
      ("TC09", 6.1, 35000, "EP > 5 kg, phần lẻ tính tròn lên", "TB"), ("TC10", 30.0, 150000, "BVA biên trên", "Cao"),
      ("TC11", 30.1, None, "BVA biên trên + δ", "Cao"), ("TC12", -1, None, "EP số âm", "TB"),
      ("TC13", 2.55, None, "EP sai bước 0,1 kg", "TB"), ("TC14", "abc", None, "EP không phải số", "TB")]
for ma, w, phi, kt_, ut in KL:
    if phi is None:
        mong = 'HTTP 422, thông báo "Khối lượng không hợp lệ"' if w != "abc" else 'HTTP 422, thông báo "Dữ liệu không phải số"'
        ca(ma, f"Khối lượng {w} kg bị từ chối", "R01.1", ut, kt_, f"khoi_luong={w}; khoang_cach=3; hang=DONG",
           mong, {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=w), "s": 422,
                  "f": {"loi": "Khối lượng không hợp lệ" if w != "abc" else "Dữ liệu không phải số"}}, buoc=BUOC_TINH)
    else:
        yc_kl = "R01.2" if w <= 1 else "R01.3" if w <= 3 else "R01.4" if w <= 5 else "R01.5"
        ca(ma, f"Phí theo khối lượng {w} kg", yc_kl, ut, kt_, f"khoi_luong={w}; khoang_cach=3; hang=DONG",
           f"HTTP 200; phi_khoi_luong = {phi:,} đ; phi_cuoi = {phi:,} đ".replace(",", "."),
           {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=w), "s": 200, "f": {"phi_khoi_luong": phi, "phi_cuoi": phi}},
           buoc=BUOC_TINH)

# ---------- R02 – Khoảng cách (EP + BVA, δ = 0,1 km), w = 0,5 kg (15.000 đ – tách khỏi mốc 1 kg của R01) ----------
KC = [("TC15", 0, None, "BVA biên dưới ngoài", "Cao"), ("TC16", 0.1, 0, "BVA biên dưới + δ", "TB"),
      ("TC17", 5.0, 0, "BVA mốc 5 km", "Cao"), ("TC18", 5.1, 2000, "BVA mốc 5 km + δ", "Cao"),
      ("TC19", 19.9, 30000, "BVA mốc 20 km − δ", "Cao"), ("TC20", 20.0, 30000, "BVA mốc 20 km", "Cao"),
      ("TC21", 20.1, 33000, "BVA mốc 20 km + δ", "Cao"), ("TC22", 99.9, 270000, "BVA biên trên − δ", "TB"),
      ("TC23", 100, 270000, "BVA biên trên", "Cao"), ("TC24", 100.1, None, "BVA biên trên + δ", "Cao"),
      ("TC25", -3, None, "EP số âm", "TB"), ("TC26", "10km", None, "EP không phải số", "TB")]
for ma, d, pp, kt_, ut in KC:
    if pp is None:
        loi = "Ngoài phạm vi giao hàng" if d != "10km" else "Dữ liệu không phải số"
        ca(ma, f"Khoảng cách {d} km bị từ chối", "R02.1", ut, kt_, f"khoi_luong=0.5; khoang_cach={d}",
           f'HTTP 422, thông báo "{loi}"', {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoang_cach=d), "s": 422, "f": {"loi": loi}},
           buoc=BUOC_TINH)
    else:
        yc_kc = "R02.2" if d <= 5 else "R02.3" if d <= 20 else "R02.4"
        ca(ma, f"Phụ phí khoảng cách {d} km", yc_kc, ut, kt_, f"khoi_luong=0.5; khoang_cach={d}",
           f"HTTP 200; phu_phi_khoang_cach = {pp:,} đ; phi_goc = {15000 + pp:,} đ".replace(",", "."),
           {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoang_cach=d), "s": 200,
            "f": {"phu_phi_khoang_cach": pp, "phi_goc": 15000 + pp}}, buoc=BUOC_TINH)

# ---------- R03 – Hạng thành viên (EP), 2 kg / 8 km → phí gốc 26.000 đ ----------
HANG = [("TC27", "DONG", 0, 26000), ("TC28", "BAC", 1300, 25000), ("TC29", "VANG", 2600, 23000), ("TC30", "KIM_CUONG", 3900, 22000)]
for ma, h, g, cuoi in HANG:
    ca(ma, f"Giảm theo hạng {h}", "R03", "Cao", "EP (mỗi hạng một lớp)", f"khoi_luong=2; khoang_cach=8; hang={h}",
       f"HTTP 200; phi_goc = 26.000 đ; giam_hang = {g:,} đ; phi_cuoi = {cuoi:,} đ (làm tròn 1.000 đ)".replace(",", "."),
       {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=2, khoang_cach=8, hang=h), "s": 200,
        "f": {"phi_goc": 26000, "giam_hang": g, "phi_cuoi": cuoi}}, buoc=BUOC_TINH)
ca("TC31", "Hạng thành viên không hợp lệ", "R03", "TB", "EP lớp không hợp lệ", "khoi_luong=2; khoang_cach=8; hang=BACH_KIM",
   'HTTP 422, thông báo "Hạng thành viên không hợp lệ"',
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=2, khoang_cach=8, hang="BACH_KIM"), "s": 422,
    "f": {"loi": "Hạng thành viên không hợp lệ"}}, buoc="Postman POST /api/phi/tinh với hang=BACH_KIM")

# ---------- R04 – Mã giảm giá (bảng quyết định + BVA); 5 kg / 30 km → phí gốc 85.000 đ ----------
def ma_(m, **k):
    return tinh(**{"khoi_luong": 5, "khoang_cach": 30, "gia_tri_don": 250000, "ma_giam_gia": m, **k})


ca("TC32", "Mã cố định FREESHIP30 hợp lệ", "R04.6", "Cao", "Bảng QĐ R1 (đủ điều kiện)", "5 kg; 30 km; DONG; giá trị 250.000; FREESHIP30",
   "HTTP 200; phi_goc = 85.000; giam_ma = 30.000; phi_cuoi = 55.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("FREESHIP30"), "s": 200, "f": {"phi_goc": 85000, "giam_ma": 30000, "phi_cuoi": 55000}})
ca("TC33", "Mã % GIAM20 dưới trần", "R04.7", "Cao", "Bảng QĐ R2", "2 kg; 25 km (phí gốc 65.000); giá trị 200.000; GIAM20",
   "HTTP 200; giam_ma = 13.000 (20% × 65.000); phi_cuoi = 52.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=2, khoang_cach=25, gia_tri_don=200000, ma_giam_gia="GIAM20"), "s": 200,
    "f": {"phi_goc": 65000, "giam_ma": 13000, "phi_cuoi": 52000}})
ca("TC34", "Mã % GIAM20 chạm trần 20.000 đ", "R04.7", "Cao", "Bảng QĐ R3 (vượt trần mã)", "20 kg; 60 km (phí gốc 250.000); giá trị 300.000; GIAM20",
   "HTTP 200; giam_ma = 20.000 (20% = 50.000 > trần 20.000); phi_cuoi = 230.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=20, khoang_cach=60, gia_tri_don=300000, ma_giam_gia="GIAM20"), "s": 200,
    "f": {"phi_goc": 250000, "giam_ma": 20000, "phi_cuoi": 230000}})
ca("TC35", "Mã đã hết hạn HETHAN01", "R04.3", "Cao", "Bảng QĐ R4 (hết hạn)", "HETHAN01 (hạn 30/11/2026); ngày 20/12/2026",
   'HTTP 422, "Mã giảm giá đã hết hạn"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("HETHAN01"), "s": 422, "f": {"loi": "Mã giảm giá đã hết hạn"}})
ca("TC36", "Dùng mã đúng ngày hết hạn", "R04.3", "Cao", "BVA ngày (ngày = hạn)", "FREESHIP30 (hạn 31/12/2026); ngày 31/12/2026",
   "HTTP 200; giam_ma = 30.000 (mã dùng được đến hết ngày hạn)",
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("FREESHIP30", ngay="2026-12-31"), "s": 200, "f": {"giam_ma": 30000}})
ca("TC37", "Dùng mã sau hạn 1 ngày", "R04.3", "Cao", "BVA ngày (hạn + 1)", "FREESHIP30; ngày 01/01/2027",
   'HTTP 422, "Mã giảm giá đã hết hạn"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("FREESHIP30", ngay="2027-01-01"), "s": 422, "f": {"loi": "Mã giảm giá đã hết hạn"}})
ca("TC38", "Mã đã hết lượt HETLUOT1", "R04.4", "Cao", "Bảng QĐ R5 (hết lượt)", "HETLUOT1 (lượt còn 0)",
   'HTTP 422, "Mã giảm giá đã hết lượt sử dụng"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("HETLUOT1"), "s": 422, "f": {"loi": "Mã giảm giá đã hết lượt sử dụng"}})
ca("TC39", "Giá trị đơn thiếu 1 đ so với tối thiểu", "R04.5", "Cao", "BVA giá trị (199.999)", "FREESHIP30; giá trị 199.999",
   'HTTP 422, "Chưa đủ giá trị đơn tối thiểu để dùng mã"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("FREESHIP30", gia_tri_don=199999), "s": 422, "f": {"loi": "Chưa đủ giá trị đơn tối thiểu để dùng mã"}})
ca("TC40", "Giá trị đơn đúng mức tối thiểu", "R04.5", "Cao", "BVA giá trị (200.000)", "FREESHIP30; giá trị 200.000",
   "HTTP 200; giam_ma = 30.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("FREESHIP30", gia_tri_don=200000), "s": 200, "f": {"giam_ma": 30000}})
ca("TC41", "Mã chữ thường bị từ chối", "R04.1", "TB", "EP định dạng (chữ thường)", "ma_giam_gia=freeship30",
   'HTTP 422, "Mã giảm giá không đúng định dạng"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("freeship30"), "s": 422, "f": {"loi": "Mã giảm giá không đúng định dạng"}})
ca("TC42", "Mã 5 ký tự (ngắn hơn 6)", "R04.1", "TB", "BVA độ dài (5)", "ma_giam_gia=ABC12",
   'HTTP 422, "Mã giảm giá không đúng định dạng"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("ABC12"), "s": 422, "f": {"loi": "Mã giảm giá không đúng định dạng"}})
ca("TC43", "Mã 11 ký tự (dài hơn 10)", "R04.1", "TB", "BVA độ dài (11)", "ma_giam_gia=FREESHIP301",
   'HTTP 422, "Mã giảm giá không đúng định dạng"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("FREESHIP301"), "s": 422, "f": {"loi": "Mã giảm giá không đúng định dạng"}})
ca("TC44", "Mã có khoảng trắng hai đầu được cắt", "R04.1", "Thấp", "Đoán lỗi", 'ma_giam_gia="  FREESHIP30 "',
   "HTTP 200; ma_giam_gia = FREESHIP30; giam_ma = 30.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("  FREESHIP30 "), "s": 200, "f": {"ma_giam_gia": "FREESHIP30", "giam_ma": 30000}})
ca("TC45", "Mã không tồn tại", "R04.2", "TB", "EP mã không có trong hệ thống", "ma_giam_gia=KHONGCO1",
   'HTTP 422, "Mã giảm giá không tồn tại"',
   {"m": "POST", "p": "/api/phi/tinh", "b": ma_("KHONGCO1"), "s": 422, "f": {"loi": "Mã giảm giá không tồn tại"}})

# ---------- R05 – Kết hợp giảm, trần 50 %, làm tròn ----------
ca("TC46", "Vàng + FREESHIP30 vượt trần 50 %", "R05.2", "Cao", "Bảng QĐ R6 (vượt trần tổng)", "4 kg; 25 km (phí gốc 70.000); VANG; giá trị 250.000; FREESHIP30",
   "HTTP 200; giam_hang = 7.000; tong_giam = 35.000 (= 50%); phi_cuoi = 35.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=4, khoang_cach=25, hang="VANG", gia_tri_don=250000, ma_giam_gia="FREESHIP30"),
    "s": 200, "f": {"phi_goc": 70000, "giam_hang": 7000, "tong_giam": 35000, "phi_cuoi": 35000}})
ca("TC47", "Mã cố định VIP50K bị giới hạn bởi trần 50 %", "R05.2", "Cao", "Bảng QĐ R7", "2 kg; 25 km (phí gốc 65.000); giá trị 600.000; VIP50K",
   "HTTP 200; tong_giam = 32.500 (50%); phi_cuoi = 33.000 (32.500 làm tròn)",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=2, khoang_cach=25, gia_tri_don=600000, ma_giam_gia="VIP50K"),
    "s": 200, "f": {"tong_giam": 32500, "phi_cuoi": 33000}})
ca("TC48", "Giảm hạng trước rồi mới áp mã %", "R05.1", "Cao", "Bảng QĐ R8 (thứ tự áp dụng)", "2 kg; 25 km (65.000); BAC; giá trị 200.000; GIAM20",
   "HTTP 200; giam_hang = 3.250; giam_ma = 12.350 (20% × 61.750); phi_cuoi = 49.000 (49.400 làm tròn)",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=2, khoang_cach=25, hang="BAC", gia_tri_don=200000, ma_giam_gia="GIAM20"),
    "s": 200, "f": {"giam_hang": 3250, "giam_ma": 12350, "phi_cuoi": 49000}})
ca("TC49", "Làm tròn lên khi phần lẻ ≥ 500 đ", "R05.3", "TB", "BVA làm tròn (500)", "2 kg; 8 km (26.000); BAC",
   "HTTP 200; 26.000 − 1.300 = 24.700 → phi_cuoi = 25.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=2, khoang_cach=8, hang="BAC"), "s": 200, "f": {"phi_cuoi": 25000}})
ca("TC50", "Làm tròn xuống khi phần lẻ < 500 đ", "R05.3", "TB", "BVA làm tròn (< 500)", "0,5 kg; 3 km (15.000); BAC",
   "HTTP 200; 15.000 − 750 = 14.250 → phi_cuoi = 14.000",
   {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=0.5, khoang_cach=3, hang="BAC"), "s": 200, "f": {"phi_cuoi": 14000}})

# ---------- R06 – Vòng đời đơn (chuyển trạng thái), các ca chạy nối tiếp ----------
BUOC_DON = "1. Ở bảng \"Đơn giao hàng\" (hoặc Postman POST /api/don/{id}/trang-thai)\n2. Bấm nút chuyển trạng thái như cột Dữ liệu"
DON1 = {"ma_khach": "KH02", "khoi_luong": 5, "khoang_cach": 30, "gia_tri_don": 250000, "ma_giam_gia": "FREESHIP30", "ngay": NGAY}
ca("TC51", "Tạo đơn mới cho khách Bạc dùng FREESHIP30", "R06.1", "Cao", "Chuyển trạng thái (khởi tạo)",
   "KH02 (BAC); 5 kg; 30 km; giá trị 250.000; FREESHIP30", "HTTP 201; trang_thai = MOI; phi_cuoi = 51.000 (85.000 − 4.250 − 30.000 = 50.750 → 51.000)",
   {"m": "POST", "p": "/api/don", "b": DON1, "s": 201, "f": {"trang_thai": "MOI", "phi_cuoi": 51000}, "luu": "don1"},
   buoc="1. Chọn KH02, nhập dữ liệu\n2. Bấm \"Tạo đơn\"")
ca("TC52", "Tạo đơn dùng mã trừ 1 lượt", "R04.4", "Cao", "Chuyển trạng thái (tác động phụ)", "Sau TC51: GET /api/ma/FREESHIP30",
   "HTTP 200; luot_con = 99 (ban đầu 100)", {"m": "GET", "p": "/api/ma/FREESHIP30", "s": 200, "f": {"luot_con": 99}},
   tien_dk="Đã chạy TC51", buoc="Postman GET /api/ma/FREESHIP30")
ca("TC53", "Mới → Đã xác nhận", "R06.1", "Cao", "Chuyển trạng thái hợp lệ", "Đơn TC51; trang_thai=DA_XAC_NHAN",
   "HTTP 200; trang_thai = DA_XAC_NHAN", {"m": "POST", "p": "/api/don/{don1}/trang-thai", "b": {"trang_thai": "DA_XAC_NHAN"}, "s": 200,
                                          "f": {"trang_thai": "DA_XAC_NHAN"}}, tien_dk="Đơn TC51 ở MOI", buoc=BUOC_DON)
ca("TC54", "Hủy đơn ở Đã xác nhận", "R06.2", "Cao", "Chuyển trạng thái hợp lệ", "Đơn TC51; trang_thai=DA_HUY",
   "HTTP 200; trang_thai = DA_HUY", {"m": "POST", "p": "/api/don/{don1}/trang-thai", "b": {"trang_thai": "DA_HUY"}, "s": 200,
                                     "f": {"trang_thai": "DA_HUY"}}, tien_dk="Đơn TC51 ở DA_XAC_NHAN", buoc=BUOC_DON)
ca("TC55", "Hủy đơn hoàn lại 1 lượt mã", "R06.3", "Cao", "Chuyển trạng thái (tác động phụ)", "Sau TC54: GET /api/ma/FREESHIP30",
   "HTTP 200; luot_con = 100 (được hoàn)", {"m": "GET", "p": "/api/ma/FREESHIP30", "s": 200, "f": {"luot_con": 100}},
   tien_dk="Đã chạy TC54", buoc="Postman GET /api/ma/FREESHIP30")
ca("TC56", "Đơn đã hủy không chuyển tiếp được", "R06.1", "TB", "Chuyển trạng thái không hợp lệ", "Đơn TC51 (DA_HUY) → MOI",
   'HTTP 422, "Không thể chuyển từ DA_HUY sang MOI"', {"m": "POST", "p": "/api/don/{don1}/trang-thai", "b": {"trang_thai": "MOI"}, "s": 422,
                                                      "f": {"loi": "Không thể chuyển từ DA_HUY sang MOI"}}, tien_dk="Đơn TC51 ở DA_HUY", buoc=BUOC_DON)
DON2 = {"ma_khach": "KH01", "khoi_luong": 0.5, "khoang_cach": 3, "gia_tri_don": 0, "ngay": NGAY}
ca("TC57", "Hủy ngay khi đơn ở Mới", "R06.2", "Cao", "Chuyển trạng thái hợp lệ", "Tạo đơn KH01 0,5 kg / 3 km rồi DA_HUY",
   "HTTP 200; trang_thai = DA_HUY", {"m": "POST", "p": "/api/don/{don2}/trang-thai", "b": {"trang_thai": "DA_HUY"}, "s": 200,
                                     "f": {"trang_thai": "DA_HUY"}, "tao": ("don2", DON2)}, buoc=BUOC_DON)
ca("TC58", "Mới → Đã giao (bỏ qua bước) bị từ chối", "R06.1", "TB", "Chuyển trạng thái không hợp lệ", "Đơn mới KH01 → DA_GIAO",
   'HTTP 422, "Không thể chuyển từ MOI sang DA_GIAO"', {"m": "POST", "p": "/api/don/{don3}/trang-thai", "b": {"trang_thai": "DA_GIAO"}, "s": 422,
                                                       "f": {"loi": "Không thể chuyển từ MOI sang DA_GIAO"}, "tao": ("don3", DON2)}, buoc=BUOC_DON)
ca("TC59", "Đã xác nhận → Đang giao", "R06.1", "Cao", "Chuyển trạng thái hợp lệ", "Đơn TC58: DA_XAC_NHAN rồi DANG_GIAO",
   "HTTP 200; trang_thai = DANG_GIAO", {"m": "POST", "p": "/api/don/{don3}/trang-thai", "b": {"trang_thai": "DANG_GIAO"}, "s": 200,
                                        "f": {"trang_thai": "DANG_GIAO"}, "truoc": ("don3", "DA_XAC_NHAN")}, tien_dk="Đơn TC58 ở MOI", buoc=BUOC_DON)
ca("TC60", "Không được hủy khi Đang giao", "R06.2", "Cao", "Chuyển trạng thái không hợp lệ", "Đơn TC59 (DANG_GIAO) → DA_HUY",
   'HTTP 422, "Không thể chuyển từ DANG_GIAO sang DA_HUY"', {"m": "POST", "p": "/api/don/{don3}/trang-thai", "b": {"trang_thai": "DA_HUY"}, "s": 422,
                                                            "f": {"loi": "Không thể chuyển từ DANG_GIAO sang DA_HUY"}}, tien_dk="Đơn TC59 ở DANG_GIAO", buoc=BUOC_DON)
ca("TC61", "Đang giao → Đã giao", "R06.1", "Cao", "Chuyển trạng thái hợp lệ", "Đơn TC59 → DA_GIAO",
   "HTTP 200; trang_thai = DA_GIAO", {"m": "POST", "p": "/api/don/{don3}/trang-thai", "b": {"trang_thai": "DA_GIAO"}, "s": 200,
                                      "f": {"trang_thai": "DA_GIAO"}}, tien_dk="Đơn TC59 ở DANG_GIAO", buoc=BUOC_DON)
ca("TC62", "Đơn không tồn tại", "R06.1", "Thấp", "EP id không tồn tại", "POST /api/don/9999/trang-thai",
   'HTTP 404, "Không tìm thấy đơn"', {"m": "POST", "p": "/api/don/9999/trang-thai", "b": {"trang_thai": "DA_XAC_NHAN"}, "s": 404,
                                      "f": {"loi": "Không tìm thấy đơn"}}, buoc="Postman POST /api/don/9999/trang-thai")
ca("TC63", "Khách hàng không tồn tại", "R06.1", "Thấp", "EP mã khách không hợp lệ", "ma_khach=KH99",
   'HTTP 422, "Khách hàng không tồn tại"', {"m": "POST", "p": "/api/don", "b": {**DON2, "ma_khach": "KH99"}, "s": 422,
                                            "f": {"loi": "Khách hàng không tồn tại"}}, buoc="Postman POST /api/don")
ca("TC64", "Mã 1 lượt: dùng lần 2 bị từ chối", "R04.4", "TB", "Chuyển trạng thái (lượt 1 → 0)", "Tạo 2 đơn KH01 dùng MOTLUOT1",
   'Đơn 1: HTTP 201. Đơn 2: HTTP 422, "Mã giảm giá đã hết lượt sử dụng"',
   {"m": "POST", "p": "/api/don", "b": {**DON2, "ma_giam_gia": "MOTLUOT1"}, "s": 422, "f": {"loi": "Mã giảm giá đã hết lượt sử dụng"},
    "tao": ("don4", {**DON2, "ma_giam_gia": "MOTLUOT1"})}, buoc="1. Tạo đơn KH01 với MOTLUOT1\n2. Tạo thêm 1 đơn giống hệt")

# ---------- Bổ sung sau 2 phiên kiểm thử thăm dò (lỗi thật, không phải lỗi cài) ----------
for ma, v, td in [("TC65", "NaN", 'Khối lượng "NaN" không làm hệ thống lỗi 500'),
                  ("TC66", True, "Khối lượng kiểu boolean true bị từ chối"),
                  ("TC67", None, "Thiếu khối lượng (null) – thông báo tiếng Việt")]:
    ca(ma, td, "R01.1", "TB", "Kiểm thử thăm dò / đoán lỗi (NFR02)", f"khoi_luong={json.dumps(v)}; khoang_cach=3",
       'HTTP 422; {"loi": "Dữ liệu không phải số"}',
       {"m": "POST", "p": "/api/phi/tinh", "b": tinh(khoi_luong=v), "s": 422, "f": {"loi": "Dữ liệu không phải số"}},
       buoc="Postman POST /api/phi/tinh với body JSON như cột Dữ liệu")

assert len(TC) == 67 and len({t["ma"] for t in TC}) == 67

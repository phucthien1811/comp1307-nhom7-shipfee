"""Ghép các quy tắc R01–R06 thành nghiệp vụ tính phí, tạo đơn, chuyển trạng thái."""
from datetime import date, datetime

from app import db
from app.giam_gia import TY_LE_HANG, ap_dung_giam_gia, chuan_hoa_ma
from app.loi import LoiNghiepVu
from app.phi import tinh_phi_co_ban
from app.trang_thai import DA_HUY, MOI, chuyen_trang_thai


def _ngay(ngay: str | None) -> date:
    if not ngay:
        return date.today()
    try:
        return date.fromisoformat(ngay)
    except ValueError as e:
        raise LoiNghiepVu("Ngày không hợp lệ (định dạng YYYY-MM-DD)") from e


def _so_tien(x) -> int:
    try:
        v = int(x)
    except (TypeError, ValueError) as e:
        raise LoiNghiepVu("Giá trị đơn không hợp lệ") from e
    if v < 0:
        raise LoiNghiepVu("Giá trị đơn không hợp lệ")
    return v


def tinh_phi(khoi_luong, khoang_cach, hang: str, gia_tri_don=0, ma_giam_gia: str | None = None, ngay: str | None = None) -> dict:
    co_ban = tinh_phi_co_ban(khoi_luong, khoang_cach)
    if hang not in TY_LE_HANG:
        raise LoiNghiepVu("Hạng thành viên không hợp lệ")
    ma = None
    if ma_giam_gia:                                        # R04.2: mỗi đơn tối đa 1 mã
        ma_chuan = chuan_hoa_ma(ma_giam_gia)
        ma = db.lay_ma(ma_chuan)
        if ma is None:
            raise LoiNghiepVu("Mã giảm giá không tồn tại")
    giam = ap_dung_giam_gia(co_ban["phi_goc"], hang, ma, _so_tien(gia_tri_don), _ngay(ngay))
    return {**co_ban, **giam, "hang": hang, "ma_giam_gia": ma.ma if ma else None}


def tao_don(ma_khach: str, khoi_luong, khoang_cach, gia_tri_don, ma_giam_gia: str | None = None, ngay: str | None = None,
            giao_hang: dict | None = None) -> dict:
    kh = db.lay_khach(ma_khach)
    if kh is None:
        raise LoiNghiepVu("Khách hàng không tồn tại")
    kq = tinh_phi(khoi_luong, khoang_cach, kh["hang"], gia_tri_don, ma_giam_gia, ngay)
    if kq["ma_giam_gia"]:
        db.doi_luot_ma(kq["ma_giam_gia"], -1)              # R04.4: dùng mã trừ 1 lượt
    id_ = db.them_don({"ma_khach": ma_khach, "khoi_luong": str(khoi_luong), "khoang_cach": str(khoang_cach),
                       "gia_tri_don": _so_tien(gia_tri_don), "ma_giam_gia": kq["ma_giam_gia"], "phi_goc": kq["phi_goc"],
                       "tong_giam": kq["tong_giam"], "phi_cuoi": kq["phi_cuoi"], "trang_thai": MOI})
    luc = datetime.now().isoformat(timespec="seconds")
    db.ghi_lich_su(id_, MOI, luc)                         # nhật ký trạng thái cho giao diện (không đổi nghiệp vụ)
    if giao_hang:
        db.luu_giao_hang(id_, giao_hang, luc)
    return db.lay_don(id_)


def doi_trang_thai(id_: int, trang_thai: str) -> dict:
    don = db.lay_don(id_)
    if don is None:
        raise KeyError("Không tìm thấy đơn")
    moi = chuyen_trang_thai(don["trang_thai"], trang_thai)
    db.cap_nhat_trang_thai(id_, moi)
    db.ghi_lich_su(id_, moi, datetime.now().isoformat(timespec="seconds"))
    if moi == DA_HUY and don["ma_giam_gia"]:              # R06.3: hủy đơn hoàn 1 lượt mã
        db.doi_luot_ma(don["ma_giam_gia"], +1)
    return db.lay_don(id_)

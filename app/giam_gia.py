"""R03 – giảm theo hạng, R04 – mã giảm giá, R05 – kết hợp giảm."""
import re
from dataclasses import dataclass
from datetime import date

from app.loi import LoiNghiepVu

TY_LE_HANG = {"DONG": 0, "BAC": 5, "VANG": 10, "KIM_CUONG": 15}     # R03
MAU_MA = re.compile(r"^[A-Z0-9]{6,10}$")                            # R04.1


@dataclass
class MaGiamGia:
    ma: str
    loai: str            # "CO_DINH" (giảm số tiền) hoặc "PHAN_TRAM" (giảm % có trần)
    gia_tri: int         # số tiền (đ) hoặc phần trăm
    tran: int            # trần giảm (đ) cho loại PHAN_TRAM; 0 với CO_DINH
    don_toi_thieu: int   # giá trị hàng tối thiểu (đ)
    han_dung: date       # dùng được đến hết ngày này
    luot_con: int


def chuan_hoa_ma(ma: str) -> str:
    """R04.1 – bỏ khoảng trắng hai đầu; mã phải gồm 6–10 ký tự chữ IN HOA hoặc chữ số."""
    ma = (ma or "").strip()
    if not MAU_MA.fullmatch(ma):
        raise LoiNghiepVu("Mã giảm giá không đúng định dạng")
    return ma


def lam_tron_nghin(so_tien: int) -> int:
    """R05.3 – làm tròn đến 1.000 đ gần nhất (từ 500 đ trở lên làm tròn lên)."""
    return (so_tien + 500) // 1000 * 1000


def ap_dung_giam_gia(phi_goc: int, hang: str, ma: MaGiamGia | None, gia_tri_don: int, ngay: date) -> dict:
    """Hàm hộp trắng 2 – giảm theo hạng trước, rồi áp mã; tổng giảm ≤ 50% phí gốc; làm tròn 1.000 đ."""
    if hang not in TY_LE_HANG:                                          # (1)
        raise LoiNghiepVu("Hạng thành viên không hợp lệ")               # (2)
    giam_hang = phi_goc * TY_LE_HANG[hang] // 100                        # (3)
    phi_sau_hang = phi_goc - giam_hang
    giam_ma = 0
    if ma is not None:                                                  # (4)
        if ngay >= ma.han_dung:                                         # (5)  R04.3
            raise LoiNghiepVu("Mã giảm giá đã hết hạn")                 # (6)
        if ma.luot_con <= 0:                                            # (7)  R04.4
            raise LoiNghiepVu("Mã giảm giá đã hết lượt sử dụng")        # (8)
        if gia_tri_don < ma.don_toi_thieu:                              # (9)  R04.5
            raise LoiNghiepVu("Chưa đủ giá trị đơn tối thiểu để dùng mã")  # (10)
        if ma.loai == "CO_DINH":                                        # (11) R04.6
            giam_ma = min(ma.gia_tri, phi_sau_hang)                     # (12)
        else:
            giam_ma = min(phi_sau_hang * ma.gia_tri // 100, ma.tran)    # (13) R04.7
    tong_giam = giam_hang + giam_ma                                     # (14)
    if ma is not None and ma.loai == "PHAN_TRAM" and tong_giam > phi_goc // 2:  # (15) R05.2 trần 50%
        tong_giam = phi_goc // 2                                        # (16)
        giam_ma = tong_giam - giam_hang
    phi_cuoi = max(0, lam_tron_nghin(phi_goc - tong_giam))              # (17) R05.3
    return {"giam_hang": giam_hang, "giam_ma": giam_ma, "tong_giam": tong_giam, "phi_cuoi": phi_cuoi}

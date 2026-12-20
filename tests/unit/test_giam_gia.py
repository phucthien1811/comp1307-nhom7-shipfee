"""R03–R05 – bảng quyết định cho ap_dung_giam_gia và định dạng mã (R04.1)."""
from datetime import date

import pytest

from app.giam_gia import MaGiamGia, ap_dung_giam_gia, chuan_hoa_ma, lam_tron_nghin
from app.loi import LoiNghiepVu

NGAY = date(2026, 12, 20)
FREESHIP30 = MaGiamGia("FREESHIP30", "CO_DINH", 30_000, 0, 200_000, date(2026, 12, 31), 100)
GIAM20 = MaGiamGia("GIAM20", "PHAN_TRAM", 20, 20_000, 150_000, date(2026, 12, 31), 50)
VIP50K = MaGiamGia("VIP50K", "CO_DINH", 50_000, 0, 500_000, date(2026, 12, 31), 20)
HETHAN01 = MaGiamGia("HETHAN01", "CO_DINH", 10_000, 0, 0, date(2026, 11, 30), 10)
HETLUOT1 = MaGiamGia("HETLUOT1", "PHAN_TRAM", 10, 15_000, 0, date(2026, 12, 31), 0)


@pytest.mark.parametrize("ma_ca, phi_goc, hang, ma, gia_tri, ngay, phi_cuoi", [
    ("GG01 Đồng, không mã", 50_000, "DONG", None, 0, NGAY, 50_000),
    ("GG02 Bạc 5% (47.500 → 48.000)", 50_000, "BAC", None, 0, NGAY, 48_000),
    ("GG03 Vàng 10%", 50_000, "VANG", None, 0, NGAY, 45_000),
    ("GG04 Kim cương 15% (42.500 → 43.000)", 50_000, "KIM_CUONG", None, 0, NGAY, 43_000),
    ("GG05 mã cố định FREESHIP30", 70_000, "DONG", FREESHIP30, 250_000, NGAY, 40_000),
    ("GG06 BVA đúng giá trị tối thiểu 200.000", 70_000, "DONG", FREESHIP30, 200_000, NGAY, 40_000),
    ("GG07 BVA đúng ngày hết hạn (còn dùng được)", 70_000, "DONG", FREESHIP30, 250_000, date(2026, 12, 31), 40_000),
    ("GG08 mã % GIAM20 dưới trần", 60_000, "DONG", GIAM20, 200_000, NGAY, 48_000),
    ("GG09 mã % GIAM20 chạm trần 20.000", 150_000, "DONG", GIAM20, 200_000, NGAY, 130_000),
    ("GG10 trần 50% với mã cố định VIP50K", 60_000, "DONG", VIP50K, 600_000, NGAY, 30_000),
    ("GG11 Vàng + FREESHIP30 vượt trần 50%", 70_000, "VANG", FREESHIP30, 250_000, NGAY, 35_000),
    ("GG12 Bạc làm tròn xuống (14.250 → 14.000)", 15_000, "BAC", None, 0, NGAY, 14_000),
])
def test_bang_quyet_dinh_hop_le(ma_ca, phi_goc, hang, ma, gia_tri, ngay, phi_cuoi):
    assert ap_dung_giam_gia(phi_goc, hang, ma, gia_tri, ngay)["phi_cuoi"] == phi_cuoi


@pytest.mark.parametrize("ma_ca, hang, ma, gia_tri, ngay, thong_bao", [
    ("GG13 hạng không hợp lệ", "BACH_KIM", None, 0, NGAY, "Hạng thành viên không hợp lệ"),
    ("GG14 mã hết hạn", "DONG", HETHAN01, 0, NGAY, "Mã giảm giá đã hết hạn"),
    ("GG15 BVA ngày sau hạn 1 ngày", "DONG", FREESHIP30, 250_000, date(2027, 1, 1), "Mã giảm giá đã hết hạn"),
    ("GG16 mã hết lượt", "DONG", HETLUOT1, 0, NGAY, "Mã giảm giá đã hết lượt sử dụng"),
    ("GG17 BVA thiếu 1 đ so với tối thiểu", "DONG", FREESHIP30, 199_999, NGAY, "Chưa đủ giá trị đơn tối thiểu để dùng mã"),
])
def test_bang_quyet_dinh_tu_choi(ma_ca, hang, ma, gia_tri, ngay, thong_bao):
    with pytest.raises(LoiNghiepVu, match=thong_bao):
        ap_dung_giam_gia(70_000, hang, ma, gia_tri, ngay)


def test_tach_khoan_giam_khi_cham_tran():
    kq = ap_dung_giam_gia(70_000, "VANG", FREESHIP30, 250_000, NGAY)
    assert kq == {"giam_hang": 7_000, "giam_ma": 28_000, "tong_giam": 35_000, "phi_cuoi": 35_000}


@pytest.mark.parametrize("vao, ra", [("FREESHIP30", "FREESHIP30"), ("  GIAM20 ", "GIAM20"),
                                     ("ABCDEF", "ABCDEF"), ("ABCDEFGHIJ", "ABCDEFGHIJ")])
def test_ma_dung_dinh_dang(vao, ra):
    assert chuan_hoa_ma(vao) == ra


@pytest.mark.parametrize("vao", ["ABCDE", "ABCDEFGHIJK", "giam20", "GIAM-20", ""])
def test_ma_sai_dinh_dang(vao):
    with pytest.raises(LoiNghiepVu, match="Mã giảm giá không đúng định dạng"):
        chuan_hoa_ma(vao)


@pytest.mark.parametrize("vao, ra", [(14_499, 14_000), (14_500, 15_000), (0, 0)])
def test_lam_tron_nghin(vao, ra):
    assert lam_tron_nghin(vao) == ra

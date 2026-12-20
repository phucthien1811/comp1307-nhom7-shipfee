"""R06 – chuyển trạng thái đơn và hoàn lượt mã khi hủy (dùng CSDL tạm)."""
import pytest

from app.loi import LoiNghiepVu
from app.trang_thai import chuyen_trang_thai


@pytest.mark.parametrize("tu, den", [("MOI", "DA_XAC_NHAN"), ("MOI", "DA_HUY"), ("DA_XAC_NHAN", "DANG_GIAO"),
                                     ("DA_XAC_NHAN", "DA_HUY"), ("DANG_GIAO", "DA_GIAO")])
def test_chuyen_hop_le(tu, den):
    assert chuyen_trang_thai(tu, den) == den


@pytest.mark.parametrize("tu, den", [("DANG_GIAO", "DA_HUY"), ("DA_GIAO", "DA_HUY"), ("MOI", "DA_GIAO"),
                                     ("DA_HUY", "MOI"), ("MOI", "MOI")])
def test_chuyen_khong_hop_le(tu, den):
    with pytest.raises(LoiNghiepVu, match="Không thể chuyển"):
        chuyen_trang_thai(tu, den)


def test_trang_thai_la():
    with pytest.raises(LoiNghiepVu, match="Trạng thái không hợp lệ"):
        chuyen_trang_thai("MOI", "DA_THANH_TOAN")


def test_tao_don_tru_luot_huy_hoan_luot(csdl_tam):
    from app import dich_vu
    don = dich_vu.tao_don("KH01", 2, 8, 250_000, "FREESHIP30", "2026-12-20")
    assert csdl_tam.lay_ma("FREESHIP30").luot_con == 99
    dich_vu.doi_trang_thai(don["id"], "DA_HUY")
    assert csdl_tam.lay_ma("FREESHIP30").luot_con == 100


def test_ma_mot_luot_dung_xong_thi_het(csdl_tam):
    from app import dich_vu
    dich_vu.tao_don("KH01", 1, 3, 0, "MOTLUOT1", "2026-12-20")
    with pytest.raises(LoiNghiepVu, match="hết lượt"):
        dich_vu.tao_don("KH01", 1, 3, 0, "MOTLUOT1", "2026-12-20")


def test_hang_lay_theo_khach(csdl_tam):
    from app import dich_vu
    don = dich_vu.tao_don("KH03", 2, 8, 0, None, "2026-12-20")       # Vàng: 26.000 − 2.600 = 23.400 → 23.000
    assert (don["phi_goc"], don["phi_cuoi"], don["trang_thai"]) == (26_000, 23_000, "MOI")

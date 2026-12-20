"""R01, R02 – kiểm thử tham số hóa EP/BVA (δ = 0,1) cho tinh_phi_co_ban."""
import pytest

from app.loi import LoiNghiepVu
from app.phi import tinh_phi_co_ban, tinh_phi_khoi_luong, tinh_phu_phi_khoang_cach
from tests.conftest import doc_csv

KL = doc_csv("khoi_luong_bva.csv")
KC = doc_csv("khoang_cach_bva.csv")


@pytest.mark.parametrize("dong", KL, ids=[d["ma"] for d in KL])
def test_phi_khoi_luong(dong):
    if dong["mong_doi"] == "LOI":
        with pytest.raises(LoiNghiepVu):
            tinh_phi_khoi_luong(dong["khoi_luong"])
    else:
        assert tinh_phi_khoi_luong(dong["khoi_luong"]) == int(dong["mong_doi"])


@pytest.mark.parametrize("dong", KC, ids=[d["ma"] for d in KC])
def test_phu_phi_khoang_cach(dong):
    if dong["mong_doi"] == "LOI":
        with pytest.raises(LoiNghiepVu, match="Ngoài phạm vi giao hàng"):
            tinh_phu_phi_khoang_cach(dong["khoang_cach"])
    else:
        assert tinh_phu_phi_khoang_cach(dong["khoang_cach"]) == int(dong["mong_doi"])


@pytest.mark.parametrize("w, d, mong_doi", [
    (2, 8, {"phi_khoi_luong": 20_000, "phu_phi_khoang_cach": 6_000, "phi_goc": 26_000}),     # B3 đường cơ sở
    (0.5, 3, {"phi_khoi_luong": 15_000, "phu_phi_khoang_cach": 0, "phi_goc": 15_000}),       # B1
    (7.5, 25, {"phi_khoi_luong": 40_000, "phu_phi_khoang_cach": 45_000, "phi_goc": 85_000}), # B5/B8
])
def test_phi_co_ban_ket_hop(w, d, mong_doi):
    assert tinh_phi_co_ban(w, d) == mong_doi


def test_khoi_luong_sai_bao_dung_thong_bao():
    with pytest.raises(LoiNghiepVu, match="Khối lượng không hợp lệ"):
        tinh_phi_co_ban(31, 10)

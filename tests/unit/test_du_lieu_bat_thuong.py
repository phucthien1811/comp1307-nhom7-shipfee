"""Kiểm thử hồi quy cho 3 lỗi phát hiện qua kiểm thử thăm dò (NaN, true, null) – R01.1, R02.1, NFR02."""
import os

import pytest
from fastapi.testclient import TestClient

from app.loi import LoiNghiepVu
from app.phi import tinh_phi_khoi_luong, tinh_phu_phi_khoang_cach


@pytest.mark.parametrize("v", ["NaN", "nan", "Infinity", "-Infinity"])
def test_khoi_luong_khong_huu_han(v):
    with pytest.raises(LoiNghiepVu, match="Dữ liệu không phải số"):
        tinh_phi_khoi_luong(v)


def test_khoang_cach_nan():
    with pytest.raises(LoiNghiepVu, match="Dữ liệu không phải số"):
        tinh_phu_phi_khoang_cach("NaN")


@pytest.mark.parametrize("v", [True, False])
def test_khoi_luong_boolean(v):
    with pytest.raises(LoiNghiepVu, match="Dữ liệu không phải số"):
        tinh_phi_khoi_luong(v)

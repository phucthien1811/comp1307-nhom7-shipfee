"""v0.3.0 – đăng nhập và các API phục vụ giao diện mới (không thay đổi quy tắc R01–R06)."""
import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def api(csdl_tam):
    from app.main import app
    return TestClient(app)


def _dang_nhap(api, ten, mk="123456"):
    return api.post("/api/dang-nhap", json={"ten_dang_nhap": ten, "mat_khau": mk})


def test_dang_nhap_dung_tra_token_va_hang(api):
    r = _dang_nhap(api, "kh03")
    assert r.status_code == 200
    j = r.json()
    assert j["token"] and j["vai_tro"] == "KHACH" and j["ma_khach"] == "KH03" and j["hang"] == "VANG"


@pytest.mark.parametrize("ten, mk", [("kh03", "sai"), ("khongco", "123456"), ("", "")])
def test_dang_nhap_sai_tra_401_tieng_viet(api, ten, mk):
    r = _dang_nhap(api, ten, mk)
    assert r.status_code == 401
    assert r.json()["loi"] == "Sai tên đăng nhập hoặc mật khẩu"


def test_chua_dang_nhap_khong_xem_duoc_ho_so(api):
    assert api.get("/api/toi").status_code == 401
    assert api.get("/api/toi", headers={"Authorization": "Bearer abc"}).status_code == 401


def test_dat_don_cua_khach_va_loc_don_cua_toi(api):
    h3 = {"Authorization": "Bearer " + _dang_nhap(api, "kh03").json()["token"]}
    h1 = {"Authorization": "Bearer " + _dang_nhap(api, "kh01").json()["token"]}
    r = api.post("/api/don/dat", headers=h3, json={"ma_khach": "KH01", "khoi_luong": 4, "khoang_cach": 25, "gia_tri_don": 250000,
                                                  "ma_giam_gia": "FREESHIP30", "nguoi_nhan": "B", "sdt": "0901234567", "dia_chi": "HCM"})
    assert r.status_code == 201
    d = r.json()
    assert d["ma_khach"] == "KH03"            # khách chỉ đặt cho chính mình, bỏ qua ma_khach gửi lên
    assert d["phi_cuoi"] == 35000             # cùng kết quả với TC46 (R05.2)
    assert [x["id"] for x in api.get("/api/don/cua-toi", headers=h3).json()] == [d["id"]]
    assert api.get("/api/don/cua-toi", headers=h1).json() == []


def test_chi_tiet_don_co_lich_su_trang_thai(api):
    h = {"Authorization": "Bearer " + _dang_nhap(api, "kh02").json()["token"]}
    d = api.post("/api/don/dat", headers=h, json={"ma_khach": "", "khoi_luong": 1, "khoang_cach": 3}).json()
    api.post(f"/api/don/{d['id']}/trang-thai", json={"trang_thai": "DA_XAC_NHAN"})
    ct = api.get(f"/api/don/{d['id']}/chi-tiet").json()
    assert [l["trang_thai"] for l in ct["lich_su"]] == ["MOI", "DA_XAC_NHAN"]


def test_dat_don_khong_dang_nhap_bi_tu_choi(api):
    assert api.post("/api/don/dat", json={"ma_khach": "KH01", "khoi_luong": 1, "khoang_cach": 3}).status_code == 401


def test_nhan_vien_thay_moi_don(api):
    api.post("/api/don", json={"ma_khach": "KH01", "khoi_luong": 1, "khoang_cach": 3})
    h = {"Authorization": "Bearer " + _dang_nhap(api, "nhanvien").json()["token"]}
    assert len(api.get("/api/don/cua-toi", headers=h).json()) == 1

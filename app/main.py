"""REST API + giao diện web ShipFee (FastAPI)."""
import os
from pathlib import Path

from fastapi import FastAPI, Header, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, StrictFloat, StrictInt, StrictStr

from app import __version__, db, dich_vu, tai_khoan
from app.loi import LoiNghiepVu

app = FastAPI(title="ShipFee", version=__version__)
db.khoi_tao()

So = StrictFloat | StrictInt | StrictStr          # không tự đổi true/false thành 1/0


class YeuCauTinhPhi(BaseModel):
    khoi_luong: So
    khoang_cach: So
    hang: str = "DONG"
    gia_tri_don: So = 0
    ma_giam_gia: str | None = None
    ngay: str | None = None


class YeuCauTaoDon(BaseModel):
    ma_khach: str
    khoi_luong: So
    khoang_cach: So
    gia_tri_don: So = 0
    ma_giam_gia: str | None = None
    ngay: str | None = None


class YeuCauDangNhap(BaseModel):
    ten_dang_nhap: str
    mat_khau: str


class YeuCauTaoDonUI(YeuCauTaoDon):
    nguoi_nhan: str | None = None
    sdt: str | None = None
    dia_chi: str | None = None
    ghi_chu: str | None = None


class YeuCauTrangThai(BaseModel):
    trang_thai: str


@app.exception_handler(LoiNghiepVu)
async def _loi_nghiep_vu(_: Request, e: LoiNghiepVu):
    return JSONResponse(status_code=422, content={"loi": str(e)})


TRUONG_SO = {"khoi_luong", "khoang_cach", "gia_tri_don"}


@app.exception_handler(RequestValidationError)
async def _du_lieu_sai(_: Request, e: RequestValidationError):
    """NFR02 – mọi dữ liệu sai đều trả 422 với thông báo tiếng Việt ở trường "loi"."""
    loc = e.errors()[0].get("loc", ()) if e.errors() else ()
    truong = next((str(x) for x in loc if str(x) not in ("body",)), "")
    thong_bao = "Dữ liệu không phải số" if truong in TRUONG_SO else f"Thiếu hoặc sai dữ liệu: {truong or 'nội dung yêu cầu'}"
    return JSONResponse(status_code=422, content={"loi": thong_bao, "truong": truong})


@app.exception_handler(KeyError)
async def _khong_thay(_: Request, e: KeyError):
    return JSONResponse(status_code=404, content={"loi": e.args[0] if e.args else "Không tìm thấy"})


STATIC = Path(__file__).parent / "static"
if (STATIC / "ui" / "assets").is_dir():
    app.mount("/ui/assets", StaticFiles(directory=STATIC / "ui" / "assets"), name="ui-assets")


@app.get("/")
def trang_chu():
    """Giao diện mới (React + Ant Design, đã build sẵn); nếu chưa build thì dùng trang cơ bản."""
    ui = STATIC / "ui" / "index.html"
    return FileResponse(ui if ui.exists() else STATIC / "index.html")


@app.get("/co-ban")
def trang_co_ban():
    """Trang một màn hình dùng ở vòng kiểm thử v0.1.0 / v0.2.0."""
    return FileResponse(STATIC / "index.html")


def _can_dang_nhap(authorization: str | None) -> dict:
    tk = tai_khoan.tu_token((authorization or "").removeprefix("Bearer ").strip())
    if tk is None:
        raise _ChuaDangNhap()
    return tk


class _ChuaDangNhap(Exception):
    pass


@app.exception_handler(_ChuaDangNhap)
async def _loi_401(_: Request, __: _ChuaDangNhap):
    return JSONResponse(status_code=401, content={"loi": "Chưa đăng nhập hoặc phiên đã hết hạn"})


@app.post("/api/dang-nhap")
def dang_nhap(yc: YeuCauDangNhap):
    kq = tai_khoan.dang_nhap(yc.ten_dang_nhap, yc.mat_khau)
    if kq is None:
        return JSONResponse(status_code=401, content={"loi": "Sai tên đăng nhập hoặc mật khẩu"})
    return kq


@app.get("/api/toi")
def toi(authorization: str | None = Header(default=None)):
    return _can_dang_nhap(authorization)


@app.post("/api/dang-xuat")
def dang_xuat(authorization: str | None = Header(default=None)):
    tai_khoan.dang_xuat((authorization or "").removeprefix("Bearer ").strip())
    return {"trang_thai": "da_dang_xuat"}


@app.get("/api/ma")
def ds_ma():
    return db.ds_ma()


@app.get("/api/don/cua-toi")
def don_cua_toi(authorization: str | None = Header(default=None)):
    tk = _can_dang_nhap(authorization)
    ds = db.ds_don()
    return ds if tk["vai_tro"] == "NHAN_VIEN" else [d for d in ds if d["ma_khach"] == tk["ma_khach"]]


@app.post("/api/don/dat", status_code=201)
def dat_don(yc: YeuCauTaoDonUI, authorization: str | None = Header(default=None)):
    """Đặt đơn từ giao diện: khách đăng nhập chỉ đặt cho chính mình."""
    tk = _can_dang_nhap(authorization)
    ma_khach = tk["ma_khach"] or yc.ma_khach
    tt = {"nguoi_nhan": yc.nguoi_nhan, "sdt": yc.sdt, "dia_chi": yc.dia_chi, "ghi_chu": yc.ghi_chu}
    return dich_vu.tao_don(ma_khach, yc.khoi_luong, yc.khoang_cach, yc.gia_tri_don, yc.ma_giam_gia, yc.ngay, giao_hang=tt)


@app.get("/api/don/{id_}/chi-tiet")
def chi_tiet_don(id_: int):
    d = db.lay_don(id_)
    if d is None:
        raise KeyError("Không tìm thấy đơn")
    return {**d, "giao_hang": db.lay_giao_hang(id_), "lich_su": db.lay_lich_su(id_)}


@app.get("/api/health")
def suc_khoe():
    return {"trang_thai": "ok", "phien_ban": __version__}


@app.post("/api/phi/tinh")
def tinh_phi(yc: YeuCauTinhPhi):
    return dich_vu.tinh_phi(yc.khoi_luong, yc.khoang_cach, yc.hang, yc.gia_tri_don, yc.ma_giam_gia, yc.ngay)


@app.get("/api/khach")
def ds_khach():
    return db.ds_khach()


@app.get("/api/ma/{ma}")
def xem_ma(ma: str):
    m = db.lay_ma(ma)
    if m is None:
        raise KeyError("Mã giảm giá không tồn tại")
    return {**m.__dict__, "han_dung": m.han_dung.isoformat()}


@app.get("/api/don")
def ds_don():
    return db.ds_don()


@app.post("/api/don", status_code=201)
def tao_don(yc: YeuCauTaoDon):
    return dich_vu.tao_don(yc.ma_khach, yc.khoi_luong, yc.khoang_cach, yc.gia_tri_don, yc.ma_giam_gia, yc.ngay)


@app.get("/api/don/{id_}")
def xem_don(id_: int):
    d = db.lay_don(id_)
    if d is None:
        raise KeyError("Không tìm thấy đơn")
    return d


@app.post("/api/don/{id_}/trang-thai")
def doi_trang_thai(id_: int, yc: YeuCauTrangThai):
    return dich_vu.doi_trang_thai(id_, yc.trang_thai)


if os.environ.get("SHIPFEE_ENV") == "test":
    @app.post("/api/_reset")
    def dat_lai():
        """Chỉ bật trong môi trường kiểm thử: xóa dữ liệu, nạp lại dữ liệu mẫu."""
        db.khoi_tao(xoa_cu=True)
        return {"trang_thai": "da_dat_lai"}

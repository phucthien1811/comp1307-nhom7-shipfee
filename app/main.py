"""REST API + giao diện web ShipFee (FastAPI)."""
import os
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, StrictFloat, StrictInt, StrictStr

from app import __version__, db, dich_vu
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


class YeuCauTrangThai(BaseModel):
    trang_thai: str


@app.exception_handler(LoiNghiepVu)
async def _loi_nghiep_vu(_: Request, e: LoiNghiepVu):
    return JSONResponse(status_code=422, content={"loi": str(e)})


@app.exception_handler(KeyError)
async def _khong_thay(_: Request, e: KeyError):
    return JSONResponse(status_code=404, content={"loi": e.args[0] if e.args else "Không tìm thấy"})


@app.get("/")
def trang_chu():
    return FileResponse(Path(__file__).parent / "static" / "index.html")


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

"""R06 – vòng đời đơn giao hàng."""
from app.loi import LoiNghiepVu

MOI, DA_XAC_NHAN, DANG_GIAO, DA_GIAO, DA_HUY = "MOI", "DA_XAC_NHAN", "DANG_GIAO", "DA_GIAO", "DA_HUY"

CHUYEN_HOP_LE = {
    MOI: {DA_XAC_NHAN, DA_HUY},
    DA_XAC_NHAN: {DANG_GIAO, DA_HUY},
    DANG_GIAO: {DA_GIAO},
    DA_GIAO: set(),
    DA_HUY: set(),
}


def chuyen_trang_thai(hien_tai: str, moi: str) -> str:
    if hien_tai not in CHUYEN_HOP_LE or moi not in CHUYEN_HOP_LE:
        raise LoiNghiepVu("Trạng thái không hợp lệ")
    if moi not in CHUYEN_HOP_LE[hien_tai]:
        raise LoiNghiepVu(f"Không thể chuyển từ {hien_tai} sang {moi}")
    return moi

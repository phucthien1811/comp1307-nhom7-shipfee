"""Đăng nhập cho giao diện web (tài khoản demo, token lưu trong bộ nhớ)."""
import hashlib
import hmac
import secrets

from app import db

_PHIEN: dict[str, str] = {}          # token -> tên đăng nhập


def bam_mat_khau(mat_khau: str, muoi: str | None = None) -> tuple[str, str]:
    muoi = muoi or secrets.token_hex(8)
    bam = hashlib.pbkdf2_hmac("sha256", mat_khau.encode(), muoi.encode(), 100_000).hex()
    return muoi, bam


def ho_so(tk: dict) -> dict:
    kh = db.lay_khach(tk["ma_khach"]) if tk["ma_khach"] else None
    return {"ten_dang_nhap": tk["ten_dang_nhap"], "vai_tro": tk["vai_tro"], "ma_khach": tk["ma_khach"],
            "ten": tk["ten_hien_thi"], "hang": kh["hang"] if kh else None}


def dang_nhap(ten: str, mat_khau: str) -> dict | None:
    tk = db.lay_tai_khoan((ten or "").strip().lower())
    if tk is None or not hmac.compare_digest(bam_mat_khau(mat_khau or "", tk["muoi"])[1], tk["mat_khau_bam"]):
        return None
    token = secrets.token_urlsafe(24)
    _PHIEN[token] = tk["ten_dang_nhap"]
    return {"token": token, **ho_so(tk)}


def tu_token(token: str | None) -> dict | None:
    ten = _PHIEN.get(token or "")
    tk = db.lay_tai_khoan(ten) if ten else None
    return ho_so(tk) if tk else None


def dang_xuat(token: str | None) -> None:
    _PHIEN.pop(token or "", None)

"""Lưu trữ SQLite: khách hàng, mã giảm giá, đơn giao hàng (kèm dữ liệu mẫu)."""
import os
import sqlite3
from contextlib import contextmanager
from datetime import date

from app.giam_gia import MaGiamGia

KHACH_MAU = [("KH01", "Khách Đồng", "DONG"), ("KH02", "Khách Bạc", "BAC"),
             ("KH03", "Khách Vàng", "VANG"), ("KH04", "Khách Kim cương", "KIM_CUONG")]
# ma, loai, gia_tri, tran, don_toi_thieu, han_dung, luot_con
MA_MAU = [
    ("FREESHIP30", "CO_DINH", 30_000, 0, 200_000, "2026-12-31", 100),
    ("GIAM20", "PHAN_TRAM", 20, 20_000, 150_000, "2026-12-31", 50),
    ("VIP50K", "CO_DINH", 50_000, 0, 500_000, "2026-12-31", 20),
    ("HETHAN01", "CO_DINH", 10_000, 0, 0, "2026-11-30", 10),
    ("HETLUOT1", "PHAN_TRAM", 10, 15_000, 0, "2026-12-31", 0),
    ("MOTLUOT1", "CO_DINH", 10_000, 0, 0, "2026-12-31", 1),
]


def duong_dan() -> str:
    return os.environ.get("SHIPFEE_DB", "shipfee.db")


@contextmanager
def ket_noi():
    cn = sqlite3.connect(duong_dan())
    cn.row_factory = sqlite3.Row
    try:
        yield cn
        cn.commit()
    finally:
        cn.close()


def khoi_tao(xoa_cu: bool = False) -> None:
    with ket_noi() as cn:
        if xoa_cu:
            cn.executescript("DROP TABLE IF EXISTS don_hang; DROP TABLE IF EXISTS ma_giam_gia; DROP TABLE IF EXISTS khach_hang;")
        cn.executescript("""
        CREATE TABLE IF NOT EXISTS khach_hang (ma TEXT PRIMARY KEY, ten TEXT, hang TEXT);
        CREATE TABLE IF NOT EXISTS ma_giam_gia (ma TEXT PRIMARY KEY, loai TEXT, gia_tri INTEGER, tran INTEGER,
            don_toi_thieu INTEGER, han_dung TEXT, luot_con INTEGER);
        CREATE TABLE IF NOT EXISTS don_hang (id INTEGER PRIMARY KEY AUTOINCREMENT, ma_khach TEXT, khoi_luong TEXT,
            khoang_cach TEXT, gia_tri_don INTEGER, ma_giam_gia TEXT, phi_goc INTEGER, tong_giam INTEGER,
            phi_cuoi INTEGER, trang_thai TEXT);
        """)
        if cn.execute("SELECT COUNT(*) FROM khach_hang").fetchone()[0] == 0:
            cn.executemany("INSERT INTO khach_hang VALUES (?,?,?)", KHACH_MAU)
            cn.executemany("INSERT INTO ma_giam_gia VALUES (?,?,?,?,?,?,?)", MA_MAU)


def lay_khach(ma: str):
    with ket_noi() as cn:
        return cn.execute("SELECT * FROM khach_hang WHERE ma = ?", (ma,)).fetchone()


def ds_khach():
    with ket_noi() as cn:
        return [dict(r) for r in cn.execute("SELECT * FROM khach_hang ORDER BY ma")]


def lay_ma(ma: str) -> MaGiamGia | None:
    with ket_noi() as cn:
        r = cn.execute("SELECT * FROM ma_giam_gia WHERE ma = ?", (ma,)).fetchone()
    if r is None:
        return None
    return MaGiamGia(r["ma"], r["loai"], r["gia_tri"], r["tran"], r["don_toi_thieu"],
                     date.fromisoformat(r["han_dung"]), r["luot_con"])


def doi_luot_ma(ma: str, delta: int) -> None:
    with ket_noi() as cn:
        cn.execute("UPDATE ma_giam_gia SET luot_con = luot_con + ? WHERE ma = ?", (delta, ma))


def them_don(d: dict) -> int:
    with ket_noi() as cn:
        cur = cn.execute(
            "INSERT INTO don_hang (ma_khach, khoi_luong, khoang_cach, gia_tri_don, ma_giam_gia, phi_goc, tong_giam, phi_cuoi, trang_thai)"
            " VALUES (:ma_khach, :khoi_luong, :khoang_cach, :gia_tri_don, :ma_giam_gia, :phi_goc, :tong_giam, :phi_cuoi, :trang_thai)", d)
        return cur.lastrowid


def lay_don(id_: int):
    with ket_noi() as cn:
        r = cn.execute("SELECT * FROM don_hang WHERE id = ?", (id_,)).fetchone()
    return dict(r) if r else None


def ds_don():
    with ket_noi() as cn:
        return [dict(r) for r in cn.execute("SELECT * FROM don_hang ORDER BY id DESC")]


def cap_nhat_trang_thai(id_: int, trang_thai: str) -> None:
    with ket_noi() as cn:
        cn.execute("UPDATE don_hang SET trang_thai = ? WHERE id = ?", (trang_thai, id_))

"""R01 – phí theo khối lượng, R02 – phụ phí khoảng cách."""
from decimal import Decimal, ROUND_CEILING

from app.loi import LoiNghiepVu

KL_TOI_DA = Decimal("30")
KC_TOI_DA = Decimal("100")


def _so(x) -> Decimal:
    if isinstance(x, bool):                      # true/false không phải số (Issue: khối lượng true)
        raise LoiNghiepVu("Dữ liệu không phải số")
    try:
        d = Decimal(str(x))
    except Exception as e:  # chuỗi không phải số
        raise LoiNghiepVu("Dữ liệu không phải số") from e
    if not d.is_finite():                        # "NaN", "Infinity" (Issue: HTTP 500 khi nhập NaN)
        raise LoiNghiepVu("Dữ liệu không phải số")
    return d


def _lam_tron_len(x: Decimal) -> int:
    return int(x.to_integral_value(rounding=ROUND_CEILING))


def tinh_phi_khoi_luong(khoi_luong) -> int:
    w = _so(khoi_luong)
    if not (0 < w <= KL_TOI_DA) or (w * 10) % 1 != 0:      # R01.1: 0 < w ≤ 30, bước 0,1 kg
        raise LoiNghiepVu("Khối lượng không hợp lệ")
    if w <= 1:                                              # R01.2
        return 15_000
    if w <= 3:                                              # R01.3
        return 20_000
    if w <= 5:                                              # R01.4
        return 25_000
    return 25_000 + 5_000 * _lam_tron_len(w - 5)            # R01.5: phần lẻ tính tròn lên 1 kg


def tinh_phu_phi_khoang_cach(khoang_cach) -> int:
    d = _so(khoang_cach)
    if not (0 < d <= KC_TOI_DA):                            # R02.1
        raise LoiNghiepVu("Ngoài phạm vi giao hàng")
    if d <= 5:                                              # R02.2
        return 0
    if d <= 20:                                             # R02.3
        return 2_000 * _lam_tron_len(d - 5)
    return 30_000 + 3_000 * _lam_tron_len(d - 20)           # R02.4


def tinh_phi_co_ban(khoi_luong, khoang_cach) -> dict:
    """Hàm hộp trắng 1 – phí gốc = phí khối lượng + phụ phí khoảng cách."""
    phi_kl = tinh_phi_khoi_luong(khoi_luong)
    phu_phi = tinh_phu_phi_khoang_cach(khoang_cach)
    return {"phi_khoi_luong": phi_kl, "phu_phi_khoang_cach": phu_phi, "phi_goc": phi_kl + phu_phi}

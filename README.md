# ShipFee – Kiểm thử hệ thống tính phí giao hàng và khuyến mãi

[![CI](https://github.com/phucthien1811/comp1307-nhom7-shipfee/actions/workflows/ci.yml/badge.svg)](https://github.com/phucthien1811/comp1307-nhom7-shipfee/actions/workflows/ci.yml)

Tiểu luận cuối kỳ **COMP1307 – Kiểm thử phần mềm cơ bản** (A.2.6), Trường ĐH Sư phạm TP.HCM, học kỳ I 2026–2027.
Giảng viên: ThS. Lê Thanh Thoại · **Đề tài 9 – hướng B** (tự xây dựng rồi kiểm thử).

## Nhóm 7

| Họ tên | MSSV | Vai trò |
|---|---|---|
| Nguyễn Hữu Duy | 50.01.104.035 | Trưởng nhóm |
| Nguyễn Trần Phúc Thiên | 50.01.104.151 | Thành viên |
| Phạm Duy Kha | 50.01.104.068 | Thành viên |

Phân công chi tiết và tỷ lệ đóng góp: xem Phụ lục B của tiểu luận.

## Ứng dụng

ShipFee tính phí giao hàng theo **khối lượng (R01)** và **khoảng cách (R02)**, giảm theo **hạng thành viên (R03)**,
áp **mã giảm giá (R04)** với **quy tắc kết hợp và trần 50 % (R05)**, và quản lý **vòng đời đơn giao hàng (R06)**.
Đặc tả đầy đủ: [`docs/DacTaYeuCau.md`](docs/DacTaYeuCau.md).

- Python 3.12, FastAPI, SQLite; giao diện web một trang tại `/`.
- REST API: `POST /api/phi/tinh`, `POST /api/don`, `POST /api/don/{id}/trang-thai`, `GET /api/ma/{ma}`, `GET /api/khach`, `GET /api/health`.

## Cấu trúc kho

```
app/                  mã ứng dụng (phi.py – R01/R02, giam_gia.py – R03–R05, trang_thai.py – R06)
tests/unit/           79 kiểm thử đơn vị pytest (tham số hóa EP/BVA, bảng quyết định, chuyển trạng thái)
tests/api/            collection Postman 26 kịch bản API + môi trường local (chạy bằng Newman)
tests/data/           CSV dữ liệu BVA cho khối lượng và khoảng cách
tools/                64 ca kiểm thử hệ thống (ca_kiem_thu.py) + script thực thi ghi kết quả (thuc_thi.py)
docs/                 đặc tả, kế hoạch, hồ sơ Excel, báo cáo
.github/workflows/    CI: unit-tests (pytest + coverage) và api-tests (Newman) mỗi push / pull request
.github/ISSUE_TEMPLATE/  mẫu báo cáo lỗi
```

## Cài đặt và chạy (Windows / Linux / macOS)

Yêu cầu: **Python 3.12+**, **Node.js 20+** (chỉ để chạy Newman).

```bash
python -m venv .venv
.venv\Scripts\activate                  # Windows   (Linux/macOS: source .venv/bin/activate)
pip install -r requirements-dev.txt

# 1) Chạy ứng dụng – mở http://127.0.0.1:8000
uvicorn app.main:app --reload

# 2) Kiểm thử đơn vị + bao phủ nhánh (báo cáo HTML ở reports/htmlcov/index.html)
pytest --cov=app --cov-branch --cov-report=term --cov-report=html:reports/htmlcov

# 3) Kiểm thử API: chạy ứng dụng ở chế độ test (bật /api/_reset), rồi chạy Newman ở cửa sổ khác
set SHIPFEE_ENV=test                    # Linux/macOS: export SHIPFEE_ENV=test
uvicorn app.main:app --port 8000
npx newman run tests/api/shipfee.postman_collection.json -e tests/api/local.postman_environment.json

# 4) Thực thi 64 ca kiểm thử hệ thống và ghi kết quả thực tế ra JSON
python tools/thuc_thi.py v0.2 reports/thuc_thi_v0.2.json
```

Trên Windows có thể chạy tất cả bằng một lệnh: `powershell -ExecutionPolicy Bypass -File tools\chay_tat_ca.ps1`.

## Kết quả

Bản đầu tiên v0.1.0 – kết quả chạy kiểm thử và lỗi phát hiện được ghi trên tab **Actions** và **Issues**.

## Quy ước

- Báo lỗi trên **Issues** theo mẫu, gắn nhãn `bug`, `severity:*`, `priority:*`, `status:*` (tạo nhãn: `bash .github/tao-nhan.sh`).
- Commit sửa lỗi ghi `fixes #<số>`; sau khi sửa gắn `status:fixed`, kiểm thử xác nhận xong thì đóng Issue.
- Không đưa mật khẩu, khóa API, dữ liệu cá nhân lên kho; dữ liệu khách hàng trong `app/db.py` là dữ liệu giả.

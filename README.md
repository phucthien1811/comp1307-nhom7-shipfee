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
- **v0.3.0 – giao diện mới** (React 18 + Ant Design 5, mã nguồn ở `frontend/`, bản build sẵn ở `app/static/ui/`):
  đăng nhập, tổng quan, tạo đơn 3 bước có báo giá tức thì, đơn hàng của tôi (theo dõi hành trình), kho mã giảm giá,
  hạng thành viên, bảng giá; tài khoản nhân viên có trang **Điều phối đơn** để chuyển trạng thái.
  Trang một màn hình cũ (dùng ở vòng kiểm thử v0.1.0/v0.2.0) vẫn ở `/co-ban`.
- Tài khoản demo (dữ liệu giả), mật khẩu chung `123456`: `kh01` (Đồng), `kh02` (Bạc), `kh03` (Vàng), `kh04` (Kim cương), `nhanvien`.
- REST API: `POST /api/phi/tinh`, `POST /api/don`, `POST /api/don/{id}/trang-thai`, `GET /api/ma/{ma}`, `GET /api/khach`, `GET /api/health`; thêm cho giao diện: `POST /api/dang-nhap`, `GET /api/toi`, `POST /api/dang-xuat`,
  `GET /api/ma`, `GET /api/don/cua-toi`, `POST /api/don/dat`, `GET /api/don/{id}/chi-tiet` (các API cũ giữ nguyên, không cần đăng nhập).

## Cấu trúc kho

```
frontend/             mã nguồn giao diện React + Ant Design (build ra app/static/ui)
app/                  mã ứng dụng (phi.py – R01/R02, giam_gia.py – R03–R05, trang_thai.py – R06)
tests/unit/           98 kiểm thử đơn vị pytest (tham số hóa EP/BVA, bảng quyết định, chuyển trạng thái)
tests/api/            collection Postman 29 kịch bản API + môi trường local (chạy bằng Newman)
tests/data/           CSV dữ liệu BVA cho khối lượng và khoảng cách
tools/                67 ca kiểm thử hệ thống (ca_kiem_thu.py) + script thực thi ghi kết quả (thuc_thi.py)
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

# 1) Chạy ứng dụng – mở http://127.0.0.1:8000 (giao diện đã build sẵn, KHÔNG cần Node)
uvicorn app.main:app --reload

# (chỉ khi sửa giao diện) build lại frontend vào app/static/ui
cd frontend && npm install && npm run build && cd ..

# 2) Kiểm thử đơn vị + bao phủ nhánh (báo cáo HTML ở reports/htmlcov/index.html)
pytest --cov=app --cov-branch --cov-report=term --cov-report=html:reports/htmlcov

# 3) Kiểm thử API: chạy ứng dụng ở chế độ test (bật /api/_reset), rồi chạy Newman ở cửa sổ khác
set SHIPFEE_ENV=test                    # Linux/macOS: export SHIPFEE_ENV=test
uvicorn app.main:app --port 8000
npx newman run tests/api/shipfee.postman_collection.json -e tests/api/local.postman_environment.json

# 4) Thực thi 67 ca kiểm thử hệ thống và ghi kết quả thực tế ra JSON
python tools/thuc_thi.py v0.2 reports/thuc_thi_v0.2.json
```

Trên Windows có thể chạy tất cả bằng một lệnh: `powershell -ExecutionPolicy Bypass -File tools\chay_tat_ca.ps1`.

## Kết quả hiện tại (v0.2.0)

| Bộ kiểm thử | Kết quả |
|---|---|
| Kiểm thử đơn vị (pytest) | 89/89 đạt; bao phủ nhánh `phi.py` 100 %, `giam_gia.py` 100 %, `trang_thai.py` 100 % |
| Kiểm thử API (Newman) | 29 request, 64 assertion, 0 lỗi |
| Ca kiểm thử hệ thống TC01–TC67 | 67 Pass / 0 Fail |

Bản v0.3.0 chạy hồi quy ngày 21/12/2026: 98/98 kiểm thử đơn vị, 64/64 assertion API, 67/67 ca hệ thống.

Bản v0.1.0 chứa **6 lỗi cài có chủ đích** (để minh họa quy trình báo lỗi – sửa lỗi – kiểm thử hồi quy, theo mục 12
hướng dẫn tiểu luận). Ngoài ra 2 phiên kiểm thử thăm dò tìm thêm **3 lỗi thật** (NaN gây HTTP 500, nhận `true` như 1 kg,
thông báo lỗi tiếng Anh khi thiếu dữ liệu). Danh sách và kết quả trước/sau: [`docs/LoiCaiCoChuDich.md`](docs/LoiCaiCoChuDich.md) và tab Issues.

## Quy ước

- Báo lỗi trên **Issues** theo mẫu, gắn nhãn `bug`, `severity:*`, `priority:*`, `status:*` (tạo nhãn: `bash .github/tao-nhan.sh`).
- Commit sửa lỗi ghi `fixes #<số>`; sau khi sửa gắn `status:fixed`, kiểm thử xác nhận xong thì đóng Issue.
- Không đưa mật khẩu, khóa API, dữ liệu cá nhân lên kho; dữ liệu khách hàng trong `app/db.py` là dữ liệu giả.

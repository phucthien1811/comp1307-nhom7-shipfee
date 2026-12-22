# Kế hoạch kiểm thử ShipFee – Nhóm 7

> Bản cuối, tương ứng Chương 3 của tiểu luận. Bản nháp đầu tiên: [KeHoachKiemThu_Nhap.md](KeHoachKiemThu_Nhap.md).

## 3.1. Phạm vi

Bảng 3.1. Phạm vi kiểm thử

| **Trong phạm vi**                                | **Ngoài phạm vi (lý do)**                                                 |
|--------------------------------------------------|---------------------------------------------------------------------------|
| Tính phí theo khối lượng, khoảng cách (R01, R02) | Thanh toán trực tuyến: ứng dụng không có chức năng này                    |
| Giảm theo hạng thành viên (R03)                  | Kiểm thử tải, hiệu năng chuyên sâu: chỉ đo thời gian phản hồi API (NFR01) |
| Mã giảm giá và kết hợp giảm (R04, R05)           | Đa trình duyệt, di động: chỉ kiểm thử giao diện trên Chrome               |
| Vòng đời đơn giao hàng (R06)                     | Tích hợp bản đồ thật: khoảng cách nhập tay                                |
| Yêu cầu phi chức năng NFR01–NFR04                | Quét bảo mật tự động (OWASP ZAP): ngoài phạm vi học phần                  |

## 3.2. Mục tiêu đo được

- 100 % yêu cầu R01–R06 có ≥ 1 ca kiểm thử trong ma trận truy vết (RTM).

- ≥ 60 ca kiểm thử mức thấp; EP + BVA cho ≥ 2 trường; ≥ 1 bảng quyết định và ≥ 1 sơ đồ chuyển trạng thái.

- 2 hàm hộp trắng (tinh_phi_co_ban, ap_dung_giam_gia) đạt ≥ 80 % bao phủ nhánh.

- ≥ 15 kiểm thử đơn vị và ≥ 8 kịch bản API tự động chạy trong CI mỗi lần push / pull request.

- ≥ 5 báo cáo lỗi có minh chứng; ít nhất 1 lần kiểm thử xác nhận và 1 lần hồi quy trước/sau có ảnh CI đỏ/xanh.

## 3.3. Cách tiếp cận

Bảng 3.2. Cách tiếp cận kiểm thử

| **Mức kiểm thử** | **Đối tượng**                                  | **Kỹ thuật**                                                                           | **Công cụ**                           |
|------------------|------------------------------------------------|----------------------------------------------------------------------------------------|---------------------------------------|
| Đơn vị           | phi.py, giam_gia.py, trang_thai.py, dich_vu.py | EP, BVA tham số hóa từ CSV; bảng quyết định; hộp trắng (CFG, V(G), đường cơ sở, MC/DC) | pytest, coverage.py                   |
| Tích hợp / API   | 7 endpoint REST                                | EP, BVA, bảng quyết định, chuyển trạng thái; kiểm tra mã HTTP và trường JSON           | Postman, Newman                       |
| Hệ thống         | Luồng tính phí → tạo đơn → chuyển trạng thái   | 67 ca mức thấp; 2 phiên kiểm thử thăm dò có điều lệ; đoán lỗi                          | Trình duyệt, Postman, script thực thi |
| Hồi quy          | Toàn bộ bộ tự động                             | Chạy lại mỗi push / PR                                                                 | GitHub Actions                        |

Thứ tự ưu tiên theo rủi ro (mục 3.6): các ca thuộc R01, R04 và R05 được chạy trước, mỗi mốc có ít nhất 3 giá trị biên. R03 dùng phân lớp tương đương, R06 dùng chuyển trạng thái 0-switch.

## 3.4. Tiêu chí đầu vào và đầu ra

Bảng 3.3. Tiêu chí đầu vào / đầu ra

| **Tiêu chí đầu vào (kiểm thử hệ thống)**                                                        | **Tiêu chí đầu ra**                                                   |
|-------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| Đặc tả R01–R06 đã review, câu hỏi làm rõ đã có câu trả lời                                      | 100 % ca ưu tiên Cao đã chạy; ≥ 95 % tổng số ca đã chạy               |
| Bản build chạy được; API /api/health trả ok                                                     | Tỷ lệ Pass ≥ 90 % trên phiên bản phát hành                            |
| Kiểm thử đơn vị hiện có chạy được trong CI                                                      | Không còn lỗi severity critical/high đang mở                          |
| Dữ liệu mẫu: 4 khách (đủ 4 hạng), 6 mã (còn hạn, hết hạn, hết lượt, 1 lượt, % có trần, cố định) | Bao phủ nhánh ≥ 80 % cho 2 hàm hộp trắng; CI xanh ở lần chạy gần nhất |

## 3.5. Môi trường và dữ liệu kiểm thử

Ứng dụng chạy cục bộ ở chế độ kiểm thử (SHIPFEE_ENV=test). Chế độ này bật endpoint POST /api/\_reset, nhờ đó mỗi lần chạy bộ API hoặc bộ ca hệ thống đều bắt đầu từ cùng một dữ liệu. Dữ liệu mẫu được nạp trong app/db.py:

Bảng 3.4. Dữ liệu mã giảm giá mẫu

| **Mã**     | **Loại**  | **Giá trị** | **Trần** | **Đơn tối thiểu** | **Hạn dùng** | **Lượt** |
|------------|-----------|-------------|----------|-------------------|--------------|----------|
| FREESHIP30 | CO_DINH   | 30.000 đ    | –        | 200.000 đ         | 31/12/2026   | 100      |
| GIAM20     | PHAN_TRAM | 20 %        | 20.000 đ | 150.000 đ         | 31/12/2026   | 50       |
| VIP50K     | CO_DINH   | 50.000 đ    | –        | 500.000 đ         | 31/12/2026   | 20       |
| HETHAN01   | CO_DINH   | 10.000 đ    | –        | 0                 | 30/11/2026   | 10       |
| HETLUOT1   | PHAN_TRAM | 10 %        | 15.000 đ | 0                 | 31/12/2026   | 0        |
| MOTLUOT1   | CO_DINH   | 10.000 đ    | –        | 0                 | 31/12/2026   | 1        |

Bốn khách hàng mẫu KH01–KH04 lần lượt thuộc hạng Đồng, Bạc, Vàng, Kim cương. Tên khách là tên giả ("Khách Đồng"…), không có dữ liệu cá nhân thật (NFR04).

## 3.6. Phân tích rủi ro

Nhóm nhận diện 9 rủi ro (6 rủi ro sản phẩm, 3 rủi ro dự án), chấm khả năng (K) và ảnh hưởng (A) trên thang 1–5. Mức rủi ro = K × A; từ 15 trở lên là Cao, 9–14 Trung bình, dưới 9 Thấp.

Bảng 3.5. Danh sách rủi ro

| **Mã** | **Rủi ro**                                          | **Loại** | **K** | **A** | **Mức** | **Hướng xử lý**                                        |
|--------|-----------------------------------------------------|----------|-------|-------|---------|--------------------------------------------------------|
| RR1    | Tính sai phí tại mốc 1 / 3 / 5 kg                   | SP       | 4     | 4     | 16 Cao  | BVA 3 giá trị quanh mỗi mốc; hộp trắng tinh_phi_co_ban |
| RR2    | Sai thứ tự giảm hạng / mã                           | SP       | 3     | 4     | 12 TB   | Bảng quyết định R04/R05                                |
| RR3    | Tổng giảm vượt trần 50 %, phí âm                    | SP       | 3     | 5     | 15 Cao  | Ca biên trần; MC/DC điều kiện trần                     |
| RR4    | Mã hết hạn/hết lượt vẫn dùng được, hoặc hết hạn sớm | SP       | 3     | 4     | 12 TB   | BVA ngày hạn và số lượt                                |
| RR5    | Chuyển trạng thái sai, hủy không hoàn lượt          | SP       | 3     | 3     | 9 TB    | Chuyển trạng thái 0-switch + cạnh không hợp lệ         |
| RR6    | Dữ liệu sai định dạng gây lỗi 500                   | SP       | 4     | 3     | 12 TB   | EP lớp không hợp lệ; kiểm thử thăm dò                  |
| RR7    | Thời gian còn lại ngắn, trùng lịch thi              | DA       | 4     | 4     | 16 Cao  | Tự động hóa sớm; ưu tiên ca rủi ro cao                 |
| RR8    | Thành viên chưa quen FastAPI/pytest/Newman          | DA       | 3     | 3     | 9 TB    | Script chạy một lệnh, README chi tiết                  |
| RR9    | Môi trường Windows khác CI                          | DA       | 3     | 2     | 6 Thấp  | Chạy song song trên GitHub Actions                     |

![Ma trận nhiệt rủi ro](anh/ma_tran_rui_ro.png)

Hình 3.1. Ma trận nhiệt rủi ro (khả năng × ảnh hưởng)

Đối chiếu với kết quả vòng 1: cả 3 lỗi mức High rơi vào RR1 (#8, \#9) và RR3 (#13), còn ba lỗi tìm được qua thăm dò thuộc RR6. Rủi ro dự án RR9 cũng xảy ra: Python của MSYS2 và mã hóa console trên Windows làm script lỗi (mục 10.2). Trong lúc sửa script, CI trên Linux vẫn chạy được.

## 3.7. Ước lượng nỗ lực (ước lượng ba điểm)

Bảng 3.6. Ước lượng ba điểm (giờ công)

| **Công việc**                         | **a** | **m** | **b** | **E = (a+4m+b)/6** | **SD = (b−a)/6** |
|---------------------------------------|-------|-------|-------|--------------------|------------------|
| Xây dựng ứng dụng ShipFee             | 8     | 12    | 20    | 12,7               | 2,0              |
| Thiết kế 67 ca + RTM + EP/BVA/bảng QĐ | 10    | 14    | 22    | 14,7               | 2,0              |
| Tự động hóa: unit, API, CI            | 10    | 15    | 26    | 16,0               | 2,7              |
| Thực thi 2 vòng, báo lỗi, xác nhận    | 4     | 6     | 10    | 6,3                | 1,0              |
| Tiểu luận, slide, video               | 12    | 16    | 24    | 16,7               | 2,0              |
| **Tổng**                              |       |       |       | **66,3 giờ**       | **4,5**          |

Độ lệch chuẩn tổng hợp √ΣSD² ≈ 4,5 giờ, nên khoảng tin cậy khoảng 95 % cho tổng nỗ lực là 66,3 ± 9,0 giờ (57–75 giờ), tương đương 22 giờ mỗi thành viên.

## 3.8. Lịch trình

Bảng 3.7. Lịch trình thực hiện

| **Mốc**  | **Thời gian**     | **Sản phẩm**                                                                                 |
|----------|-------------------|----------------------------------------------------------------------------------------------|
| Buổi 2–4 | 10/2026 – 11/2026 | Lập nhóm, kho GitHub, mẫu báo lỗi, nhãn; phiếu đăng ký; kế hoạch nháp                        |
| Buổi 5–8 | 11/2026 – 12/2026 | Đặc tả R01–R06, câu hỏi làm rõ; thiết kế ca kiểm thử, kỹ thuật hộp đen và hộp trắng          |
| Vòng 1   | 20/12/2026        | ShipFee v0.1.0; chạy 79 unit test, 26 kịch bản API, 64 ca hệ thống; 2 phiên thăm dò; 9 Issue |
| Vòng 2   | 20/12/2026        | Sửa 9 lỗi (PR \#18), bổ sung ca hồi quy; v0.2.0: 89 unit, 29 API, 67 ca – tất cả đạt         |
| Hoàn tất | 21–23/12/2026     | Tiểu luận, slide, video, hồ sơ Excel; nộp trước 23:59 ngày 23/12/2026                        |

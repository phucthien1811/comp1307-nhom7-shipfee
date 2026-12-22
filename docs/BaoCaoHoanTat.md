# Báo cáo hoàn tất kiểm thử ShipFee – Nhóm 7

> Tương ứng Chương 9 của tiểu luận.

## 9.1. Tóm tắt

Bảng 9.1. Tóm tắt kết quả

| **Mục**          | **Nội dung**                                                                                      |
|------------------|---------------------------------------------------------------------------------------------------|
| **Đối tượng**    | ShipFee v0.1.0 → v0.2.0, kho https://github.com/phucthien1811/comp1307-nhom7-shipfee              |
| **Thời gian**    | Vòng 1 và vòng 2 ngày 20/12/2026; hoàn tất hồ sơ 21–23/12/2026                                    |
| **Đã thực hiện** | 67 ca hệ thống, 89 kiểm thử đơn vị, 29 request API (64 assertion), 2 phiên thăm dò, CI 6 lần chạy |
| **Lỗi**          | 9 lỗi (6 lỗi cài có chủ đích, 3 lỗi thật), đã sửa và đóng 9/9                                     |
| **Kết luận**     | Đạt tiêu chí đầu ra. Nhóm đề xuất phát hành v0.2.0, kèm các rủi ro còn lại ở mục 9.3              |

## 9.2. Đối chiếu tiêu chí đầu ra

Bảng 9.2. Tiêu chí đầu ra

| **Tiêu chí (mục 3.4)**                          | **Kết quả**                   | **Đạt?** |
|-------------------------------------------------|-------------------------------|----------|
| 100 % ca ưu tiên Cao đã chạy; ≥ 95 % tổng số ca | 67/67 ca đã chạy (100 %)      | Đạt      |
| Tỷ lệ Pass ≥ 90 % trên phiên bản phát hành      | 100 % trên v0.2.0             | Đạt      |
| Không còn lỗi critical/high đang mở             | 0 lỗi mở                      | Đạt      |
| Bao phủ nhánh ≥ 80 % cho 2 hàm hộp trắng        | 100 % / 100 %                 | Đạt      |
| CI xanh ở lần chạy gần nhất                     | PR \#18 và lần chạy sau merge | Đạt      |
| ≥ 60 ca; ≥ 15 unit; ≥ 8 API; ≥ 5 báo lỗi        | 67; 89; 29; 9                 | Đạt      |

## 9.3. Rủi ro còn lại và hạn chế

- Chữ số Unicode (như U+0663) được nhận như số vì Decimal chấp nhận.

- Giá trị đơn có phần lẻ (250.000,9 đ) bị cắt phần lẻ, quy tắc chưa được thống nhất.

- Một số nhánh xử lý lỗi trong dich_vu.py chưa được phủ (bao phủ 75 %).

- Chưa kiểm thử đồng thời (hai khách dùng lượt cuối của một mã cùng lúc).

- Giao diện được kiểm thử thủ công trên Chrome, chưa có kiểm thử giao diện tự động, chưa thử trình duyệt khác và di động.

- Thời gian phản hồi đo với một người dùng, không đại diện cho tải thật.

## 9.4. So sánh kế hoạch và thực tế

Nỗ lực ước lượng là 66,3 ± 9 giờ. Phần tự động hóa tốn hơn dự kiến do sự cố môi trường Windows (RR9); phần thực thi nhanh hơn vì ba bộ kiểm thử chạy bằng một lệnh. Số ca thực tế là 67, vượt mục tiêu 60, trong đó 3 ca được thêm sau thăm dò.

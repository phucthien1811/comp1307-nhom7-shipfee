# Đặc tả yêu cầu ShipFee v0.2 (Nhóm 7)

Đơn vị tiền: đồng (đ). Khối lượng: kg. Khoảng cách: km. Ngày theo lịch Việt Nam (YYYY-MM-DD).

## Yêu cầu chức năng

| Mã | Yêu cầu (kiểm chứng được) |
|---|---|
| R01.1 | Khối lượng hợp lệ khi 0 < w ≤ 30 và là bội của 0,1 kg; ngược lại từ chối với thông báo **"Khối lượng không hợp lệ"**; dữ liệu không phải số → **"Dữ liệu không phải số"**. |
| R01.2 | w ≤ 1 kg: phí khối lượng 15.000 đ. |
| R01.3 | 1 < w ≤ 3 kg: 20.000 đ. |
| R01.4 | 3 < w ≤ 5 kg: 25.000 đ. |
| R01.5 | 5 < w ≤ 30 kg: 25.000 đ + 5.000 đ cho mỗi kg vượt 5 kg; phần lẻ tính tròn lên 1 kg (5,1 kg → 30.000 đ). |
| R02.1 | Khoảng cách hợp lệ khi 0 < d ≤ 100 km; ngoài khoảng → **"Ngoài phạm vi giao hàng"**. |
| R02.2 | d ≤ 5 km: không phụ phí. |
| R02.3 | 5 < d ≤ 20 km: 2.000 đ cho mỗi km vượt 5 km (km lẻ tính tròn lên). |
| R02.4 | 20 < d ≤ 100 km: 30.000 đ + 3.000 đ cho mỗi km vượt 20 km (km lẻ tính tròn lên). |
| R03 | Giảm theo hạng thành viên trên phí gốc: Đồng 0 %, Bạc 5 %, Vàng 10 %, Kim cương 15 %; hạng khác → **"Hạng thành viên không hợp lệ"**. |
| R04.1 | Mã giảm giá gồm 6–10 ký tự chữ IN HOA hoặc chữ số, khoảng trắng hai đầu được cắt bỏ; sai → **"Mã giảm giá không đúng định dạng"**. |
| R04.2 | Mỗi đơn dùng tối đa 1 mã; mã không có trong hệ thống → **"Mã giảm giá không tồn tại"**. |
| R04.3 | Mã dùng được đến hết ngày hạn ghi trên mã; sau đó → **"Mã giảm giá đã hết hạn"**. |
| R04.4 | Mã còn lượt > 0 mới dùng được (→ **"Mã giảm giá đã hết lượt sử dụng"**); mỗi đơn tạo thành công trừ 1 lượt. |
| R04.5 | Giá trị hàng ≥ giá trị tối thiểu của mã; thiếu → **"Chưa đủ giá trị đơn tối thiểu để dùng mã"**. |
| R04.6 | Mã loại CO_DINH giảm một số tiền cố định (không vượt phí còn lại). |
| R04.7 | Mã loại PHAN_TRAM giảm x % trên phí sau khi giảm hạng, không vượt trần của mã. |
| R05.1 | Thứ tự: giảm theo hạng trước, sau đó mới áp mã. |
| R05.2 | Tổng giảm (hạng + mã) không vượt 50 % phí gốc, áp dụng cho mọi loại mã. |
| R05.3 | Phí phải trả làm tròn đến 1.000 đ gần nhất (từ 500 đ làm tròn lên) và không âm. |
| R06.1 | Trạng thái đơn: Mới → Đã xác nhận → Đang giao → Đã giao; chuyển khác → **"Không thể chuyển từ X sang Y"**. |
| R06.2 | Chỉ được hủy khi đơn ở Mới hoặc Đã xác nhận. |
| R06.3 | Hủy đơn có dùng mã thì hoàn lại 1 lượt cho mã đó (ở mọi trạng thái được phép hủy). |

## Yêu cầu phi chức năng

| Mã | Yêu cầu |
|---|---|
| NFR01 | Mỗi yêu cầu API phản hồi ≤ 500 ms trên máy kiểm thử (dữ liệu mẫu). |
| NFR02 | Dữ liệu sai không làm hệ thống lỗi 500: luôn trả HTTP 422 kèm thông báo tiếng Việt cụ thể ở trường `loi`. |
| NFR03 | Giao diện web hiển thị đầy đủ bảng tách phí (khối lượng, khoảng cách, giảm hạng, giảm mã, phí phải trả). |
| NFR04 | Không lưu dữ liệu cá nhân thật; dữ liệu mẫu là dữ liệu giả. |

## Câu hỏi làm rõ (kiểm thử tĩnh) và thống nhất của nhóm

| # | Câu hỏi | Thống nhất |
|---|---|---|
| 1 | Làm tròn phí cuối lên hay xuống 1.000 đ? | Làm tròn gần nhất, từ 500 đ trở lên làm tròn lên (R05.3). |
| 2 | Đúng 5,0 km có tính phụ phí không? | Không (R02.2 dùng "≤ 5"). |
| 3 | Mã hết hạn lúc nào? | Dùng được đến hết ngày ghi trên mã (R04.3). |
| 4 | Mã có phân biệt hoa/thường, có cắt khoảng trắng? | Phân biệt: chỉ nhận chữ IN HOA; có cắt khoảng trắng hai đầu (R04.1). |
| 5 | Hủy khi "Đang giao" được không? | Không (R06.2). |
| 6 | Trần 50 % chỉ áp với mã % hay mọi loại mã? | Mọi loại mã (R05.2). |
| 7 | Hủy ở "Đã xác nhận" có hoàn lượt mã không? | Có, ở mọi trạng thái được phép hủy (R06.3). |
| 8 | Giá trị đơn nhập số lẻ (250.000,9 đ) xử lý thế nào? (phát sinh từ phiên thăm dò 2) | Chưa thống nhất; bản hiện tại cắt phần lẻ, ghi vào rủi ro còn lại. |

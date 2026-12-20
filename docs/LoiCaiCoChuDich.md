# Lỗi cài có chủ đích ở ShipFee v0.1.0

Theo mục 12 hướng dẫn tiểu luận ("có thể cài lỗi có chủ đích vào phần mã nhóm tự viết để minh họa kiểm thử hồi quy – ghi rõ
trong báo cáo"), bản **v0.1.0** được cố ý để 6 lỗi điển hình của bài toán tính phí. Các bộ kiểm thử (đơn vị, API, 64 ca hệ thống)
được thiết kế **từ đặc tả** trước khi chạy, sau đó chạy trên v0.1.0 để phát hiện; mỗi lỗi được báo trên Issue, sửa ở v0.2.0
bằng commit `fixes #n`, rồi kiểm thử xác nhận và chạy lại toàn bộ bộ hồi quy.

| Issue | Mã | Vị trí | Thay đổi so với đặc tả | Phát hiện bởi |
|---|---|---|---|---|
| #1 | SD1 | `app/phi.py` | `w <= 1` viết thành `w < 1` → 1,0 kg tính 20.000 đ (R01.2) | TC03, KL04, API03 |
| #2 | SD2 | `app/phi.py` | phần kg lẻ trên 5 kg bị bỏ (`int` thay vì tròn lên) (R01.5) | TC08, TC09, KL11, KL13, KL14, API04 |
| #3 | SD3 | `app/phi.py` | `d <= 100` viết thành `d < 100` → 100 km bị từ chối (R02.1) | TC23, KC10, API05 |
| #4 | SD4 | `app/giam_gia.py` | `ngay > han` viết thành `ngay >= han` → mã hết hạn sớm 1 ngày (R04.3) | TC36, GG07, API12 |
| #5 | SD5 | `app/giam_gia.py` | trần 50 % chỉ áp cho mã PHAN_TRAM (R05.2) | TC46, TC47, GG10, GG11, API14 |
| #6 | SD6 | `app/dich_vu.py` | chỉ hoàn lượt mã khi hủy ở trạng thái Mới (R06.3) | TC55, API19 (kiểm thử đơn vị **bỏ sót**) |

## Lỗi thật phát hiện qua kiểm thử thăm dò (không cài)

| Issue | Mã | Hiện tượng | Ca hồi quy bổ sung |
|---|---|---|---|
| #7 | EX1 | Khối lượng/khoảng cách `"NaN"` → HTTP 500 (vi phạm NFR02) | TC65, API26, test_du_lieu_bat_thuong |
| #8 | EX2 | Khối lượng `true` được nhận như 1 kg (vi phạm R01.1) | TC66, API27 |
| #9 | EX3 | Thiếu khối lượng (`null`) → thông báo tiếng Anh `{"detail": …}` (vi phạm NFR02) | TC67, API28 |

## Kết quả chạy thật

| Phiên bản | pytest | Newman | Ca hệ thống |
|---|---|---|---|
| v0.1.0 (vòng 1, bộ ban đầu) | 69 đạt / 10 lỗi (79) | 58 assertion, 9 lỗi | TC01–TC64: 56 Pass / 8 Fail |
| v0.1.0 (sau thăm dò, bộ bổ sung) | – | 64 assertion, 14 lỗi | TC01–TC67: 56 Pass / 11 Fail |
| v0.2.0 | 89 / 89 | 64 assertion, 0 lỗi | TC01–TC67: 67 Pass |

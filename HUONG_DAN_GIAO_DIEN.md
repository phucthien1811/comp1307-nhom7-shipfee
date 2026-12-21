# Cập nhật giao diện ShipFee v0.3.0 (React + Ant Design)

## Chạy thử (không cần Node.js)
```
.venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload
```
Mở http://127.0.0.1:8000 → bấm một tài khoản demo (mật khẩu 123456) → Đăng nhập.
Muốn dữ liệu sạch trước khi quay video: tắt uvicorn, xóa file `shipfee.db`, chạy lại.

## Đưa lên GitHub – Duy push (nhánh riêng + Pull request)

**Bước 0 (Thiên làm 1 lần):** repo → Settings → Collaborators → Add people → nhập GitHub của Duy → Duy mở email bấm Accept.

**Duy làm trên máy mình:**
```
git clone https://github.com/phucthien1811/comp1307-nhom7-shipfee.git
cd comp1307-nhom7-shipfee
git config user.name "Nguyen Huu Duy"
git config user.email "<email GitHub của Duy>"
git checkout -b giao-dien
```
Giải nén gói zip, **chép đè toàn bộ nội dung vào thư mục `comp1307-nhom7-shipfee`** (giữ nguyên thư mục `.git` của kho, không chép `.git` từ nơi khác). Rồi:
```
git add -A
git commit -m "Giao dien v0.3.0: dang nhap, hang thanh vien, cac trang tach rieng (React + Ant Design)"
git push -u origin giao-dien
```
Lên GitHub → **Compare & pull request** → tạo PR → chờ 2 check CI xanh (98 unit test, 64 assertion Newman) → **Merge pull request**.
Nếu `git push` hỏi đăng nhập: chọn đăng nhập bằng trình duyệt (Git Credential Manager) bằng tài khoản GitHub của Duy.

## Gợi ý kịch bản quay demo (≈ 2 phút)
1. Trang đăng nhập → đăng nhập `kh03` (hạng Vàng).
2. Tổng quan: thẻ hạng Vàng, số liệu đơn.
3. Tạo đơn: người nhận → kiện 4 kg, 25 km, 250.000 đ → chọn FREESHIP30: báo giá hiện "chạm trần 50 %", phí 35.000 đ → Đặt đơn.
4. Thử nhập 30,1 kg hoặc 100,1 km để thấy báo lỗi tiếng Việt ở khung Báo giá.
5. Kho mã giảm giá: mã hết hạn / hết lượt bị làm mờ. Hạng thành viên: 4 hạng.
6. Đăng xuất → đăng nhập `nhanvien` → Điều phối đơn → Xử lý → Đã xác nhận → Đang giao → Đã giao (hành trình hiện từng mốc).
7. Đăng nhập lại `kh03`, tạo đơn có mã rồi Hủy → vào Kho mã thấy lượt được hoàn lại (R06.3).

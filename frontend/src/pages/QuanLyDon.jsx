import { Typography } from "antd";
import { BangDon } from "./DonCuaToi";

export default function QuanLyDon() {
  return (
    <>
      <Typography.Title level={3} style={{ marginBottom: 4 }}>Điều phối đơn</Typography.Title>
      <Typography.Paragraph type="secondary">Xác nhận đơn mới, giao cho shipper và cập nhật kết quả giao. Chỉ hủy được khi đơn chưa giao.</Typography.Paragraph>
      <BangDon laNhanVien />
    </>
  );
}

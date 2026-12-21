import { useEffect, useState } from "react";
import { Alert, Card, Col, InputNumber, Row, Space, Statistic, Table, Typography } from "antd";
import { goi, vnd } from "../api";

export default function BangGia() {
  const [w, setW] = useState(2);
  const [d, setD] = useState(8);
  const [kq, setKq] = useState(null);
  const [loi, setLoi] = useState(null);
  const tinh = (a, b) => goi("/api/phi/tinh", { method: "POST", body: { khoi_luong: a, khoang_cach: b } })
    .then((k) => { setKq(k); setLoi(null); }).catch((e) => { setKq(null); setLoi(e.message); });
  useEffect(() => { tinh(2, 8); }, []); // eslint-disable-line
  return (
    <>
      <Typography.Title level={3}>Bảng giá giao hàng</Typography.Title>
      <Row gutter={20}>
        <Col xs={24} md={12}>
          <Card title="Phí theo khối lượng">
            <Table size="middle" pagination={false} rowKey="a" dataSource={[
              { a: "Đến 1 kg", b: "15.000 đ" }, { a: "Trên 1 kg đến 3 kg", b: "20.000 đ" }, { a: "Trên 3 kg đến 5 kg", b: "25.000 đ" },
              { a: "Trên 5 kg đến 30 kg", b: "25.000 đ + 5.000 đ / kg vượt (lẻ tính tròn lên)" }]}
              columns={[{ title: "Khối lượng", dataIndex: "a" }, { title: "Phí", dataIndex: "b" }]} />
          </Card>
        </Col>
        <Col xs={24} md={12}>
          <Card title="Phụ phí khoảng cách">
            <Table size="middle" pagination={false} rowKey="a" dataSource={[
              { a: "Đến 5 km", b: "Miễn phụ phí" }, { a: "Trên 5 km đến 20 km", b: "2.000 đ / km vượt 5 km" },
              { a: "Trên 20 km đến 100 km", b: "30.000 đ + 3.000 đ / km vượt 20 km" }, { a: "Trên 100 km", b: "Ngoài phạm vi giao" }]}
              columns={[{ title: "Khoảng cách", dataIndex: "a" }, { title: "Phụ phí", dataIndex: "b" }]} />
          </Card>
        </Col>
      </Row>
      <Card title="Tính nhanh phí gốc" style={{ marginTop: 20 }}>
        <Space size={24} wrap align="end">
          <div>Khối lượng<br /><InputNumber value={w} step={0.1} addonAfter="kg" onChange={(x) => { setW(x); tinh(x, d); }} data-testid="tinh-nhanh-kl" /></div>
          <div>Khoảng cách<br /><InputNumber value={d} step={0.5} addonAfter="km" onChange={(x) => { setD(x); tinh(w, x); }} data-testid="tinh-nhanh-kc" /></div>
          {kq && <Statistic title="Phí gốc" value={vnd(kq.phi_goc)} valueStyle={{ color: "#F26522" }} />}
          {kq && <Typography.Text type="secondary">= {vnd(kq.phi_khoi_luong)} + {vnd(kq.phu_phi_khoang_cach)}</Typography.Text>}
          {loi && <Alert type="error" showIcon message={loi} />}
          {!kq && !loi && <a onClick={() => tinh(w, d)}>Tính</a>}
        </Space>
      </Card>
    </>
  );
}

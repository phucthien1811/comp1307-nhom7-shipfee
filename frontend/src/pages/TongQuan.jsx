import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { Button, Card, Col, Empty, List, Row, Space, Statistic, Tag, Typography } from "antd";
import { CarOutlined, CheckCircleOutlined, CrownOutlined, GiftOutlined, PlusOutlined, WalletOutlined } from "@ant-design/icons";
import { useAuth } from "../auth";
import { HANG, TRANG_THAI, goi, maDon, vnd } from "../api";
import ChiTietDon from "../ChiTietDon";

export default function TongQuan() {
  const { nguoiDung } = useAuth();
  const nav = useNavigate();
  const [don, setDon] = useState([]);
  const [chon, setChon] = useState(null);
  const tai = () => goi("/api/don/cua-toi").then(setDon).catch(() => setDon([]));
  useEffect(() => { tai(); }, []);
  const nv = nguoiDung.vai_tro === "NHAN_VIEN";
  const hang = HANG[nguoiDung.hang];
  const dem = (t) => don.filter((d) => d.trang_thai === t).length;
  const dangChay = don.filter((d) => ["MOI", "DA_XAC_NHAN", "DANG_GIAO"].includes(d.trang_thai)).length;
  const tongTra = don.filter((d) => d.trang_thai !== "DA_HUY").reduce((s, d) => s + d.phi_cuoi, 0);
  const tongTiet = don.filter((d) => d.trang_thai !== "DA_HUY").reduce((s, d) => s + d.tong_giam, 0);

  return (
    <Space direction="vertical" size={20} style={{ width: "100%" }}>
      <Row gutter={20} align="stretch">
        <Col xs={24} md={14}>
          <Card style={{ height: "100%" }}>
            <Typography.Text type="secondary">Xin chào,</Typography.Text>
            <Typography.Title level={2} style={{ margin: "4px 0 12px" }}>{nguoiDung.ten} 👋</Typography.Title>
            <Typography.Paragraph type="secondary" style={{ fontSize: 15 }}>
              {nv ? "Hôm nay có " + dem("MOI") + " đơn đang chờ xác nhận. Vào trang Điều phối đơn để xử lý."
                : "Gửi hàng ngay hôm nay — báo giá tức thì, ưu đãi hạng " + hang.ten + " được trừ tự động."}
            </Typography.Paragraph>
            <Space>
              <Button type="primary" size="large" icon={<PlusOutlined />} onClick={() => nav("/tao-don")} data-testid="nut-tao-don">Tạo đơn giao</Button>
              {nv ? <Button size="large" onClick={() => nav("/quan-ly")}>Điều phối đơn</Button>
                : <Button size="large" icon={<GiftOutlined />} onClick={() => nav("/ma-giam-gia")}>Kho mã giảm giá</Button>}
            </Space>
          </Card>
        </Col>
        <Col xs={24} md={10}>
          {nv ? (
            <div className="the-hang" style={{ background: "linear-gradient(135deg,#1F3A68,#14213D)", height: "100%" }}>
              <Typography.Text style={{ color: "rgba(255,255,255,.75)" }}>Vai trò</Typography.Text>
              <Typography.Title level={3} style={{ color: "#fff", margin: "4px 0 16px" }}>Nhân viên điều phối</Typography.Title>
              <Typography.Text style={{ color: "#fff" }}>Xác nhận đơn, giao cho shipper và cập nhật trạng thái giao hàng.</Typography.Text>
            </div>
          ) : (
            <div className="the-hang" style={{ background: hang.nen, height: "100%", cursor: "pointer" }} onClick={() => nav("/hang-thanh-vien")} data-testid="the-hang">
              <Space><CrownOutlined style={{ fontSize: 20 }} /><Typography.Text style={{ color: "#fff" }}>Thành viên ShipFee</Typography.Text></Space>
              <Typography.Title level={2} style={{ color: "#fff", margin: "8px 0 4px" }}>Hạng {hang.ten}</Typography.Title>
              <Typography.Text style={{ color: "#fff", fontSize: 16 }}>Giảm {hang.giam} % mọi đơn giao</Typography.Text>
              <div style={{ marginTop: 16, color: "rgba(255,255,255,.85)" }}>{nguoiDung.ma_khach} · {nguoiDung.ten_dang_nhap}</div>
            </div>
          )}
        </Col>
      </Row>
      <Row gutter={20}>
        {[[nv ? "Tổng số đơn" : "Đơn đã tạo", don.length, <CarOutlined key="1" />, "#F26522"],
          ["Đang xử lý", dangChay, <CarOutlined key="2" />, "#1677FF"],
          ["Đã giao", dem("DA_GIAO"), <CheckCircleOutlined key="3" />, "#389E0D"],
          [nv ? "Doanh thu phí" : "Tiết kiệm được", vnd(nv ? tongTra : tongTiet), <WalletOutlined key="4" />, "#722ED1"]].map(([t, v, ic, m]) => (
          <Col xs={12} md={6} key={t}><Card><Statistic title={t} value={v} prefix={<span style={{ color: m }}>{ic}</span>} /></Card></Col>
        ))}
      </Row>
      <Card title="Đơn gần đây" extra={<Button type="link" onClick={() => nav(nv ? "/quan-ly" : "/don-hang")}>Xem tất cả</Button>}>
        {don.length === 0 ? <Empty description="Chưa có đơn nào" /> : (
          <List dataSource={don.slice(0, 5)} renderItem={(d) => (
            <List.Item style={{ cursor: "pointer" }} onClick={() => setChon(d.id)} extra={<Typography.Text strong>{vnd(d.phi_cuoi)}</Typography.Text>}>
              <List.Item.Meta avatar={<CarOutlined style={{ fontSize: 22, color: "#F26522" }} />}
                title={<Space>{maDon(d.id)}<Tag color={TRANG_THAI[d.trang_thai].mau}>{TRANG_THAI[d.trang_thai].ten}</Tag></Space>}
                description={`${d.khoi_luong} kg · ${d.khoang_cach} km${d.ma_giam_gia ? " · mã " + d.ma_giam_gia : ""}${nv ? " · " + d.ma_khach : ""}`} />
            </List.Item>
          )} />
        )}
      </Card>
      <ChiTietDon id={chon} mo={!!chon} dong={() => setChon(null)} laNhanVien={nv} sauKhiDoi={tai} />
    </Space>
  );
}

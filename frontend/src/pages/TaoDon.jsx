import { useEffect, useMemo, useRef, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Alert, App, Button, Card, Col, Divider, Form, Input, InputNumber, Result, Row, Select, Space, Steps, Tag, Typography } from "antd";
import { EnvironmentOutlined, GiftOutlined, InboxOutlined, UserOutlined } from "@ant-design/icons";
import { useAuth } from "../auth";
import { HANG, goi, maDon, vnd } from "../api";

const DONG = ({ nhan, gt, dam, xanh }) => (
  <div style={{ display: "flex", justifyContent: "space-between", padding: "7px 0", fontSize: dam ? 18 : 14 }}>
    <span style={{ color: dam ? undefined : "#5B6576", fontWeight: dam ? 700 : 400 }}>{nhan}</span>
    <span style={{ fontWeight: dam ? 700 : 500, color: dam ? "#F26522" : xanh ? "#389E0D" : undefined }}>{gt}</span>
  </div>
);

export default function TaoDon() {
  const { nguoiDung } = useAuth();
  const { message } = App.useApp();
  const nav = useNavigate();
  const [qs] = useSearchParams();
  const [form] = Form.useForm();
  const [buoc, setBuoc] = useState(0);
  const [khach, setKhach] = useState([]);
  const [dsMa, setDsMa] = useState([]);
  const [bao, setBao] = useState(null);
  const [loi, setLoi] = useState(null);
  const [xong, setXong] = useState(null);
  const [gui, setGui] = useState(false);
  const hen = useRef();
  const nv = nguoiDung.vai_tro === "NHAN_VIEN";
  const v = Form.useWatch([], form) || {};

  useEffect(() => {
    goi("/api/ma").then(setDsMa).catch(() => {});
    if (nv) goi("/api/khach").then(setKhach).catch(() => {});
    form.setFieldsValue({ khoi_luong: 1, khoang_cach: 5, gia_tri_don: 250000, ma_giam_gia: qs.get("ma") || undefined, ma_khach: nv ? "KH01" : undefined });
  }, []); // eslint-disable-line

  const hang = useMemo(() => (nv ? khach.find((k) => k.ma === v.ma_khach)?.hang : nguoiDung.hang) || "DONG", [nv, khach, v.ma_khach, nguoiDung.hang]);

  useEffect(() => {
    clearTimeout(hen.current);
    if (v.khoi_luong == null || v.khoang_cach == null) { setBao(null); return; }
    hen.current = setTimeout(() => {
      goi("/api/phi/tinh", { method: "POST", body: { khoi_luong: v.khoi_luong, khoang_cach: v.khoang_cach, hang, gia_tri_don: v.gia_tri_don || 0, ma_giam_gia: v.ma_giam_gia || null } })
        .then((k) => { setBao(k); setLoi(null); }).catch((e) => { setBao(null); setLoi(e.message); });
    }, 300);
  }, [v.khoi_luong, v.khoang_cach, v.gia_tri_don, v.ma_giam_gia, hang]);

  const truongBuoc = [["nguoi_nhan", "sdt", "dia_chi", ...(nv ? ["ma_khach"] : [])], ["khoi_luong", "khoang_cach", "gia_tri_don"], []];
  const tiep = async () => { await form.validateFields(truongBuoc[buoc]); setBuoc(buoc + 1); };
  const datDon = async () => {
    const t = form.getFieldsValue(true);
    setGui(true);
    try {
      const d = await goi("/api/don/dat", { method: "POST", body: { ...t, ma_khach: t.ma_khach || nguoiDung.ma_khach, ma_giam_gia: t.ma_giam_gia || null } });
      setXong(d);
      message.success("Đặt đơn thành công");
    } catch (e) { message.error(e.message); } finally { setGui(false); }
  };

  if (xong) return (
    <Card><Result status="success" title={`Đặt đơn ${maDon(xong.id)} thành công`} subTitle={`Phí phải trả ${vnd(xong.phi_cuoi)} · đơn đang chờ xác nhận`}
      extra={[<Button type="primary" key="a" onClick={() => nav(nv ? "/quan-ly" : "/don-hang")}>Xem đơn hàng</Button>,
        <Button key="b" onClick={() => { setXong(null); setBuoc(0); form.resetFields(); }}>Tạo đơn khác</Button>]} /></Card>
  );

  return (
    <Row gutter={20}>
      <Col xs={24} lg={15}>
        <Card title={<Typography.Title level={4} style={{ margin: 0 }}>Tạo đơn giao hàng</Typography.Title>}>
          <Steps current={buoc} style={{ marginBottom: 28 }} items={[{ title: "Người nhận", icon: <UserOutlined /> }, { title: "Kiện hàng", icon: <InboxOutlined /> }, { title: "Ưu đãi & xác nhận", icon: <GiftOutlined /> }]} />
          <Form form={form} layout="vertical" size="large" requiredMark={false} preserve>
            <div style={{ display: buoc === 0 ? "block" : "none" }}>
              {nv && <Form.Item name="ma_khach" label="Khách gửi hàng" rules={[{ required: true }]}>
                <Select options={khach.map((k) => ({ value: k.ma, label: `${k.ma} – ${k.ten} (${HANG[k.hang].ten})` }))} data-testid="chon-khach" />
              </Form.Item>}
              <Row gutter={16}>
                <Col span={12}><Form.Item name="nguoi_nhan" label="Tên người nhận" rules={[{ required: true, message: "Nhập tên người nhận" }]}><Input placeholder="Nguyễn Văn A" data-testid="nguoi-nhan" /></Form.Item></Col>
                <Col span={12}><Form.Item name="sdt" label="Số điện thoại" rules={[{ required: true, message: "Nhập số điện thoại" }, { pattern: /^0\d{9}$/, message: "Số điện thoại gồm 10 chữ số, bắt đầu bằng 0" }]}><Input placeholder="09xxxxxxxx" data-testid="sdt" /></Form.Item></Col>
              </Row>
              <Form.Item name="dia_chi" label="Địa chỉ giao" rules={[{ required: true, message: "Nhập địa chỉ" }]}><Input prefix={<EnvironmentOutlined />} placeholder="Số nhà, đường, phường, quận" data-testid="dia-chi" /></Form.Item>
              <Form.Item name="ghi_chu" label="Ghi chú cho shipper"><Input.TextArea rows={2} placeholder="Gọi trước khi giao…" /></Form.Item>
            </div>
            <div style={{ display: buoc === 1 ? "block" : "none" }}>
              <Row gutter={16}>
                <Col span={8}><Form.Item name="khoi_luong" label="Khối lượng" rules={[{ required: true, message: "Nhập khối lượng" }]} extra="0 < w ≤ 30, bước 0,1"><InputNumber style={{ width: "100%" }} step={0.1} addonAfter="kg" data-testid="khoi-luong" /></Form.Item></Col>
                <Col span={8}><Form.Item name="khoang_cach" label="Khoảng cách" rules={[{ required: true, message: "Nhập khoảng cách" }]} extra="0 < d ≤ 100"><InputNumber style={{ width: "100%" }} step={0.5} addonAfter="km" data-testid="khoang-cach" /></Form.Item></Col>
                <Col span={8}><Form.Item name="gia_tri_don" label="Giá trị hàng"><InputNumber style={{ width: "100%" }} step={10000} addonAfter="đ" formatter={(x) => `${x}`.replace(/\B(?=(\d{3})+(?!\d))/g, ".")} parser={(x) => x.replace(/\./g, "")} data-testid="gia-tri" /></Form.Item></Col>
              </Row>
            </div>
            <div style={{ display: buoc === 2 ? "block" : "none" }}>
              <Form.Item name="ma_giam_gia" label="Mã giảm giá (tùy chọn)" extra="Chọn từ kho mã hoặc gõ mã; mỗi đơn dùng tối đa 1 mã">
                <Select allowClear showSearch placeholder="Chọn hoặc nhập mã" data-testid="ma-giam-gia"
                  options={dsMa.map((m) => ({ value: m.ma, label: <Space><Tag color="orange">{m.ma}</Tag>{m.loai === "CO_DINH" ? "Giảm " + vnd(m.gia_tri) : `Giảm ${m.gia_tri} % (tối đa ${vnd(m.tran)})`}</Space> }))}
                  onSearch={(s) => s && form.setFieldValue("ma_giam_gia", s)} />
              </Form.Item>
              <Alert type="info" showIcon message={`Ưu đãi hạng ${HANG[hang].ten}: giảm ${HANG[hang].giam} % phí gốc, áp trước mã giảm giá. Tổng giảm tối đa 50 % phí gốc.`} />
            </div>
          </Form>
          <Divider />
          <Space>
            {buoc > 0 && <Button size="large" onClick={() => setBuoc(buoc - 1)}>Quay lại</Button>}
            {buoc < 2 ? <Button size="large" type="primary" onClick={tiep} data-testid="nut-tiep">Tiếp tục</Button>
              : <Button size="large" type="primary" onClick={datDon} loading={gui} disabled={!bao} data-testid="nut-dat-don">Đặt đơn · {bao ? vnd(bao.phi_cuoi) : "—"}</Button>}
          </Space>
        </Card>
      </Col>
      <Col xs={24} lg={9}>
        <Card title="Báo giá tức thì" style={{ position: "sticky", top: 24 }} data-testid="bao-gia">
          {loi ? <Alert type="error" showIcon message={loi} data-testid="loi-bao-gia" /> : !bao ? <Typography.Text type="secondary">Nhập khối lượng và khoảng cách để xem phí</Typography.Text> : (
            <>
              <DONG nhan={`Phí theo khối lượng (${v.khoi_luong} kg)`} gt={vnd(bao.phi_khoi_luong)} />
              <DONG nhan={`Phụ phí khoảng cách (${v.khoang_cach} km)`} gt={vnd(bao.phu_phi_khoang_cach)} />
              <Divider style={{ margin: "6px 0" }} />
              <DONG nhan="Phí gốc" gt={vnd(bao.phi_goc)} />
              <DONG nhan={`Giảm hạng ${HANG[hang].ten} (${HANG[hang].giam} %)`} gt={"−" + vnd(bao.giam_hang)} xanh />
              <DONG nhan={bao.ma_giam_gia ? `Giảm mã ${bao.ma_giam_gia}` : "Mã giảm giá"} gt={"−" + vnd(bao.giam_ma)} xanh />
              {bao.tong_giam * 2 === bao.phi_goc && bao.tong_giam > 0 && <Tag color="gold" style={{ margin: "4px 0" }}>Đã chạm trần giảm 50 % phí gốc</Tag>}
              <Divider style={{ margin: "6px 0" }} />
              <DONG nhan="Phí phải trả" gt={vnd(bao.phi_cuoi)} dam />
              <Typography.Text type="secondary" style={{ fontSize: 12 }}>Đã làm tròn đến 1.000 đ</Typography.Text>
            </>
          )}
        </Card>
      </Col>
    </Row>
  );
}

import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { App, Button, Card, Col, Divider, Form, Input, Row, Space, Tag, Typography } from "antd";
import { CrownOutlined, LockOutlined, ThunderboltOutlined, UserOutlined, SafetyOutlined } from "@ant-design/icons";
import { useAuth } from "../auth";
import { HANG } from "../api";
import { Logo } from "../KhungTrang";

const DEMO = [
  { ten: "kh01", nhan: "Khách Đồng", hang: "DONG" }, { ten: "kh02", nhan: "Khách Bạc", hang: "BAC" },
  { ten: "kh03", nhan: "Khách Vàng", hang: "VANG" }, { ten: "kh04", nhan: "Khách Kim cương", hang: "KIM_CUONG" },
  { ten: "nhanvien", nhan: "Nhân viên điều phối" },
];

export default function DangNhap() {
  const { dangNhap } = useAuth();
  const { message } = App.useApp();
  const nav = useNavigate();
  const [form] = Form.useForm();
  const [dangGui, setDangGui] = useState(false);

  const gui = async (v) => {
    setDangGui(true);
    try {
      const kq = await dangNhap(v.ten_dang_nhap, v.mat_khau);
      message.success(`Xin chào ${kq.ten}!`);
      nav(kq.vai_tro === "NHAN_VIEN" ? "/quan-ly" : "/");
    } catch (e) {
      message.error(e.message);
    } finally {
      setDangGui(false);
    }
  };

  return (
    <div className="dang-nhap">
      <div className="hero">
        <Logo />
        <div>
          <Typography.Title style={{ color: "#fff", fontSize: 44, lineHeight: 1.15, marginBottom: 16 }}>
            Giao hàng nhanh,<br />phí minh bạch đến từng đồng.
          </Typography.Title>
          <Typography.Paragraph style={{ color: "rgba(255,255,255,.8)", fontSize: 16, maxWidth: 460 }}>
            Tính phí tức thì theo khối lượng và khoảng cách, ưu đãi theo hạng thành viên, theo dõi đơn từ lúc tạo đến khi giao xong.
          </Typography.Paragraph>
          <Space size={28} style={{ marginTop: 24 }}>
            {[[<ThunderboltOutlined key="a" />, "Báo giá tức thì"], [<CrownOutlined key="b" />, "4 hạng ưu đãi"], [<SafetyOutlined key="c" />, "Trần giảm 50 %"]].map(([ic, t]) => (
              <Space key={t} style={{ color: "#fff" }}><span style={{ fontSize: 20, color: "#F9A26C" }}>{ic}</span>{t}</Space>
            ))}
          </Space>
        </div>
        <Typography.Text style={{ color: "rgba(255,255,255,.55)" }}>COMP1307 · Nhóm 7 · Dữ liệu demo, không phải dữ liệu thật</Typography.Text>
      </div>
      <div className="form">
        <Card bordered={false} style={{ width: 400, boxShadow: "none" }}>
          <Typography.Title level={2} style={{ marginBottom: 4 }}>Đăng nhập</Typography.Title>
          <Typography.Text type="secondary">Chào mừng bạn quay lại ShipFee</Typography.Text>
          <Form form={form} layout="vertical" size="large" style={{ marginTop: 24 }} onFinish={gui} requiredMark={false}>
            <Form.Item name="ten_dang_nhap" label="Tên đăng nhập" rules={[{ required: true, message: "Nhập tên đăng nhập" }]}>
              <Input prefix={<UserOutlined />} placeholder="vd: kh03" data-testid="ten-dang-nhap" autoFocus />
            </Form.Item>
            <Form.Item name="mat_khau" label="Mật khẩu" rules={[{ required: true, message: "Nhập mật khẩu" }]}>
              <Input.Password prefix={<LockOutlined />} placeholder="••••••" data-testid="mat-khau" />
            </Form.Item>
            <Button type="primary" htmlType="submit" block loading={dangGui} data-testid="nut-dang-nhap">Đăng nhập</Button>
          </Form>
          <Divider plain><Typography.Text type="secondary" style={{ fontSize: 13 }}>Tài khoản demo · mật khẩu 123456</Typography.Text></Divider>
          <Row gutter={[8, 8]}>
            {DEMO.map((d) => (
              <Col span={d.hang ? 12 : 24} key={d.ten}>
                <Button block onClick={() => form.setFieldsValue({ ten_dang_nhap: d.ten, mat_khau: "123456" })} data-testid={"demo-" + d.ten}>
                  {d.hang ? <Tag color={HANG[d.hang].mau} style={{ marginRight: 6 }}>{HANG[d.hang].ten}</Tag> : null}{d.hang ? d.ten : "nhanvien · Nhân viên"}
                </Button>
              </Col>
            ))}
          </Row>
        </Card>
      </div>
    </div>
  );
}

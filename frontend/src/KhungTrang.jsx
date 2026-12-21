import { useState } from "react";
import { Outlet, useLocation, useNavigate } from "react-router-dom";
import { Avatar, Button, Dropdown, Layout, Menu, Space, Tag, Typography } from "antd";
import {
  AppstoreOutlined, CarOutlined, CrownOutlined, DashboardOutlined, GiftOutlined, LogoutOutlined,
  PlusCircleOutlined, ProfileOutlined, TableOutlined, UserOutlined,
} from "@ant-design/icons";
import { useAuth } from "./auth";
import { HANG } from "./api";

const { Sider, Header, Content } = Layout;

export function Logo({ toi = false }) {
  return (
    <Space size={10}>
      <div style={{ width: 36, height: 36, borderRadius: 10, background: "#F26522", display: "grid", placeItems: "center" }}>
        <CarOutlined style={{ color: "#fff", fontSize: 20 }} />
      </div>
      <span style={{ fontWeight: 700, fontSize: 20, color: toi ? "#14213D" : "#fff", letterSpacing: 0.3 }}>ShipFee</span>
    </Space>
  );
}

export default function KhungTrang() {
  const { nguoiDung, dangXuat } = useAuth();
  const nav = useNavigate();
  const { pathname } = useLocation();
  const [thu, setThu] = useState(false);
  const nv = nguoiDung.vai_tro === "NHAN_VIEN";
  const hang = HANG[nguoiDung.hang];

  const items = nv
    ? [
        { key: "/", icon: <DashboardOutlined />, label: "Tổng quan" },
        { key: "/quan-ly", icon: <TableOutlined />, label: "Điều phối đơn" },
        { key: "/tao-don", icon: <PlusCircleOutlined />, label: "Tạo đơn hộ khách" },
        { key: "/ma-giam-gia", icon: <GiftOutlined />, label: "Mã giảm giá" },
        { key: "/bang-gia", icon: <AppstoreOutlined />, label: "Bảng giá" },
      ]
    : [
        { key: "/", icon: <DashboardOutlined />, label: "Tổng quan" },
        { key: "/tao-don", icon: <PlusCircleOutlined />, label: "Tạo đơn giao" },
        { key: "/don-hang", icon: <ProfileOutlined />, label: "Đơn hàng của tôi" },
        { key: "/ma-giam-gia", icon: <GiftOutlined />, label: "Kho mã giảm giá" },
        { key: "/hang-thanh-vien", icon: <CrownOutlined />, label: "Hạng thành viên" },
        { key: "/bang-gia", icon: <AppstoreOutlined />, label: "Bảng giá" },
      ];

  return (
    <Layout style={{ minHeight: "100vh" }}>
      <Sider collapsible collapsed={thu} onCollapse={setThu} width={232} theme="dark">
        <div style={{ height: 64, display: "flex", alignItems: "center", paddingLeft: thu ? 22 : 20 }}>
          {thu ? <CarOutlined style={{ color: "#F26522", fontSize: 24 }} /> : <Logo />}
        </div>
        <Menu theme="dark" mode="inline" selectedKeys={[pathname]} items={items} onClick={(e) => nav(e.key)} data-testid="menu" />
      </Sider>
      <Layout>
        <Header style={{ display: "flex", alignItems: "center", justifyContent: "flex-end", padding: "0 24px", borderBottom: "1px solid #EEF0F4" }}>
          <Dropdown menu={{ items: [{ key: "out", icon: <LogoutOutlined />, label: "Đăng xuất", onClick: async () => { await dangXuat(); nav("/dang-nhap"); } }] }}>
            <Space style={{ cursor: "pointer" }} data-testid="tai-khoan">
              <Avatar style={{ background: nv ? "#14213D" : hang?.mau }} icon={<UserOutlined />} />
              <div style={{ lineHeight: 1.2 }}>
                <Typography.Text strong>{nguoiDung.ten}</Typography.Text><br />
                {nv ? <Tag color="geekblue" style={{ marginTop: 2 }}>Nhân viên</Tag>
                  : <Tag color={hang.mau} style={{ marginTop: 2 }} icon={<CrownOutlined />}>Hạng {hang.ten}</Tag>}
              </div>
            </Space>
          </Dropdown>
          <Button type="text" icon={<LogoutOutlined />} style={{ marginLeft: 8 }} onClick={async () => { await dangXuat(); nav("/dang-nhap"); }} />
        </Header>
        <Content style={{ padding: 24 }}>
          <div style={{ maxWidth: 1200, margin: "0 auto" }}><Outlet /></div>
        </Content>
      </Layout>
    </Layout>
  );
}

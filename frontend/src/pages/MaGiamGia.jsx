import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { App, Button, Col, Row, Space, Tag, Typography } from "antd";
import { CopyOutlined } from "@ant-design/icons";
import dayjs from "dayjs";
import { goi, vnd } from "../api";

function tinhTrang(m) {
  if (dayjs().format("YYYY-MM-DD") > m.han_dung) return ["Hết hạn", "default"];
  if (m.luot_con <= 0) return ["Hết lượt", "default"];
  if (m.luot_con === 1) return ["Còn 1 lượt", "warning"];
  return ["Dùng được", "success"];
}

export default function MaGiamGia() {
  const [ds, setDs] = useState([]);
  const nav = useNavigate();
  const { message } = App.useApp();
  useEffect(() => { goi("/api/ma").then(setDs); }, []);
  return (
    <>
      <Typography.Title level={3} style={{ marginBottom: 4 }}>Kho mã giảm giá</Typography.Title>
      <Typography.Paragraph type="secondary">Mỗi đơn dùng tối đa 1 mã. Giảm theo hạng được áp trước, sau đó mới áp mã; tổng giảm không vượt 50 % phí gốc.</Typography.Paragraph>
      <Row gutter={[16, 16]}>
        {ds.map((m) => {
          const [tt, mau] = tinhTrang(m);
          const dung = mau === "success" || mau === "warning";
          return (
            <Col xs={24} md={12} key={m.ma}>
              <div className={"ve" + (dung ? "" : " mo")} data-testid={"ma-" + m.ma}>
                <div className="trai">
                  <div style={{ fontSize: 22, fontWeight: 700 }}>{m.loai === "CO_DINH" ? (m.gia_tri / 1000) + "K" : m.gia_tri + "%"}</div>
                  <div style={{ fontSize: 12 }}>{m.loai === "CO_DINH" ? "Giảm tiền" : "Giảm %"}</div>
                </div>
                <div className="phai">
                  <Space style={{ width: "100%", justifyContent: "space-between" }}>
                    <Typography.Text strong style={{ fontSize: 16 }}>{m.ma}</Typography.Text>
                    <Tag color={mau}>{tt}</Tag>
                  </Space>
                  <div style={{ color: "#5B6576", margin: "6px 0 10px", fontSize: 13 }}>
                    {m.loai === "CO_DINH" ? `Giảm ${vnd(m.gia_tri)} phí giao` : `Giảm ${m.gia_tri} % phí giao, tối đa ${vnd(m.tran)}`}
                    {" · Đơn từ " + vnd(m.don_toi_thieu)}<br />
                    HSD: {dayjs(m.han_dung).format("DD/MM/YYYY")} · Còn {m.luot_con} lượt
                  </div>
                  <Space>
                    <Button size="small" type="primary" disabled={!dung} onClick={() => nav("/tao-don?ma=" + m.ma)}>Dùng ngay</Button>
                    <Button size="small" icon={<CopyOutlined />} onClick={() => { navigator.clipboard?.writeText(m.ma); message.success("Đã sao chép " + m.ma); }}>Sao chép</Button>
                  </Space>
                </div>
              </div>
            </Col>
          );
        })}
      </Row>
    </>
  );
}

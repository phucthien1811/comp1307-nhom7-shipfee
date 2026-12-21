import { Card, Col, Row, Table, Tag, Typography } from "antd";
import { CheckCircleFilled, CrownOutlined } from "@ant-design/icons";
import { useAuth } from "../auth";
import { HANG, vnd } from "../api";

export default function HangThanhVien() {
  const { nguoiDung } = useAuth();
  const vd = 70000;
  return (
    <>
      <Typography.Title level={3} style={{ marginBottom: 4 }}>Hạng thành viên</Typography.Title>
      <Typography.Paragraph type="secondary">Ưu đãi theo hạng được trừ tự động trên phí gốc của mọi đơn, trước khi áp mã giảm giá.</Typography.Paragraph>
      <Row gutter={[16, 16]}>
        {Object.entries(HANG).map(([k, h]) => {
          const cua = k === nguoiDung.hang;
          return (
            <Col xs={24} sm={12} lg={6} key={k}>
              <div className="the-hang" style={{ background: h.nen, outline: cua ? "3px solid #F26522" : "none", outlineOffset: 3 }} data-testid={"hang-" + k}>
                <CrownOutlined style={{ fontSize: 22 }} />
                <Typography.Title level={3} style={{ color: "#fff", margin: "8px 0 2px" }}>{h.ten}</Typography.Title>
                <div style={{ fontSize: 30, fontWeight: 700 }}>{h.giam ? "−" + h.giam + " %" : "0 %"}</div>
                {cua && <Tag color="#F26522" icon={<CheckCircleFilled />} style={{ marginTop: 8 }}>Hạng của bạn</Tag>}
              </div>
            </Col>
          );
        })}
      </Row>
      <Card title={`Ví dụ với đơn phí gốc ${vnd(vd)}`} style={{ marginTop: 20 }}>
        <Table pagination={false} rowKey="k" dataSource={Object.entries(HANG).map(([k, h]) => ({ k, ...h }))} columns={[
          { title: "Hạng", dataIndex: "ten", render: (t, r) => <Tag color={r.mau}>{t}</Tag> },
          { title: "Tỷ lệ giảm", dataIndex: "giam", render: (g) => g + " %" },
          { title: "Số tiền giảm", render: (_, r) => vnd(vd * r.giam / 100) },
          { title: "Phí còn lại (chưa áp mã)", render: (_, r) => <b>{vnd(Math.round((vd - vd * r.giam / 100) / 1000) * 1000)}</b> },
        ]} />
      </Card>
    </>
  );
}

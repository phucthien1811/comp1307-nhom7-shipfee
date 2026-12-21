import { useEffect, useState } from "react";
import { Button, Card, Input, Segmented, Space, Table, Tag, Typography } from "antd";
import { ReloadOutlined, SearchOutlined } from "@ant-design/icons";
import { TRANG_THAI, goi, maDon, vnd } from "../api";
import ChiTietDon from "../ChiTietDon";

export function BangDon({ laNhanVien }) {
  const [don, setDon] = useState([]);
  const [loc, setLoc] = useState("TAT_CA");
  const [tim, setTim] = useState("");
  const [chon, setChon] = useState(null);
  const [tai, setTai] = useState(false);
  const taiLai = () => { setTai(true); goi("/api/don/cua-toi").then(setDon).finally(() => setTai(false)); };
  useEffect(() => { taiLai(); }, []);
  const ds = don.filter((d) => (loc === "TAT_CA" || d.trang_thai === loc) && (maDon(d.id) + d.ma_khach + (d.ma_giam_gia || "")).toLowerCase().includes(tim.toLowerCase()));
  const dem = (t) => don.filter((d) => d.trang_thai === t).length;

  const cot = [
    { title: "Mã đơn", dataIndex: "id", render: (id) => <Typography.Link onClick={() => setChon(id)}>{maDon(id)}</Typography.Link> },
    ...(laNhanVien ? [{ title: "Khách", dataIndex: "ma_khach" }] : []),
    { title: "Kiện hàng", render: (_, d) => `${d.khoi_luong} kg · ${d.khoang_cach} km` },
    { title: "Mã giảm giá", dataIndex: "ma_giam_gia", render: (m) => (m ? <Tag color="orange">{m}</Tag> : "—") },
    { title: "Phí gốc", dataIndex: "phi_goc", align: "right", render: vnd },
    { title: "Phí phải trả", dataIndex: "phi_cuoi", align: "right", render: (x) => <b>{vnd(x)}</b>, sorter: (a, b) => a.phi_cuoi - b.phi_cuoi },
    { title: "Trạng thái", dataIndex: "trang_thai", render: (t) => <Tag color={TRANG_THAI[t].mau}>{TRANG_THAI[t].ten}</Tag> },
    { title: "", render: (_, d) => <Button size="small" onClick={() => setChon(d.id)}>{laNhanVien ? "Xử lý" : "Chi tiết"}</Button> },
  ];
  return (
    <Card>
      <Space style={{ width: "100%", justifyContent: "space-between", marginBottom: 16 }} wrap>
        <Segmented value={loc} onChange={setLoc} options={[{ value: "TAT_CA", label: `Tất cả (${don.length})` },
          ...Object.entries(TRANG_THAI).map(([k, t]) => ({ value: k, label: `${t.ten} (${dem(k)})` }))]} data-testid="loc-trang-thai" />
        <Space>
          <Input prefix={<SearchOutlined />} placeholder="Tìm mã đơn, khách, mã giảm giá" allowClear value={tim} onChange={(e) => setTim(e.target.value)} style={{ width: 260 }} />
          <Button icon={<ReloadOutlined />} onClick={taiLai} />
        </Space>
      </Space>
      <Table rowKey="id" columns={cot} dataSource={ds} loading={tai} pagination={{ pageSize: 8 }} data-testid="bang-don" />
      <ChiTietDon id={chon} mo={!!chon} dong={() => setChon(null)} laNhanVien={laNhanVien} sauKhiDoi={taiLai} />
    </Card>
  );
}

export default function DonCuaToi() {
  return (<><Typography.Title level={3}>Đơn hàng của tôi</Typography.Title><BangDon laNhanVien={false} /></>);
}

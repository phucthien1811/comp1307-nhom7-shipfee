import { useEffect, useState } from "react";
import { App, Button, Descriptions, Divider, Drawer, Popconfirm, Space, Spin, Steps, Tag, Timeline, Typography } from "antd";
import dayjs from "dayjs";
import { BUOC, TIEP, TRANG_THAI, goi, maDon, vnd } from "./api";

export default function ChiTietDon({ id, mo, dong, laNhanVien, sauKhiDoi }) {
  const { message } = App.useApp();
  const [d, setD] = useState(null);
  const tai = () => goi(`/api/don/${id}/chi-tiet`).then(setD).catch((e) => message.error(e.message));
  useEffect(() => { if (mo && id) { setD(null); tai(); } }, [mo, id]); // eslint-disable-line

  const doi = async (tt) => {
    try {
      await goi(`/api/don/${id}/trang-thai`, { method: "POST", body: { trang_thai: tt } });
      message.success(`Đã chuyển sang "${TRANG_THAI[tt].ten}"`);
      await tai();
      sauKhiDoi?.();
    } catch (e) { message.error(e.message); }
  };

  const buoc = d ? (d.trang_thai === "DA_HUY" ? -1 : BUOC.indexOf(d.trang_thai)) : 0;
  const tiep = d ? TIEP[d.trang_thai].filter((t) => laNhanVien || t === "DA_HUY") : [];

  return (
    <Drawer open={mo} onClose={dong} width={560} title={d ? <Space>Đơn {maDon(d.id)}<Tag color={TRANG_THAI[d.trang_thai].mau}>{TRANG_THAI[d.trang_thai].ten}</Tag></Space> : "Chi tiết đơn"}
      extra={<Space>{tiep.map((t) => t === "DA_HUY"
        ? <Popconfirm key={t} title="Hủy đơn này?" description={d?.ma_giam_gia ? "Lượt dùng mã sẽ được hoàn lại." : null} okText="Hủy đơn" cancelText="Không" onConfirm={() => doi(t)}>
            <Button danger data-testid="nut-huy">Hủy đơn</Button></Popconfirm>
        : <Button key={t} type="primary" onClick={() => doi(t)} data-testid={"nut-" + t}>{TRANG_THAI[t].ten}</Button>)}</Space>}>
      {!d ? <Spin /> : (
        <>
          {d.trang_thai === "DA_HUY"
            ? <Tag color="red" style={{ padding: "6px 12px", fontSize: 14 }}>Đơn đã bị hủy</Tag>
            : <Steps size="small" current={buoc} items={BUOC.map((b) => ({ title: TRANG_THAI[b].ten }))} />}
          <Divider orientation="left">Người nhận</Divider>
          <Descriptions column={1} size="small" items={[
            { label: "Người nhận", children: d.giao_hang?.nguoi_nhan || "—" },
            { label: "Điện thoại", children: d.giao_hang?.sdt || "—" },
            { label: "Địa chỉ", children: d.giao_hang?.dia_chi || "—" },
            { label: "Ghi chú", children: d.giao_hang?.ghi_chu || "—" },
          ]} />
          <Divider orientation="left">Kiện hàng & phí</Divider>
          <Descriptions column={2} size="small" bordered items={[
            { label: "Khách", children: d.ma_khach }, { label: "Khối lượng", children: d.khoi_luong + " kg" },
            { label: "Khoảng cách", children: d.khoang_cach + " km" }, { label: "Giá trị hàng", children: vnd(d.gia_tri_don) },
            { label: "Mã giảm giá", children: d.ma_giam_gia ? <Tag color="orange">{d.ma_giam_gia}</Tag> : "—" }, { label: "Phí gốc", children: vnd(d.phi_goc) },
            { label: "Tổng giảm", children: <span style={{ color: "#389E0D" }}>−{vnd(d.tong_giam)}</span> },
            { label: "Phí phải trả", children: <Typography.Text strong style={{ color: "#F26522", fontSize: 16 }}>{vnd(d.phi_cuoi)}</Typography.Text> },
          ]} />
          <Divider orientation="left">Hành trình đơn</Divider>
          <Timeline items={(d.lich_su.length ? d.lich_su : [{ trang_thai: d.trang_thai }]).map((l) => ({
            color: TRANG_THAI[l.trang_thai].mau === "red" ? "red" : "blue",
            children: <><b>{TRANG_THAI[l.trang_thai].ten}</b><br /><Typography.Text type="secondary">{l.thoi_diem ? dayjs(l.thoi_diem).format("HH:mm, DD/MM/YYYY") : ""}</Typography.Text></>,
          }))} />
        </>
      )}
    </Drawer>
  );
}

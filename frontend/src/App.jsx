import { HashRouter, Navigate, Route, Routes } from "react-router-dom";
import { Spin } from "antd";
import { useAuth } from "./auth";
import KhungTrang from "./KhungTrang";
import DangNhap from "./pages/DangNhap";
import TongQuan from "./pages/TongQuan";
import TaoDon from "./pages/TaoDon";
import DonCuaToi from "./pages/DonCuaToi";
import MaGiamGia from "./pages/MaGiamGia";
import HangThanhVien from "./pages/HangThanhVien";
import BangGia from "./pages/BangGia";
import QuanLyDon from "./pages/QuanLyDon";

function CanDangNhap({ children, vaiTro }) {
  const { nguoiDung, dangTai } = useAuth();
  if (dangTai) return <div style={{ display: "grid", placeItems: "center", height: "100vh" }}><Spin size="large" /></div>;
  if (!nguoiDung) return <Navigate to="/dang-nhap" replace />;
  if (vaiTro && nguoiDung.vai_tro !== vaiTro) return <Navigate to="/" replace />;
  return children;
}

export default function App() {
  return (
    <HashRouter>
      <Routes>
        <Route path="/dang-nhap" element={<DangNhap />} />
        <Route element={<CanDangNhap><KhungTrang /></CanDangNhap>}>
          <Route index element={<TongQuan />} />
          <Route path="tao-don" element={<TaoDon />} />
          <Route path="don-hang" element={<DonCuaToi />} />
          <Route path="ma-giam-gia" element={<MaGiamGia />} />
          <Route path="hang-thanh-vien" element={<HangThanhVien />} />
          <Route path="bang-gia" element={<BangGia />} />
          <Route path="quan-ly" element={<CanDangNhap vaiTro="NHAN_VIEN"><QuanLyDon /></CanDangNhap>} />
        </Route>
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </HashRouter>
  );
}

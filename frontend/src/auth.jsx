import { createContext, useContext, useEffect, useState } from "react";
import { goi, layToken, luuToken } from "./api";

const Ctx = createContext(null);
export const useAuth = () => useContext(Ctx);

export function AuthProvider({ children }) {
  const [nguoiDung, setNguoiDung] = useState(null);
  const [dangTai, setDangTai] = useState(true);

  useEffect(() => {
    if (!layToken()) { setDangTai(false); return; }
    goi("/api/toi").then(setNguoiDung).catch(() => luuToken(null)).finally(() => setDangTai(false));
  }, []);

  const dangNhap = async (ten_dang_nhap, mat_khau) => {
    const kq = await goi("/api/dang-nhap", { method: "POST", body: { ten_dang_nhap, mat_khau } });
    luuToken(kq.token);
    setNguoiDung(kq);
    return kq;
  };
  const dangXuat = async () => {
    try { await goi("/api/dang-xuat", { method: "POST" }); } catch { /* bỏ qua */ }
    luuToken(null);
    setNguoiDung(null);
  };
  return <Ctx.Provider value={{ nguoiDung, dangTai, dangNhap, dangXuat }}>{children}</Ctx.Provider>;
}

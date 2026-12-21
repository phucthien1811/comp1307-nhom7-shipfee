// Gọi REST API ShipFee; token đăng nhập lưu ở localStorage
const KHOA = "shipfee_token";
export const layToken = () => { try { return localStorage.getItem(KHOA); } catch { return null; } };
export const luuToken = (t) => { try { t ? localStorage.setItem(KHOA, t) : localStorage.removeItem(KHOA); } catch { /* bỏ qua */ } };

export async function goi(url, { method = "GET", body } = {}) {
  const headers = { "Content-Type": "application/json" };
  const t = layToken();
  if (t) headers.Authorization = "Bearer " + t;
  const r = await fetch(url, { method, headers, body: body ? JSON.stringify(body) : undefined });
  let j = null;
  try { j = await r.json(); } catch { /* không có nội dung */ }
  if (!r.ok) {
    const e = new Error((j && j.loi) || "Lỗi " + r.status);
    e.status = r.status;
    throw e;
  }
  return j;
}

export const vnd = (n) => (Number(n) || 0).toLocaleString("vi-VN") + " đ";

export const HANG = {
  DONG: { ten: "Đồng", giam: 0, mau: "#B87333", nen: "linear-gradient(135deg,#C9895B,#8C5A35)" },
  BAC: { ten: "Bạc", giam: 5, mau: "#8C99A6", nen: "linear-gradient(135deg,#C7D0D8,#7D8B99)" },
  VANG: { ten: "Vàng", giam: 10, mau: "#D4A017", nen: "linear-gradient(135deg,#F5C84C,#C08A00)" },
  KIM_CUONG: { ten: "Kim cương", giam: 15, mau: "#3BA7D9", nen: "linear-gradient(135deg,#7FD3F7,#2C6FB7)" },
};

export const TRANG_THAI = {
  MOI: { ten: "Chờ xác nhận", mau: "blue" },
  DA_XAC_NHAN: { ten: "Đã xác nhận", mau: "cyan" },
  DANG_GIAO: { ten: "Đang giao", mau: "orange" },
  DA_GIAO: { ten: "Đã giao", mau: "green" },
  DA_HUY: { ten: "Đã hủy", mau: "red" },
};
export const BUOC = ["MOI", "DA_XAC_NHAN", "DANG_GIAO", "DA_GIAO"];
export const TIEP = { MOI: ["DA_XAC_NHAN", "DA_HUY"], DA_XAC_NHAN: ["DANG_GIAO", "DA_HUY"], DANG_GIAO: ["DA_GIAO"], DA_GIAO: [], DA_HUY: [] };
export const maDon = (id) => "SF" + String(id).padStart(6, "0");

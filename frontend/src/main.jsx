import React from "react";
import ReactDOM from "react-dom/client";
import { App as AntApp, ConfigProvider } from "antd";
import viVN from "antd/locale/vi_VN";
import dayjs from "dayjs";
import "dayjs/locale/vi";
import App from "./App";
import { AuthProvider } from "./auth";
import "./style.css";

dayjs.locale("vi");

ReactDOM.createRoot(document.getElementById("root")).render(
  <ConfigProvider
    locale={viVN}
    theme={{
      token: { colorPrimary: "#F26522", colorInfo: "#F26522", borderRadius: 10, fontFamily: "'Be Vietnam Pro', 'Segoe UI', Arial, sans-serif" },
      components: { Layout: { siderBg: "#14213D", headerBg: "#ffffff" }, Menu: { darkItemBg: "#14213D", darkItemSelectedBg: "#F26522" } },
    }}
  >
    <AntApp>
      <AuthProvider>
        <App />
      </AuthProvider>
    </AntApp>
  </ConfigProvider>
);

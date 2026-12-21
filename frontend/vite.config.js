import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Build ra app/static/ui để FastAPI phục vụ trực tiếp (không cần Node khi chạy demo)
export default defineConfig({
  plugins: [react()],
  base: "/ui/",
  build: { outDir: "../app/static/ui", emptyOutDir: true, chunkSizeWarningLimit: 2000 },
  server: { proxy: { "/api": "http://127.0.0.1:8000" } },
});

"""Thực thi bộ ca TC01–TC64 qua API (FastAPI TestClient, CSDL tạm) và ghi kết quả thực tế ra JSON.

Cách dùng:  python tools/thuc_thi.py <nhãn phiên bản> <tệp kết quả .json>
"""
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))
os.environ["SHIPFEE_ENV"] = "test"
os.environ["SHIPFEE_DB"] = str(Path(tempfile.mkdtemp()) / "thucthi.db")

from fastapi.testclient import TestClient  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
from app import __version__  # noqa: E402
from app.main import app  # noqa: E402
from tools.ca_kiem_thu import TC  # noqa: E402

nhan = sys.argv[1] if len(sys.argv) > 1 else __version__
ra = Path(sys.argv[2] if len(sys.argv) > 2 else GOC / "reports" / f"thuc_thi_{nhan}.json")
c = TestClient(app, raise_server_exceptions=False)   # lỗi 500 được ghi nhận là Fail
c.post("/api/_reset")
bien = {}
kq = []
for t in TC:
    kt = t["kt"]
    if "tao" in kt:
        ten, body = kt["tao"]
        bien[ten] = c.post("/api/don", json=body).json().get("id")
    if "truoc" in kt:
        ten, tt = kt["truoc"]
        c.post(f"/api/don/{bien[ten]}/trang-thai", json={"trang_thai": tt})
    path = kt["p"].format(**bien)
    r = c.request(kt["m"], path, json=kt.get("b"))
    try:
        j = r.json()
    except ValueError:
        j = {}
    if "luu" in kt and isinstance(j, dict):
        bien[kt["luu"]] = j.get("id")
    sai = []
    if r.status_code != kt["s"]:
        sai.append(f"HTTP {r.status_code} (mong đợi {kt['s']})")
    for k, v in kt["f"].items():
        if not isinstance(j, dict) or j.get(k) != v:
            sai.append(f"{k} = {j.get(k) if isinstance(j, dict) else j!r} (mong đợi {v!r})")
    thuc_te = f"HTTP {r.status_code}; " + "; ".join(f"{k} = {j.get(k)!r}" for k in kt["f"] if isinstance(j, dict))
    kq.append({"ma": t["ma"], "trang_thai": "Pass" if not sai else "Fail", "thuc_te": thuc_te, "sai_khac": sai})
tong = {"phien_ban": nhan, "thoi_diem": datetime.now().isoformat(timespec="seconds"),
        "pass": sum(k["trang_thai"] == "Pass" for k in kq), "fail": sum(k["trang_thai"] == "Fail" for k in kq), "ket_qua": kq}
ra.parent.mkdir(parents=True, exist_ok=True)
ra.write_text(json.dumps(tong, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"{nhan}: {tong['pass']} Pass / {tong['fail']} Fail → {ra}")
for k in kq:
    if k["trang_thai"] == "Fail":
        print(" ", k["ma"], "|", "; ".join(k["sai_khac"]))

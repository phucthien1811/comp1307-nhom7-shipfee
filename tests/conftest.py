import os
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC))


@pytest.fixture
def csdl_tam(tmp_path, monkeypatch):
    """CSDL SQLite tạm cho mỗi kiểm thử (dữ liệu mẫu mới, không ảnh hưởng nhau)."""
    monkeypatch.setenv("SHIPFEE_DB", str(tmp_path / "test.db"))
    from app import db
    db.khoi_tao(xoa_cu=True)
    return db


def doc_csv(ten):
    import csv
    with open(GOC / "tests" / "data" / ten, encoding="utf-8") as f:
        return list(csv.DictReader(f))

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_engine, summarize

def test_load_rows():
    rows = load_rows()
    assert len(rows) == 12
    assert all("unit" in r and "cycle" in r for r in rows)

def test_score_engine_keys():
    rows = load_rows()
    s = score_engine(rows[0])
    assert set(s.keys()) == {"points", "band", "reasons"}
    assert s["band"] in ("HIGH", "MEDIUM", "LOW")

def test_summarize():
    rows = load_rows()
    s = summarize(rows)
    assert s["rows"] == 12
    assert s["deployment"] == "netherlands-aerospace-turbofan"
    assert set(s["bands"].keys()) == {"HIGH", "MEDIUM", "LOW"}
    for b in s["bands"].values():
        assert "cycles" in b

def test_bands_sum():
    rows = load_rows()
    s = summarize(rows)
    assert sum(b["cycles"] for b in s["bands"].values()) == 12
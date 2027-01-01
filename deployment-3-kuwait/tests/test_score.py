import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from score import load_rows, score_customer, summarize

def test_load_rows():
    rows = load_rows()
    assert len(rows) == 15
    assert all("customer_id" in r and "churn" in r for r in rows)

def test_score_customer_keys():
    rows = load_rows()
    s = score_customer(rows[0])
    assert set(s.keys()) == {"points", "band", "reasons"}
    assert s["band"] in ("HIGH", "MEDIUM", "LOW")

def test_summarize():
    rows = load_rows()
    s = summarize(rows)
    assert s["rows"] == 15
    assert s["deployment"] == "kuwait-telecom-churn"
    assert set(s["bands"].keys()) == {"HIGH", "MEDIUM", "LOW"}
    for b in s["bands"].values():
        assert "customers" in b and "observed_churns" in b

def test_bands_sum():
    rows = load_rows()
    s = summarize(rows)
    assert sum(b["customers"] for b in s["bands"].values()) == 15
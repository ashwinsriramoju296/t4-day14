import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from demo_server import build_summary

def test_build_summary():
    s = build_summary()
    assert s["rows"] == 15
    assert "sample_rows" in s
    assert len(s["sample_rows"]) == 3
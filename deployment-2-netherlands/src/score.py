"""Netherlands aerospace turbofan engine health scorecard (simulated client deployment).

Real data: NASA C-MAPSS turbofan degradation (NASA PCoE), FD001, 20,631 rows.
data/cmapss_sample.csv holds 12 real rows.
The client, rollout, and revenue figures are a simulation. No real client named.
"""
import csv, os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "cmapss_sample.csv")

def _f(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0

def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({
                "unit": int(_f(r["unit"])),
                "cycle": int(_f(r["cycle"])),
                "op3": _f(r["op3"]),
                "s4": _f(r["s4"]),
                "s9": _f(r["s9"]),
                "s14": _f(r["s14"]),
            })
    return rows

def score_engine(row):
    points = 0
    reasons = []
    if row["s4"] >= 1400:
        points += 2; reasons.append("high temp (s4)")
    elif row["s4"] >= 1380:
        points += 1; reasons.append("rising temp (s4)")
    if row["s9"] >= 9040:
        points += 2; reasons.append("high vibration (s9)")
    elif row["s9"] >= 9030:
        points += 1; reasons.append("rising vibration (s9)")
    if row["s14"] <= 8140:
        points += 1; reasons.append("low pressure (s14)")
    band = "HIGH" if points >= 4 else "MEDIUM" if points >= 2 else "LOW"
    return {"points": points, "band": band, "reasons": reasons}

def summarize(rows):
    scored = [(r, score_engine(r)) for r in rows]
    total = len(scored)
    units = len(set(r["unit"] for r in rows))
    max_cycle = max((r["cycle"] for r in rows), default=0)
    bands = {}
    for name in ("HIGH", "MEDIUM", "LOW"):
        sub = [x for x in scored if x[1]["band"] == name]
        bands[name] = {"cycles": len(sub), "units": len(set(r["unit"] for r, _ in sub))}
    return {
        "deployment": "netherlands-aerospace-turbofan",
        "dataset": "NASA C-MAPSS turbofan degradation (NASA PCoE), FD001",
        "rows": total,
        "units": units,
        "max_cycle": max_cycle,
        "bands": bands,
    }

if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarize(rows))
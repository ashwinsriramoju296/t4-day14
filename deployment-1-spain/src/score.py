"""Spain hospitality booking cancellation risk scorecard (simulated client deployment).

Real data: Kaggle Hotel Booking Demand (Antonio, Almeida, Nunes 2019), 119,390 rows.
data/hotel_sample.csv holds 12 real rows.
The client, rollout, and revenue figures are a simulation. No real client named.
"""
import csv, os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "hotel_sample.csv")

def _f(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0

def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({
                "hotel": r["hotel"],
                "is_canceled": r["is_canceled"].strip() == "1",
                "lead_time": int(_f(r["lead_time"])),
                "deposit_type": r["deposit_type"],
                "previous_cancellations": int(_f(r["previous_cancellations"])),
                "adr": _f(r["adr"]),
                "customer_type": r["customer_type"],
            })
    return rows

def score_booking(row):
    points = 0
    reasons = []
    if row["lead_time"] >= 90:
        points += 2; reasons.append("long lead time")
    elif row["lead_time"] >= 30:
        points += 1; reasons.append("mid lead time")
    if row["deposit_type"] == "No Deposit":
        points += 2; reasons.append("no deposit")
    if row["previous_cancellations"] > 0:
        points += 2; reasons.append("prior cancellations")
    if row["customer_type"] == "Transient":
        points += 1; reasons.append("transient customer")
    band = "HIGH" if points >= 5 else "MEDIUM" if points >= 3 else "LOW"
    return {"points": points, "band": band, "reasons": reasons}

def summarize(rows):
    scored = [(r, score_booking(r)) for r in rows]
    total = len(scored)
    canc = sum(1 for r, _ in scored if r["is_canceled"])
    bands = {}
    for name in ("HIGH", "MEDIUM", "LOW"):
        sub = [x for x in scored if x[1]["band"] == name]
        obs = sum(1 for r, _ in sub if r["is_canceled"])
        bands[name] = {"bookings": len(sub), "observed_cancellations": obs,
                       "observed_cancel_rate": round(obs/len(sub), 4) if sub else None}
    by_deposit = {}
    for r, _ in scored:
        by_deposit.setdefault(r["deposit_type"], {"bookings": 0, "cancellations": 0})
        by_deposit[r["deposit_type"]]["bookings"] += 1
        if r["is_canceled"]:
            by_deposit[r["deposit_type"]]["cancellations"] += 1
    return {
        "deployment": "spain-hospitality-booking",
        "dataset": "Kaggle Hotel Booking Demand (Antonio et al. 2019)",
        "rows": total,
        "observed_cancellations": canc,
        "observed_cancel_rate": round(canc/total, 4) if total else 0.0,
        "bands": bands,
        "by_deposit": by_deposit,
    }

if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarize(rows))
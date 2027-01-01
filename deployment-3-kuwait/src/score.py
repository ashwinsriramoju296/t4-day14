"""Kuwait telecom churn and retention risk scorecard (simulated client deployment).

Real data: Telco Customer Churn (IBM sample, Kaggle blastchar), 7,043 rows.
data/telco_sample.csv holds 15 real rows.
The client, rollout, and revenue figures are a simulation. No real client named.
"""
import csv, os

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "telco_sample.csv")

def _f(v):
    try: return float(v)
    except (TypeError, ValueError): return 0.0

def load_rows(path=None):
    path = path or DEFAULT_PATH
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append({
                "customer_id": r["customerID"],
                "gender": r["gender"],
                "senior": r["SeniorCitizen"].strip() == "1",
                "tenure": int(_f(r["tenure"])),
                "contract": r["Contract"],
                "monthly_charges": _f(r["MonthlyCharges"]),
                "internet": r["InternetService"],
                "churn": r["Churn"].strip() == "Yes",
            })
    return rows

def score_customer(row):
    points = 0
    reasons = []
    if row["contract"] == "Month-to-month":
        points += 3; reasons.append("month-to-month contract")
    elif row["contract"] == "One year":
        points += 1; reasons.append("one-year contract")
    if row["tenure"] <= 6:
        points += 2; reasons.append("low tenure")
    elif row["tenure"] <= 12:
        points += 1; reasons.append("short tenure")
    if row["monthly_charges"] >= 70:
        points += 1; reasons.append("high monthly charges")
    if row["internet"] == "Fiber optic":
        points += 1; reasons.append("fiber optic")
    band = "HIGH" if points >= 5 else "MEDIUM" if points >= 3 else "LOW"
    return {"points": points, "band": band, "reasons": reasons}

def summarize(rows):
    scored = [(r, score_customer(r)) for r in rows]
    total = len(scored)
    churned = sum(1 for r, _ in scored if r["churn"])
    bands = {}
    for name in ("HIGH", "MEDIUM", "LOW"):
        sub = [x for x in scored if x[1]["band"] == name]
        obs = sum(1 for r, _ in sub if r["churn"])
        bands[name] = {"customers": len(sub), "observed_churns": obs,
                       "observed_churn_rate": round(obs/len(sub), 4) if sub else None}
    by_contract = {}
    for r, _ in scored:
        by_contract.setdefault(r["contract"], {"customers": 0, "churns": 0})
        by_contract[r["contract"]]["customers"] += 1
        if r["churn"]:
            by_contract[r["contract"]]["churns"] += 1
    return {
        "deployment": "kuwait-telecom-churn",
        "dataset": "Telco Customer Churn (IBM sample, Kaggle blastchar)",
        "rows": total,
        "observed_churns": churned,
        "observed_churn_rate": round(churned/total, 4) if total else 0.0,
        "bands": bands,
        "by_contract": by_contract,
    }

if __name__ == "__main__":
    rows = load_rows()
    print("loaded", len(rows), "rows")
    print(summarize(rows))
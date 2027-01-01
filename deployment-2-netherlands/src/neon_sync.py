"""Optional Neon run-log sync for the Netherlands deployment (stdlib only)."""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from demo_server import build_summary

DEPLOYMENT = "netherlands-aerospace-turbofan"
COUNTRY = "Netherlands"
ARCHETYPE = "Aerospace turbofan engine health"

def _sql(database_url, query, params=None):
    host = database_url.split("@")[1].split("/")[0]
    req = urllib.request.Request(
        "https://%s/sql" % host,
        data=json.dumps({"query": query, "params": params or []}).encode("utf-8"),
        headers={"Content-Type": "application/json", "Neon-Connection-String": database_url},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))

def sync(database_url=None, data_path=None):
    url = database_url or os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL not set")
    summary = build_summary(data_path)
    _sql(url, "CREATE TABLE IF NOT EXISTS deployments (deployment TEXT PRIMARY KEY, country TEXT, archetype TEXT, created_at TIMESTAMPTZ DEFAULT now())")
    _sql(url, "CREATE TABLE IF NOT EXISTS deployment_runs (id SERIAL PRIMARY KEY, deployment TEXT, rows_checked INTEGER, payload JSONB, run_at TIMESTAMPTZ DEFAULT now())")
    _sql(url, "INSERT INTO deployments (deployment, country, archetype) VALUES ($1,$2,$3) ON CONFLICT (deployment) DO NOTHING", [DEPLOYMENT, COUNTRY, ARCHETYPE])
    res = _sql(url, "INSERT INTO deployment_runs (deployment, rows_checked, payload) VALUES ($1,$2,$3::jsonb) RETURNING id, run_at", [DEPLOYMENT, summary["rows"], json.dumps(summary)])
    row = res["rows"][0]
    return {"id": row["id"], "run_at": row["run_at"], "rows_checked": summary["rows"]}

if __name__ == "__main__":
    print(json.dumps(sync()))
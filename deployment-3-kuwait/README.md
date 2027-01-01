# Deployment 3 - Kuwait - Telecom churn and retention risk

Simulated forward deployment. Country: Kuwait. Archetype: telecom churn and retention risk.

## Saved skill applied
agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)
Telco Customer Churn (IBM sample, Kaggle blastchar), 7,043 rows.
`data/telco_sample.csv` holds 15 real rows. `data/SOURCE.txt` carries the citation.
The client, rollout, and revenue figures are a simulation. No real client named.

## What it does
Loads the real rows, scores each customer with a transparent rule scorecard (contract type, tenure, monthly charges, internet service), classifies HIGH / MEDIUM / LOW risk, and reports observed churn rates by band and contract. No accuracy claim.

## Run
```
cd src && python score.py
cd src && python demo_server.py --port 8043   # /health, /summary
DATABASE_URL=... python neon_sync.py          # optional, seeds Neon run row
```
Tests: `cd .. && python -m pytest tests/ -q` (5 passed).

## Fresh-clone check
From a fresh clone: `python -m pytest tests/` passes (5/5).

## Neon
Tables: deployments, deployment_runs. One row seeded per run via neon_sync.py.

## Scope / go-live check
Scope: transparent scorecard + demo endpoint + Neon run log. No model training claimed.
Risk killed: no invented accuracy; points are planning assumptions, observed churn rates only (R14-3).

## Expansion plan
Pricing (KWD, Kuwait): KWD 3,000 setup + KWD 400 per 1,000 subscribers per month.
Buyer: telecom retention lead. Channel: direct outreach + telco partner referral.
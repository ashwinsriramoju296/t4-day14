# Deployment 1 - Spain - Hospitality booking cancellation risk

Simulated forward deployment. Country: Spain. Archetype: hospitality booking cancellation risk.

## Saved skill applied
agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)
Kaggle Hotel Booking Demand (Antonio, Almeida, Nunes 2019), CC BY 4.0, 119,390 rows.
`data/hotel_sample.csv` holds 12 real rows. `data/SOURCE.txt` carries the citation.
The client, rollout, and revenue figures are a simulation. No real client named.

## What it does
Loads the real rows, scores each booking with a transparent rule scorecard (lead time, deposit type, prior cancellations, customer type), classifies HIGH / MEDIUM / LOW risk, and reports observed cancellation rates by band and deposit type. No accuracy claim.

## Run
```
cd src && python score.py
cd src && python demo_server.py --port 8041   # /health, /summary
DATABASE_URL=... python neon_sync.py          # optional, seeds Neon run row
```
Tests: `cd .. && python -m pytest tests/ -q` (4 passed).

## Fresh-clone check
From a fresh clone: `python -m pytest tests/` passes (4/4).

## Neon
Tables: deployments, deployment_runs. One row seeded per run via neon_sync.py.

## Scope / go-live check
Scope: transparent scorecard + demo endpoint + Neon run log. No model training claimed.
Risk killed: no invented accuracy; points are planning assumptions, observed rates only (R14-1).

## Expansion plan
Pricing (EUR, Spain): EUR 2,500 setup + EUR 400 per property per month.
Buyer: hotel group revenue manager. Channel: direct outreach + hotel tech referral.
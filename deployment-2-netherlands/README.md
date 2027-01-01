# Deployment 2 - Netherlands - Aerospace turbofan engine health

Simulated forward deployment. Country: Netherlands. Archetype: aerospace turbofan engine health.

## Saved skill applied
agency-agents (product-manager specialist per piece).

## Dataset (real, cited, labelled simulated)
NASA C-MAPSS turbofan degradation (NASA PCoE), FD001, 20,631 rows.
`data/cmapss_sample.csv` holds 12 real rows. `data/SOURCE.txt` carries the citation.
The client, rollout, and revenue figures are a simulation. No real client named.

## What it does
Loads the real rows, scores each cycle with a transparent rule scorecard (temp, vibration, pressure sensors), classifies HIGH / MEDIUM / LOW risk, and reports cycle and unit counts by band. No accuracy claim.

## Run
```
cd src && python score.py
cd src && python demo_server.py --port 8042   # /health, /summary
DATABASE_URL=... python neon_sync.py          # optional, seeds Neon run row
```
Tests: `cd .. && python -m pytest tests/ -q` (5 passed).

## Fresh-clone check
From a fresh clone: `python -m pytest tests/` passes (5/5).

## Neon
Tables: deployments, deployment_runs. One row seeded per run via neon_sync.py.

## Scope / go-live check
Scope: transparent scorecard + demo endpoint + Neon run log. No model training claimed.
Risk killed: no invented accuracy; points are planning assumptions, observed sensor values only (R14-2).

## Expansion plan
Pricing (EUR, Netherlands): EUR 4,000 setup + EUR 600 per engine per month.
Buyer: MRO / airline engineering lead. Channel: direct outreach + aerospace cluster referral.
---
name: mbp-mbo-level-data
description: "MBP MBO Level Data workflows for level-1/2/3 feed handling, market-by-price versus market-by-order normalization, and queue-state analytics. use when tasks involve order-book depth reconstruction, queue modeling, or production controls for level-data consistency."
---

# MBP MBO Level Data
## objective
Process and validate level-data feeds with consistent mbp/mbo semantics and queue-aware diagnostics.

## workflow
1. define feed taxonomy for level-1, level-2, and level-3 records.
2. normalize market-by-price and market-by-order events into a common schema.
3. reconstruct top-of-book and depth ladders by side and level.
4. analyze queue turnover, cancellation pressure, and depth imbalance.
5. release only when book-state consistency checks pass across feed types.

## required diagnostics
- level consistency between mbo and aggregated mbp snapshots.
- top-of-book drift and depth divergence by venue and symbol.
- queue churn, cancellation ratio, and replenishment behavior.
- crossed-level and negative-depth anomaly incidence.
- event sequencing integrity and gap-recovery metrics.

## risk controls
- enforce sequence-gap and out-of-order event thresholds.
- enforce quarantine for invalid depth or side-level states.
- enforce fallback to last-known-good book during feed degradation.

## outputs
- run `python scripts/mbp_mbo_level_data_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/mbp-mbo-level-data-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/mbp_mbo_level_data_diagnostics.py` for deterministic diagnostics.
- use `references/mbp-mbo-level-data-playbook.md` for the domain checklist and delivery structure.

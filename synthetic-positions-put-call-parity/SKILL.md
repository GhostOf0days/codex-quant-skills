---
name: synthetic-positions-put-call-parity
description: "Synthetic Positions Put Call Parity workflows for options replication logic, parity diagnostics, and mispricing detection across calls, puts, stock, and financing legs. use when tasks involve synthetic position construction, parity checks, hedge equivalence, or production monitoring of option replication consistency."
---

# Synthetic Positions Put Call Parity
## objective
Execute option replication and parity workflows with deterministic calculations and production guardrails.

## workflow
1. define contract specifications, carry assumptions, and financing conventions.
2. construct synthetic equivalents across calls, puts, underlier, and cash leg.
3. compute parity residuals with fees, dividends, borrow, and rate adjustments.
4. stress parity behavior under rate shifts, borrow spikes, and dividend uncertainty.
5. promote only when residuals and hedge equivalence remain stable across scenarios.

## required diagnostics
- parity residual distribution by expiry and strike bucket.
- synthetic versus listed position pnl tracking error.
- financing and dividend sensitivity of residuals.
- borrow-cost impact on short-leg equivalence.
- residual persistence and mean-reversion behavior.

## risk controls
- enforce hard thresholds for parity residual magnitude and persistence.
- enforce data-quality checks for rates, dividends, and borrow inputs.
- enforce fallback pricing when one option leg is illiquid.

## outputs
- run `python scripts/synthetic_positions_put_call_parity_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/synthetic-positions-put-call-parity-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/synthetic_positions_put_call_parity_diagnostics.py` for deterministic diagnostics.
- use `references/synthetic-positions-put-call-parity-playbook.md` for the domain checklist and delivery structure.

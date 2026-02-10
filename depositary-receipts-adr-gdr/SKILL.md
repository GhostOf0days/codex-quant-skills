---
name: depositary-receipts-adr-gdr
description: "Depositary Receipts ADR GDR workflows for quantitative research, implementation, and production controls. use when tasks involve cross-listing parity, fx conversion frictions, and timezone information flow."
---

# Depositary Receipts ADR GDR
## objective
Execute depositary receipts adr gdr work with reproducible research, explicit controls, and deployable outputs.

## workflow
1. define hypothesis, trade horizon, and capital-allocation constraints.
2. build leak-safe features and align targets to executable decision times.
3. estimate signal edge, turnover impact, and capacity limits.
4. stress performance across volatility, liquidity, and crowding regimes.
5. promote only when net performance remains robust after full trading costs.

## required diagnostics
- signal monotonicity, decay profile, and hit-rate stability.
- capacity stress from participation growth and liquidity depletion.
- regime dependency and edge persistence after parameter shifts.
- cost-adjusted performance versus naive and benchmark alternatives.
- parity-gap persistence by market session overlap
- conversion-fee sensitivity in arbitrage bands

## risk controls
- enforce gross and net exposure ceilings by strategy and instrument.
- enforce concentration and turnover caps to prevent capacity overload.
- enforce deactivation triggers for edge decay and drawdown breaches.

## outputs
- run `python scripts/depositary_receipts_adr_gdr_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/depositary-receipts-adr-gdr-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/depositary_receipts_adr_gdr_diagnostics.py` for deterministic diagnostics.
- use `references/depositary-receipts-adr-gdr-playbook.md` for the domain-specific checklist and delivery structure.

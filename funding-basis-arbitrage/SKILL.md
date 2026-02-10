---
name: funding-basis-arbitrage
description: "Funding basis arbitrage workflows for exploiting discrepancies between spot, futures, and perpetual funding-implied pricing. use when tasks involve financing-driven basis trades across venues and maturities."
---

# Funding Basis Arbitrage
## objective
Trade funding and basis dislocations with carry decomposition and liquidation-risk controls.

## workflow
1. define spot-futures-perp instrument triplets and carry conventions.
2. compute basis and implied funding differentials in real time.
3. estimate net carry after fees, borrow, and transfer costs.
4. stress basis positions for funding spikes and liquidation events.
5. deploy only when expected carry dominates tail funding risk.

## required diagnostics
- basis level and zscore by tenor and venue.
- implied-versus-realized funding differential error.
- carry decomposition after fee and borrow adjustments.
- liquidation-spike sensitivity of basis pnl.
- net edge persistence versus transfer latency.

## risk controls
- enforce funding-exposure caps per venue and asset.
- enforce liquidation-risk circuit breakers.
- enforce transfer and collateral health checks before sizing.

## outputs
- run `python scripts/funding_basis_arbitrage_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/funding-basis-arbitrage-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/funding_basis_arbitrage_diagnostics.py` for deterministic diagnostics.
- use `references/funding-basis-arbitrage-playbook.md` for the domain checklist and delivery structure.

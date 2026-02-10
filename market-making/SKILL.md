---
name: market-making
description: "Market making workflows for continuous two-sided quoting, inventory control, and spread-capture optimization in cash markets. use when tasks involve non-option market-making operations across venues."
---

# Market Making
## objective
Operate cash-market making strategies with inventory balance and quote-quality controls.

## workflow
1. define quote width, size, and inventory skew rules by symbol.
2. update quotes based on order-flow imbalance and volatility state.
3. hedge inventory with minimal market impact and latency drag.
4. monitor adverse selection and stale-quote loss behavior.
5. deploy only when spread capture remains positive net of hedging.

## required diagnostics
- bid-ask capture versus adverse-selection cost.
- inventory skew and rebalance efficiency metrics.
- stale-quote and cancel-replace latency diagnostics.
- venue-level fill quality and toxicity indicators.
- net pnl decomposition by spread, rebate, and hedge cost.

## risk controls
- enforce inventory and quote-width hard bounds.
- enforce volatility-triggered quote throttling.
- enforce rapid kill-switch on feed or matching anomalies.

## outputs
- run `python scripts/market_making_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/market-making-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/market_making_diagnostics.py` for deterministic diagnostics.
- use `references/market-making-playbook.md` for the domain checklist and delivery structure.

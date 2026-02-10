# Market Making playbook

## mission
Operate cash-market making strategies with inventory balance and quote-quality controls.

## required input schema
- `timestamp`
- `symbol`
- `bid_quote`
- `ask_quote`
- `filled_qty`
- `inventory`
- `hedge_cost_bps`
- `pnl`

## validation checklist
- bid-ask capture versus adverse-selection cost.
- inventory skew and rebalance efficiency metrics.
- stale-quote and cancel-replace latency diagnostics.
- venue-level fill quality and toxicity indicators.
- net pnl decomposition by spread, rebate, and hedge cost.

## release controls
- enforce inventory and quote-width hard bounds.
- enforce volatility-triggered quote throttling.
- enforce rapid kill-switch on feed or matching anomalies.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

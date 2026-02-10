# Options Market Making playbook

## mission
Run options quoting engines with stable spread capture and controlled greek/inventory risk.

## required input schema
- `timestamp`
- `underlier`
- `strike`
- `expiry`
- `bid_quote`
- `ask_quote`
- `filled_qty`
- `inventory_delta`
- `inventory_vega`
- `pnl`

## validation checklist
- quote hit-rate and adverse-selection by node.
- inventory and greek drift after fill bursts.
- spread capture versus hedge slippage decomposition.
- latency impact on stale-quote losses.
- node-level pnl concentration and failure hotspots.

## release controls
- enforce per-node greek and inventory hard limits.
- enforce stale-quote cancellation thresholds.
- enforce volatility-halt mode for disorderly markets.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

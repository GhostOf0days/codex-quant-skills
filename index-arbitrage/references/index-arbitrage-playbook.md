# Index Arbitrage playbook

## mission
Trade index cash-futures dislocations with fair-value diagnostics and execution-safe basket controls.

## required input schema
- `timestamp`
- `index_name`
- `futures_price`
- `fair_value_price`
- `basis_bps`
- `basket_fill_ratio`
- `pnl`

## validation checklist
- basis residual distribution by index and session.
- cash-leg completion risk and hedge mismatch cost.
- fair-value input sensitivity to rates and dividends.
- dislocation half-life and mean-reversion diagnostics.
- net edge after exchange and financing costs.

## release controls
- enforce max unhedged basis exposure and legging latency.
- enforce stale-fair-value input checks and feed validation.
- enforce auto-disable on basket completion degradation.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

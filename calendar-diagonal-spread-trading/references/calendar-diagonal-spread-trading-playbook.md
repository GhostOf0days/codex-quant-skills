# Calendar Diagonal Spread Trading playbook

## mission
Trade calendar and diagonal spreads with term-structure diagnostics and carry controls.

## required input schema
- `timestamp`
- `underlier`
- `near_expiry_iv`
- `far_expiry_iv`
- `spread_value`
- `theta`
- `vega`
- `pnl`

## validation checklist
- term-vol spread zscore and persistence metrics.
- theta carry versus vega risk decomposition.
- surface-twist sensitivity for calendar legs.
- legging slippage impact on net spread edge.
- post-event repricing behavior by maturity pair.

## release controls
- enforce max vega concentration by expiry bucket.
- enforce per-structure stop criteria on term spread breaks.
- enforce liquidity minimums for each leg.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

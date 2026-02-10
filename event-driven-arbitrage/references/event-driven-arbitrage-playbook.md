# Event Driven Arbitrage playbook

## mission
Trade event-driven spreads with explicit deal-probability and break-risk diagnostics.

## required input schema
- `timestamp`
- `event_id`
- `target_price`
- `acquirer_price`
- `deal_spread_bps`
- `model_probability`
- `implied_probability`
- `pnl`

## validation checklist
- spread-implied probability versus model probability divergence.
- timeline-slip sensitivity on annualized spread return.
- break-risk contribution to downside distribution.
- event outcome calibration across historical cohorts.
- position-level jump-risk concentration diagnostics.

## release controls
- enforce catalyst and sector concentration limits.
- enforce hard stop rules on adverse event updates.
- enforce liquidity screens for exit feasibility under stress.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

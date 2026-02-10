# TWAP VWAP POV Execution playbook

## mission
Calibrate and monitor TWAP, VWAP, and POV execution schedules with cost-aware controls.

## required input schema
- `timestamp`
- `order_id`
- `schedule_type`
- `benchmark_price`
- `fill_price`
- `filled_qty`
- `target_participation`

## validation checklist
- benchmark slippage by schedule type and urgency tier.
- participation deviation and completion-risk metrics.
- intraday volume forecast error impact on VWAP paths.
- POV fill consistency during liquidity drought windows.
- net cost decomposition into spread, impact, and timing.

## release controls
- enforce max participation and max slippage boundaries.
- enforce kill-switch triggers on data gaps or venue outages.
- enforce manual override path for missed completion risk.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

# ML Alpha playbook

## mission
Develop machine-learning alpha models with robust validation, calibration, and deployment controls.

## required input schema
- `timestamp`
- `instrument`
- `prediction_score`
- `target_return`
- `position_size`
- `execution_cost_bps`
- `pnl`

## validation checklist
- precision, calibration, and information-coefficient stability.
- feature drift and target drift diagnostics.
- out-of-sample decay and horizon-specific performance.
- cost-adjusted edge versus simple baseline models.
- live-versus-backtest discrepancy monitoring.

## release controls
- enforce purged validation and embargo rules.
- enforce model registry and reproducible training artifacts.
- enforce rollback trigger on live calibration breakdown.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

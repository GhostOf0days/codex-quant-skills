# Swing Trading playbook

## mission
Manage multi-day swing strategies with regime-aware sizing and disciplined risk exits.

## required input schema
- `timestamp`
- `symbol`
- `setup_type`
- `entry_price`
- `stop_price`
- `target_price`
- `holding_days`
- `pnl`

## validation checklist
- setup win rate and expectancy by market regime.
- overnight gap contribution to pnl and risk.
- holding-period distribution and signal decay.
- stop-loss and target-hit efficiency statistics.
- portfolio-level concentration drift during swings.

## release controls
- enforce per-trade and portfolio stop thresholds.
- enforce event-calendar risk adjustments before major catalysts.
- enforce concentration caps across correlated names.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

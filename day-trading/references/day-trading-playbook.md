# Day Trading playbook

## mission
Operate intraday trading strategies with real-time execution diagnostics and session-specific risk limits.

## required input schema
- `timestamp`
- `symbol`
- `signal_strength`
- `entry_price`
- `exit_price`
- `holding_minutes`
- `pnl`

## validation checklist
- signal hit rate and decay within intraday horizons.
- entry-to-exit slippage and holding-time distribution.
- intraday drawdown and recovery pattern analysis.
- latency and queue-position impact on edge capture.
- end-of-day flatness compliance metrics.

## release controls
- enforce intraday max loss and max position limits.
- enforce mandatory end-of-session liquidation.
- enforce kill-switch on abnormal latency or fill anomalies.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

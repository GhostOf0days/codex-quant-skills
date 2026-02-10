---
name: day-trading
description: "Day trading workflows for intraday signal generation, microstructure-aware execution, and strict session risk controls. use when tasks involve opening and closing positions within the same trading day."
---

# Day Trading
## objective
Operate intraday trading strategies with real-time execution diagnostics and session-specific risk limits.

## workflow
1. define intraday universe, session windows, and entry logic.
2. generate high-frequency signals with microstructure filters.
3. execute with latency-aware order placement and routing controls.
4. monitor intraday pnl, exposure, and drawdown continuously.
5. flatten exposure by session close using deterministic shutdown rules.

## required diagnostics
- signal hit rate and decay within intraday horizons.
- entry-to-exit slippage and holding-time distribution.
- intraday drawdown and recovery pattern analysis.
- latency and queue-position impact on edge capture.
- end-of-day flatness compliance metrics.

## risk controls
- enforce intraday max loss and max position limits.
- enforce mandatory end-of-session liquidation.
- enforce kill-switch on abnormal latency or fill anomalies.

## outputs
- run `python scripts/day_trading_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/day-trading-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/day_trading_diagnostics.py` for deterministic diagnostics.
- use `references/day-trading-playbook.md` for the domain checklist and delivery structure.

# FX Microstructure playbook

## mission
Run fx microstructure workflows for cross-currency flow, session effects, and carry-adjusted signals with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `instrument`
- `venue`
- `side`
- `order_size`
- `fill_price`
- `benchmark_price`
- `latency_us`
- `spread_bps`
- `base_currency`
- `quote_currency`
- `spot_rate`
- `swap_points`

## validation checklist
- benchmark-relative slippage by venue, session, and order urgency.
- fill-rate and queue-position decay under volatility shocks.
- latency tail behavior with packet loss and feed-delay scenarios.
- fee, rebate, and borrow assumptions reflected in net execution cost.
- session handoff slippage between major trading hours
- carry exposure sensitivity to policy-rate surprises

## release controls
- enforce max participation, max order size, and max tolerated slippage.
- enforce kill-switch conditions for stale books, feed gaps, and venue disconnects.
- enforce escalation paths for sustained degradation in fill quality.

## delivery package
- objective, mandate constraints, and benchmark definition
- data lineage, assumptions, and preprocessing decisions
- model or process specification with parameter settings
- diagnostic results, stress tests, and failure analysis
- production rollout, fallback criteria, and ownership

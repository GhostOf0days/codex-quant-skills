# Market Transparency Offhours playbook

## mission
Run session-aware transparency diagnostics across regular and offhours markets with lit versus off-exchange comparisons.

## required input schema
- `timestamp`
- `instrument`
- `session`
- `venue`
- `venue_type`
- `bid_price`
- `ask_price`
- `trade_price`
- `trade_size`
- `reported_delay_ms`
- `off_exchange_flag`
- `benchmark_price`

## validation checklist
- verify spread and depth differences by session.
- verify reporting-delay behavior by venue type.
- verify slippage decomposition for lit and off-exchange executions.
- verify quote-trade dislocations in low-liquidity windows.
- verify transparency metrics during volatility spikes.

## release controls
- enforce max reporting delay and dislocation thresholds.
- enforce slippage limits by session and venue type.
- enforce escalation paths for sustained transparency degradation.

## delivery package
- objective, sessions, and benchmark definitions
- data lineage and timestamp standards
- metric definitions and attribution logic
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

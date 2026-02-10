# Open Outcry Hybrid Price Discovery playbook

## mission
Evaluate price discovery across open outcry, dmm or specialist, and hybrid electronic mechanisms with event-aware diagnostics.

## required input schema
- `timestamp`
- `symbol`
- `venue`
- `mechanism_type`
- `session_phase`
- `indicative_price`
- `auction_match_price`
- `continuous_trade_price`
- `auction_imbalance`
- `trade_volume`
- `depth_top5`

## validation checklist
- verify opening/closing match quality against continuous references.
- verify indicative-price drift and imbalance relationship.
- verify transition slippage from auction to continuous mechanisms.
- verify depth recovery and volatility behavior after uncross.
- verify mechanism labeling and session-phase integrity.

## release controls
- enforce pre-open and pre-close risk windows for fragile symbols.
- enforce imbalance-triggered throttles for high-dislocation states.
- enforce escalation paths for repeated mechanism failures.

## delivery package
- objective and mechanism taxonomy
- data lineage and event alignment rules
- price-discovery and transition metrics
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

# Hidden Liquidity Execution Probability playbook

## mission
Estimate hidden-liquidity execution probability and route orders with toxicity-aware controls.

## required input schema
- `timestamp`
- `venue`
- `signal_score`
- `fill_probability`
- `filled_flag`
- `adverse_selection_bps`
- `latency_ms`

## validation checklist
- fill-probability calibration by venue and time bucket.
- adverse-selection rate conditional on hidden fills.
- latency-to-fill impact on expected opportunity cost.
- route-level false-positive and false-negative fill signals.
- execution quality drift after venue microstructure changes.

## release controls
- enforce minimum probability threshold before hidden route selection.
- enforce venue toxicity caps and fallback to lit execution.
- enforce monitoring alerts for rapid fill-quality degradation.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

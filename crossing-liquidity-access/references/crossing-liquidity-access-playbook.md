# Crossing Liquidity Access playbook

## mission
Access crossing liquidity efficiently while controlling leakage and opportunity cost.

## required input schema
- `timestamp`
- `order_id`
- `crossing_venue`
- `midpoint_price`
- `fill_price`
- `wait_time_ms`
- `fill_flag`
- `leakage_score`

## validation checklist
- midpoint fill quality versus lit alternatives.
- crossing wait-time and missed-opportunity cost.
- leakage proxy behavior around crossing attempts.
- venue-level toxicity and reject-rate trends.
- net execution improvement by order class.

## release controls
- enforce max crossing wait-time before lit fallback.
- enforce venue toxicity thresholds and exclusions.
- enforce auditable routing rationale for compliance.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

# Order Aggressiveness Modeling playbook

## mission
Model and calibrate order aggressiveness to maximize fill quality while controlling information leakage.

## required input schema
- `timestamp`
- `order_id`
- `aggressiveness_level`
- `queue_ahead`
- `fill_probability`
- `fill_flag`
- `adverse_selection_bps`
- `alpha_decay_bps`

## validation checklist
- fill probability by aggressiveness bucket and venue.
- adverse-selection cost conditional on aggressive fills.
- queue-wait opportunity cost under alpha decay.
- policy regret versus ex-post best aggressiveness.
- stability of aggressiveness transitions across regimes.

## release controls
- enforce maximum aggressive participation under stress.
- enforce anti-gaming checks for quote stuffing conditions.
- enforce conservative fallback when queue metrics are stale.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

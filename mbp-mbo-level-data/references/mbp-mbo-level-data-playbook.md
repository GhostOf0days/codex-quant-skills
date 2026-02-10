# MBP MBO Level Data playbook

## mission
Run level-data pipelines that reconcile market-by-price and market-by-order states while preserving queue integrity.

## required input schema
- `timestamp`
- `symbol`
- `venue`
- `book_type`
- `level`
- `side`
- `price`
- `size`
- `order_count`
- `event_type`
- `sequence_number`

## validation checklist
- verify level-1 top-of-book against level-2 and level-3 aggregates.
- verify mbp and mbo depth consistency by side and level.
- verify sequence continuity and out-of-order event handling.
- verify queue churn and cancellation calculations.
- verify anomaly handling for negative size or crossed levels.

## release controls
- enforce sequence-gap and replay-recovery thresholds.
- enforce strict schema and enum validation for event records.
- enforce alerting on sustained mbo/mbp divergence.

## delivery package
- objective and feed-spec assumptions
- data lineage and normalization rules
- book reconstruction and aggregation logic
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

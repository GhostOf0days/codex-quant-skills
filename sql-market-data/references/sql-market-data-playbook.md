# SQL Market Data playbook

## mission
Run sql market data workflows for query correctness, indexing strategy, and point-in-time consistency with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `source_name`
- `record_count`
- `error_count`
- `freshness_ms`
- `null_rate`
- `duplicate_rate`
- `schema_version`
- `query_latency_ms`
- `rows_scanned`
- `rows_returned`
- `join_miss_rate`
- `bid_price`
- `ask_price`
- `depth_top5`

## validation checklist
- freshness, completeness, null-rate, and duplicate-rate trends.
- schema drift and breaking-change frequency across sources.
- point-in-time join integrity for features and labels.
- backfill and replay consistency versus canonical snapshots.
- predicate pushdown effectiveness and scan amplification
- point-in-time alignment for slowly changing dimensions

## release controls
- enforce hard thresholds for freshness and data-quality metrics.
- enforce quarantine and fallback paths for corrupted feeds.
- enforce full lineage metadata before downstream release.

## delivery package
- objective, mandate constraints, and benchmark definition
- data lineage, assumptions, and preprocessing decisions
- model or process specification with parameter settings
- diagnostic results, stress tests, and failure analysis
- production rollout, fallback criteria, and ownership

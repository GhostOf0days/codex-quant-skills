# Best Execution Tca playbook

## mission
Produce defensible best-execution analytics with benchmark attribution and governance reporting.

## required input schema
- `timestamp`
- `order_id`
- `benchmark_type`
- `benchmark_price`
- `fill_price`
- `venue`
- `broker`
- `order_type`

## validation checklist
- benchmark-relative cost by venue, broker, and order type.
- participation and urgency effects on execution quality.
- persistent outlier detection for broker or venue underperformance.
- regime-conditioned cost drift and degradation analysis.
- mandate compliance exceptions and remediation outcomes.

## release controls
- enforce periodic best-execution committee review cadence.
- enforce exception escalation for repeated underperformance.
- enforce immutable audit logs for benchmark methodology changes.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

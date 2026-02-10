# Money Markets Repo Stock Lending playbook

## mission
Run repo and stock-lending workflows for funding-cost attribution, borrow availability monitoring, and settlement-risk control.

## required input schema
- `timestamp`
- `instrument`
- `repo_rate_bps`
- `gc_rate_bps`
- `borrow_fee_bps`
- `utilization`
- `fail_rate`
- `haircut_pct`
- `term_days`
- `inventory_available`
- `collateral_concentration`

## validation checklist
- verify gc versus special repo separation by tenor.
- verify all-in financing decomposition consistency.
- verify utilization and inventory stress behavior during squeezes.
- verify settlement-fail timing and persistence by counterparty.
- verify haircut and collateral concentration shock sensitivity.

## release controls
- enforce max utilization and fail-rate thresholds.
- enforce funding-spread anomaly escalation to risk owners.
- enforce point-in-time data integrity before any production promotion.

## delivery package
- objective, constraints, and funding benchmark definition
- data lineage and cleaning decisions
- financing model and decomposition logic
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

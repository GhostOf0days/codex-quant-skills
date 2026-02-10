# Swaps playbook

## mission
Run swap valuation and risk workflows with curve-consistent pricing, sensitivity validation, and basis controls.

## required input schema
- `timestamp`
- `trade_id`
- `swap_type`
- `tenor_years`
- `notional`
- `fixed_rate`
- `floating_rate`
- `discount_factor`
- `market_value`
- `model_value`
- `dv01`
- `basis_spread_bps`

## validation checklist
- verify leg cashflow and discounting consistency.
- verify valuation error against market marks.
- verify dv01 and key-rate aggregation stability.
- verify basis metrics under multi-curve assumptions.
- verify stress losses under parallel and twist shocks.

## release controls
- enforce valuation error thresholds and escalation.
- enforce sensitivity concentration limits by tenor bucket.
- enforce independent curve-validation checks.

## delivery package
- objective and curve-construction assumptions
- data lineage and convention mapping
- valuation and sensitivity model details
- validation and stress outcomes
- production controls, ownership, and rollback path

# Exercise Assignment Dividend Risk playbook

## mission
Run early-exercise and assignment-risk workflows around ex-dividend events with inventory and financing controls.

## required input schema
- `timestamp`
- `underlier`
- `expiry`
- `option_type`
- `strike`
- `option_price`
- `intrinsic_value`
- `time_value`
- `days_to_expiry`
- `is_american`
- `ex_dividend_date`
- `expected_dividend`
- `assignment_flag`

## validation checklist
- verify exercise-value versus hold-value comparisons.
- verify assignment probability calibration by moneyness.
- verify sensitivity to dividend level and borrow assumptions.
- verify pre-event risk reduction and hedge effectiveness.
- verify post-assignment reconciliation and exposure normalization.

## release controls
- enforce pre-dividend risk checks for short calls and puts.
- enforce assignment-alert thresholds and owner escalation.
- enforce fallback hedging when assignment probability exceeds limits.

## delivery package
- objective and event calendar assumptions
- data lineage and style-specific rules
- assignment model and threshold logic
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

# Risk Reversal Skew Trading playbook

## mission
Trade skew dislocations with risk-reversal structures and controlled vega/delta exposure.

## required input schema
- `timestamp`
- `underlier`
- `expiry`
- `put_iv`
- `call_iv`
- `skew_value`
- `risk_reversal_price`
- `pnl`

## validation checklist
- skew zscore and percentile dynamics over rolling windows.
- carry and convexity contribution to risk-reversal pnl.
- cross-maturity skew consistency and basis risks.
- vega concentration and delta drift after spot shocks.
- net edge after slippage and funding adjustments.

## release controls
- enforce skew-entry bands and stop-out criteria.
- enforce vega and delta limits per maturity bucket.
- enforce de-risking when skew regime shifts break assumptions.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

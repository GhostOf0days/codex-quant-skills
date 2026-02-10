# Forex Systematic playbook

## mission
Run diversified systematic FX portfolios with robust factor attribution and risk controls.

## required input schema
- `timestamp`
- `currency_pair`
- `factor_score`
- `position_weight`
- `forward_return`
- `pnl`

## validation checklist
- factor contribution stability across market regimes.
- currency-cluster concentration and correlation diagnostics.
- turnover cost drag versus gross alpha.
- drawdown and recovery profile by factor sleeve.
- signal decay and forecast calibration metrics.

## release controls
- enforce country and currency concentration caps.
- enforce liquidity filters and slippage limits per pair.
- enforce emergency de-risking under macro shock conditions.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

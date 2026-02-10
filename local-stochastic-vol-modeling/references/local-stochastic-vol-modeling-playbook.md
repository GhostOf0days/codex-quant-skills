# Local Stochastic Vol Modeling playbook

## mission
Calibrate and validate local/stochastic vol models with surface-consistency and hedging diagnostics.

## required input schema
- `timestamp`
- `underlier`
- `strike`
- `maturity_days`
- `market_iv`
- `model_iv`
- `pricing_error`
- `hedge_error`

## validation checklist
- calibration residual heatmap across strike and tenor.
- parameter stability and identifiability diagnostics.
- surface smoothness and static-arbitrage checks.
- hedge error under scenario-based surface moves.
- out-of-sample pricing error across re-calibration windows.

## release controls
- enforce parameter bounds and convergence safeguards.
- enforce challenger model comparison before release.
- enforce fallback model on calibration instability.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

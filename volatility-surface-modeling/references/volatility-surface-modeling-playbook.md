# Volatility Surface Modeling playbook

## mission
Run volatility surface modeling workflows for realized versus implied volatility dynamics and convexity exposure with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `instrument`
- `option_type`
- `strike`
- `maturity_days`
- `market_price`
- `model_price`
- `implied_vol`
- `delta`
- `realized_vol`
- `vol_risk_premium`
- `vol_of_vol`

## validation checklist
- pricing residual by tenor, moneyness, and liquidity bucket.
- surface smoothness and no-arbitrage consistency checks.
- greek exposure concentration and hedge tracking error.
- stress outcomes under volatility spikes and gap-risk events.
- term-structure shape stability during stress windows
- vega and volga concentration under jump scenarios

## release controls
- enforce per-book greek limits and rehedge thresholds.
- enforce model fallback when calibration fails or destabilizes.
- enforce event-risk reductions before scheduled macro releases.

## delivery package
- objective, mandate constraints, and benchmark definition
- data lineage, assumptions, and preprocessing decisions
- model or process specification with parameter settings
- diagnostic results, stress tests, and failure analysis
- production rollout, fallback criteria, and ownership

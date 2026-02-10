# Dispersion Correlation Arbitrage playbook

## mission
Run dispersion correlation arbitrage workflows for relative-value dislocations, hedge slippage, and convergence uncertainty with reproducible diagnostics and controlled release criteria.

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
- `spread_value`
- `hedge_ratio`
- `zscore`

## validation checklist
- pricing residual by tenor, moneyness, and liquidity bucket.
- surface smoothness and no-arbitrage consistency checks.
- greek exposure concentration and hedge tracking error.
- stress outcomes under volatility spikes and gap-risk events.
- convergence-half-life instability and hedge-ratio drift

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

# Tail Risk Hedging playbook

## mission
Run tail risk hedging workflows for exposure aggregation, limit management, and scenario-loss resilience with reproducible diagnostics and controlled release criteria.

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
- `gross_exposure`
- `net_exposure`
- `var_95`
- `expected_shortfall_97_5`
- `stress_loss`
- `limit_breach_count`

## validation checklist
- pricing residual by tenor, moneyness, and liquidity bucket.
- surface smoothness and no-arbitrage consistency checks.
- greek exposure concentration and hedge tracking error.
- stress outcomes under volatility spikes and gap-risk events.
- limit-breach clustering by desk and strategy
- scenario-loss tail behavior under correlated shocks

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

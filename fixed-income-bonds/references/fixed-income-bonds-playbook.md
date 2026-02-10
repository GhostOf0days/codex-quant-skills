# Fixed Income Bonds playbook

## mission
Run fixed income bonds workflows for curve construction, duration-convexity risk, and spread decomposition with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `portfolio_name`
- `weight`
- `benchmark_weight`
- `return`
- `benchmark_return`
- `turnover`
- `transaction_cost_bps`
- `yield_to_maturity`
- `duration`
- `convexity`
- `credit_spread_bps`

## validation checklist
- active-risk attribution by factor, sector, and region.
- tracking-error drift and benchmark mismatch diagnostics.
- turnover concentration and implementation-cost drag.
- scenario outcomes for correlated drawdown events.
- curve-fit stability across tenors
- duration and spread shocks under liquidity stress

## release controls
- enforce concentration, leverage, and liquidity constraints.
- enforce turnover caps and rebalance cooldown windows.
- enforce benchmark and mandate compliance checks.

## delivery package
- objective, mandate constraints, and benchmark definition
- data lineage, assumptions, and preprocessing decisions
- model or process specification with parameter settings
- diagnostic results, stress tests, and failure analysis
- production rollout, fallback criteria, and ownership

# Portfolio Algorithmic Trading playbook

## mission
Run portfolio algorithmic trading workflows for allocation constraints, tracking-error control, and turnover discipline with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `portfolio_name`
- `weight`
- `benchmark_weight`
- `return`
- `benchmark_return`
- `turnover`
- `transaction_cost_bps`
- `active_weight`
- `tracking_error`

## validation checklist
- active-risk attribution by factor, sector, and region.
- tracking-error drift and benchmark mismatch diagnostics.
- turnover concentration and implementation-cost drag.
- scenario outcomes for correlated drawdown events.
- active-risk attribution by factor and sector
- turnover concentration and capacity drag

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

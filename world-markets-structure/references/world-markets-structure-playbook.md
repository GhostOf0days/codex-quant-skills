# World Markets Structure playbook

## mission
Run world markets structure workflows for world and markets workflows in production trading systems with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `portfolio_name`
- `weight`
- `benchmark_weight`
- `return`
- `benchmark_return`
- `turnover`
- `transaction_cost_bps`

## validation checklist
- active-risk attribution by factor, sector, and region.
- tracking-error drift and benchmark mismatch diagnostics.
- turnover concentration and implementation-cost drag.
- scenario outcomes for correlated drawdown events.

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

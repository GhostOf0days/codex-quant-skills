# Portfolio Construction playbook

## mission
Construct implementable portfolios that balance alpha, risk, and transaction costs.

## required input schema
- `timestamp`
- `asset`
- `alpha_score`
- `weight`
- `benchmark_weight`
- `turnover`
- `impact_cost_bps`

## validation checklist
- active risk attribution and factor exposure drift.
- turnover and impact cost decomposition.
- liquidity utilization and capacity diagnostics.
- rebalance stability under small signal perturbations.
- mandate compliance exception rate.

## release controls
- enforce hard exposure, turnover, and liquidity bounds.
- enforce compliance checks before order generation.
- enforce fallback allocation on optimizer failure.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

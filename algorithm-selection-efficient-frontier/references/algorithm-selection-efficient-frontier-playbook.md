# Algorithm Selection Efficient Frontier playbook

## mission
Select execution algorithms using a quantitative cost-risk frontier and order-context features.

## required input schema
- `timestamp`
- `order_id`
- `algorithm_name`
- `expected_cost_bps`
- `expected_risk_bps`
- `realized_cost_bps`
- `realized_risk_bps`

## validation checklist
- frontier stability across regimes and volatility states.
- selection hit rate versus ex-post best algorithm choice.
- utility regret distribution by order category.
- cost and risk forecast calibration errors.
- policy drift after structural market changes.

## release controls
- enforce conservative fallback algorithm on missing features.
- enforce guardrails for extreme volatility and illiquidity.
- enforce periodic model review and challenger testing.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

# Greek Scenario Risk Attribution playbook

## mission
Attribute option risk and pnl under deterministic greek and scenario decomposition frameworks.

## required input schema
- `timestamp`
- `book_id`
- `delta_pnl`
- `gamma_pnl`
- `vega_pnl`
- `theta_pnl`
- `residual_pnl`
- `scenario_loss`

## validation checklist
- greek attribution completeness and residual error rate.
- scenario pnl explainability by factor bucket.
- nonlinear interaction contribution under stress.
- greek concentration and limit utilization trends.
- daily reconciliation between modeled and realized pnl.

## release controls
- enforce residual attribution tolerance limits.
- enforce scenario coverage standards for governance reviews.
- enforce escalation on repeated unexplained pnl.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

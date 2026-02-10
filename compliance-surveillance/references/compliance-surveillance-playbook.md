# Compliance Surveillance playbook

## mission
Run compliance surveillance workflows for policy controls, alert triage, and audit-grade evidence trails with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `portfolio_name`
- `pnl`
- `gross_exposure`
- `net_exposure`
- `var_95`
- `expected_shortfall_97_5`
- `limit_breach_count`
- `alert_count`
- `true_positive_rate`
- `false_positive_rate`
- `case_age_hours`

## validation checklist
- limit-breach frequency and concentration by strategy and desk.
- tail-risk evolution across volatility and liquidity regimes.
- scenario-loss decomposition by factor and instrument class.
- control effectiveness and incident-response latency.
- alert precision and recall drift after rule updates
- case resolution latency versus escalation thresholds

## release controls
- enforce hard and soft limits with automated blocking paths.
- enforce intraday breach escalation and documented owner actions.
- enforce independent model and control validation cadences.

## delivery package
- objective, mandate constraints, and benchmark definition
- data lineage, assumptions, and preprocessing decisions
- model or process specification with parameter settings
- diagnostic results, stress tests, and failure analysis
- production rollout, fallback criteria, and ownership

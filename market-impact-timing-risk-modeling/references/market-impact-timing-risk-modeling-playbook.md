# Market Impact Timing Risk Modeling playbook

## mission
Model market impact and timing risk to optimize execution horizon and urgency settings.

## required input schema
- `timestamp`
- `order_id`
- `order_size`
- `expected_impact_bps`
- `realized_impact_bps`
- `timing_risk_bps`
- `horizon_minutes`

## validation checklist
- impact coefficient stability by venue and volatility regime.
- timing-risk tail behavior across horizon choices.
- cost-risk frontier drift over rolling windows.
- forecast error between expected and realized implementation shortfall.
- capacity sensitivity under order-size scaling.

## release controls
- enforce horizon limits for high-volatility sessions.
- enforce recalibration cadence for impact parameters.
- enforce fallback urgency profile on model instability.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

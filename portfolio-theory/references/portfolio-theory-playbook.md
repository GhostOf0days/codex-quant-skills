# Portfolio Theory playbook

## mission
Apply portfolio theory to derive robust allocation principles and theoretical risk-return diagnostics.

## required input schema
- `timestamp`
- `asset`
- `expected_return`
- `volatility`
- `covariance_value`
- `weight`
- `marginal_risk`

## validation checklist
- efficient-frontier stability under parameter perturbation.
- marginal contribution to risk by asset and factor.
- concentration and diversification diagnostics.
- implied-versus-realized risk-premium divergence.
- constraint shadow-price interpretation.

## release controls
- enforce covariance regularization and robustness checks.
- enforce limits on unstable frontier points.
- enforce interpretation checks before production use.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

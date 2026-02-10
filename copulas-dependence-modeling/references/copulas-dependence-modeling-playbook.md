# Copulas Dependence Modeling playbook

## mission
Build and validate copula dependence models for joint-tail risk measurement and stress scenario generation.

## required input schema
- `timestamp`
- `portfolio_id`
- `variable_one`
- `variable_two`
- `copula_family`
- `copula_parameter`
- `tail_dependence_estimate`
- `log_likelihood`
- `regime_label`

## validation checklist
- verify pseudo-observation construction and marginal fit quality.
- verify likelihood ranking across candidate families.
- verify upper and lower tail dependence versus realized extremes.
- verify parameter stability over rolling windows.
- verify stress scenarios preserve target dependence structure.

## release controls
- enforce minimum likelihood improvement over baseline correlation model.
- enforce parameter stability bounds and recalibration triggers.
- enforce escalation when tail-fit error exceeds thresholds.

## delivery package
- objective and dependence hypotheses
- data lineage and marginal modeling assumptions
- copula selection and calibration results
- validation and stress outcomes
- production controls, ownership, and rollback path

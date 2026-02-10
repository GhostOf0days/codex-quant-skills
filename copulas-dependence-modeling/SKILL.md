---
name: copulas-dependence-modeling
description: "Copulas dependence modeling workflows for multivariate tail-dependence estimation, stress-path generation, and portfolio risk aggregation under non-linear dependence. use when tasks involve gaussian, t, or archimedean copula fitting, copula-based scenario generation, or production dependence-risk controls."
---

# Copulas Dependence Modeling
## objective
Model cross-asset dependence beyond linear correlation using calibrated copulas and scenario validation.

## workflow
1. define variable universe, marginal models, and sampling horizon.
2. transform marginals to pseudo-observations with rank-consistent preprocessing.
3. fit candidate copula families and compare likelihood plus tail metrics.
4. generate dependence-preserving scenarios and validate stress behavior.
5. deploy only when tail validation and stability checks remain within thresholds.

## required validation
- in-sample and out-of-sample log-likelihood stability by copula family.
- tail co-exceedance fit versus realized joint tail events.
- parameter drift across rolling calibration windows.
- rank-dependence consistency under regime changes.
- scenario coverage for extreme joint moves.

## risk controls
- enforce parameter-bound and convergence-failure gates.
- enforce challenger-model comparison before production release.
- enforce fallback dependence model during calibration instability.

## outputs
- run `python scripts/copulas_dependence_modeling_validation.py input.csv --output validation.json` and keep the json artifact.
- write an implementation memo using `references/copulas-dependence-modeling-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/copulas_dependence_modeling_validation.py` for deterministic validation.
- use `references/copulas-dependence-modeling-playbook.md` for the domain checklist and delivery structure.

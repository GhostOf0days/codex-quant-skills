---
name: experiment-tracking
description: "Experiment Tracking workflows for quantitative research, implementation, and production controls. use when tasks involve experiment and tracking workflows in production trading systems."
---

# Experiment Tracking
## objective
Execute experiment tracking work with reproducible research, explicit controls, and deployable outputs.

## workflow
1. define assumptions, governing equations, and boundary conditions.
2. estimate parameters with reproducible calibration settings.
3. validate residual structure, numerical stability, and convergence behavior.
4. stress model behavior across regime changes and parameter perturbations.
5. release only when out-of-sample accuracy and stability remain within limits.

## required diagnostics
- residual diagnostics and autocorrelation by horizon.
- parameter stability across rolling and expanding windows.
- numerical convergence behavior and solver tolerance sensitivity.
- forecast calibration and distributional fit checks.

## risk controls
- enforce parameter-bound and convergence-failure safeguards.
- enforce rollback to baseline models on instability.
- enforce monitoring for drift and structural-break detection.

## outputs
- run `python scripts/experiment_tracking_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/experiment-tracking-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/experiment_tracking_diagnostics.py` for deterministic diagnostics.
- use `references/experiment-tracking-playbook.md` for the domain-specific checklist and delivery structure.

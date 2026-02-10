---
name: brownian-motion-processes
description: "Brownian Motion Processes workflows for quantitative research, implementation, and production controls. use when tasks involve diffusion paths, variance scaling, and stopping-time behavior."
---

# Brownian Motion Processes
## objective
Execute brownian motion processes work with reproducible research, explicit controls, and deployable outputs.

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
- increment independence and variance scaling diagnostics
- pathwise stability under random-seed variation

## risk controls
- enforce parameter-bound and convergence-failure safeguards.
- enforce rollback to baseline models on instability.
- enforce monitoring for drift and structural-break detection.

## outputs
- run `python scripts/brownian_motion_processes_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/brownian-motion-processes-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/brownian_motion_processes_diagnostics.py` for deterministic diagnostics.
- use `references/brownian-motion-processes-playbook.md` for the domain-specific checklist and delivery structure.

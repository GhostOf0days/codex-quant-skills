---
name: natural-language-processing
description: "Natural Language Processing workflows for quantitative research, implementation, and production controls. use when tasks involve text normalization, signal extraction, and event-time alignment."
---

# Natural Language Processing
## objective
Execute natural language processing work with reproducible research, explicit controls, and deployable outputs.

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
- label leakage from post-event text revisions
- signal decay relative to release timestamps

## risk controls
- enforce parameter-bound and convergence-failure safeguards.
- enforce rollback to baseline models on instability.
- enforce monitoring for drift and structural-break detection.

## outputs
- run `python scripts/natural_language_processing_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/natural-language-processing-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/natural_language_processing_diagnostics.py` for deterministic diagnostics.
- use `references/natural-language-processing-playbook.md` for the domain-specific checklist and delivery structure.

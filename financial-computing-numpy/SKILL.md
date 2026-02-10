---
name: financial-computing-numpy
description: "NumPy financial computing workflows for vectorized pricing, simulation, and large-scale matrix analytics in quant research. use when tasks require high-throughput array computation for returns, risk, optimization, or Monte Carlo experiments."
---

# Financial Computing Numpy
## objective
Implement vectorized numerical pipelines for finance with strict correctness and performance diagnostics.

## workflow
1. define array shapes, broadcasting rules, and memory layout assumptions.
2. implement vectorized transforms for returns, covariances, and scenario matrices.
3. validate numerical accuracy against reference scalar implementations.
4. benchmark throughput and memory allocation under large workloads.
5. promote only after stability checks across edge-case numerical regimes.

## required diagnostics
- broadcasting correctness and shape invariants across modules.
- floating-point error growth under long-horizon operations.
- covariance and factor decomposition stability diagnostics.
- vectorized-versus-scalar output parity checks.
- performance profile by array size and dtype.

## risk controls
- enforce finite-value checks after each transform stage.
- enforce deterministic random-state handling for simulations.
- enforce numerical tolerance gates before deployment.

## outputs
- run `python scripts/financial_computing_numpy_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/financial-computing-numpy-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/financial_computing_numpy_diagnostics.py` for deterministic diagnostics.
- use `references/financial-computing-numpy-playbook.md` for the domain checklist and delivery structure.

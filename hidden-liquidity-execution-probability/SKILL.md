---
name: hidden-liquidity-execution-probability
description: "Hidden liquidity execution probability workflows for estimating dark and non-displayed fill likelihood, routing confidence, and adverse-selection risk. use when tasks involve deciding when to seek hidden liquidity or cross venues."
---

# Hidden Liquidity Execution Probability
## objective
Estimate hidden-liquidity execution probability and route orders with toxicity-aware controls.

## workflow
1. define candidate venues and hidden-liquidity access logic.
2. build execution-probability features from queue, prints, and venue states.
3. estimate fill probability and expected adverse-selection cost.
4. compare hidden-liquidity routes to lit fallback alternatives.
5. deploy only when expected value remains positive after delay risk.

## required diagnostics
- fill-probability calibration by venue and time bucket.
- adverse-selection rate conditional on hidden fills.
- latency-to-fill impact on expected opportunity cost.
- route-level false-positive and false-negative fill signals.
- execution quality drift after venue microstructure changes.

## risk controls
- enforce minimum probability threshold before hidden route selection.
- enforce venue toxicity caps and fallback to lit execution.
- enforce monitoring alerts for rapid fill-quality degradation.

## outputs
- run `python scripts/hidden_liquidity_execution_probability_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/hidden-liquidity-execution-probability-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/hidden_liquidity_execution_probability_diagnostics.py` for deterministic diagnostics.
- use `references/hidden-liquidity-execution-probability-playbook.md` for the domain checklist and delivery structure.

---
name: implementation-shortfall-adaptive-execution
description: "Implementation shortfall and adaptive execution workflows for minimizing total execution cost under dynamic market conditions. use when tasks involve IS benchmarking, adaptive pace control, and real-time urgency adjustment."
---

# Implementation Shortfall Adaptive Execution
## objective
Optimize implementation shortfall with adaptive execution controls that react to liquidity and volatility shifts.

## workflow
1. define arrival benchmark and acceptable tracking error to decision price.
2. estimate shortfall decomposition and adaptive urgency triggers.
3. adjust participation pace from real-time liquidity and volatility signals.
4. compare adaptive policy to static schedules under stress scenarios.
5. deploy only when net shortfall improves after all costs and risks.

## required diagnostics
- implementation shortfall decomposition into impact and timing components.
- adaptive-trigger hit quality and false-adjustment rate.
- shortfall improvement versus static benchmark schedules.
- completion risk by urgency band and market regime.
- cost drift after volatility and spread shocks.

## risk controls
- enforce max urgency escalation and max participation caps.
- enforce fallback static schedule on signal degradation.
- enforce kill-switch on benchmark feed inconsistency.

## outputs
- run `python scripts/implementation_shortfall_adaptive_execution_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/implementation-shortfall-adaptive-execution-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/implementation_shortfall_adaptive_execution_diagnostics.py` for deterministic diagnostics.
- use `references/implementation-shortfall-adaptive-execution-playbook.md` for the domain checklist and delivery structure.

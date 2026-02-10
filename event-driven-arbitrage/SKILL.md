---
name: event-driven-arbitrage
description: "Event-driven arbitrage workflows for merger spreads, special-situation pricing, and catalyst-dependent convergence risk. use when tasks involve corporate-action event books with probabilistic deal outcomes."
---

# Event Driven Arbitrage
## objective
Trade event-driven spreads with explicit deal-probability and break-risk diagnostics.

## workflow
1. define event universe, catalyst timeline, and payoff states.
2. estimate deal-completion probabilities and break outcomes.
3. price spread fair value under scenario-weighted cash flows.
4. stress spread under timeline delays and regulatory shocks.
5. deploy only when expected value and tail risk satisfy constraints.

## required diagnostics
- spread-implied probability versus model probability divergence.
- timeline-slip sensitivity on annualized spread return.
- break-risk contribution to downside distribution.
- event outcome calibration across historical cohorts.
- position-level jump-risk concentration diagnostics.

## risk controls
- enforce catalyst and sector concentration limits.
- enforce hard stop rules on adverse event updates.
- enforce liquidity screens for exit feasibility under stress.

## outputs
- run `python scripts/event_driven_arbitrage_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/event-driven-arbitrage-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/event_driven_arbitrage_diagnostics.py` for deterministic diagnostics.
- use `references/event-driven-arbitrage-playbook.md` for the domain checklist and delivery structure.

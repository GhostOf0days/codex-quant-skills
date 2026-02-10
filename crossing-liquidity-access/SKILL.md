---
name: crossing-liquidity-access
description: "Crossing liquidity access workflows for midpoint and crossing-session execution with leakage-aware routing. use when tasks involve crossing networks, midpoint matching, and dark-lit allocation decisions."
---

# Crossing Liquidity Access
## objective
Access crossing liquidity efficiently while controlling leakage and opportunity cost.

## workflow
1. define crossing venue eligibility and order suitability rules.
2. estimate midpoint fill probability and expected waiting cost.
3. allocate flow between crossing and lit venues by expected value.
4. stress crossing access under fragmented and toxic conditions.
5. deploy only when crossing contribution is net positive and stable.

## required diagnostics
- midpoint fill quality versus lit alternatives.
- crossing wait-time and missed-opportunity cost.
- leakage proxy behavior around crossing attempts.
- venue-level toxicity and reject-rate trends.
- net execution improvement by order class.

## risk controls
- enforce max crossing wait-time before lit fallback.
- enforce venue toxicity thresholds and exclusions.
- enforce auditable routing rationale for compliance.

## outputs
- run `python scripts/crossing_liquidity_access_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/crossing-liquidity-access-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/crossing_liquidity_access_diagnostics.py` for deterministic diagnostics.
- use `references/crossing-liquidity-access-playbook.md` for the domain checklist and delivery structure.

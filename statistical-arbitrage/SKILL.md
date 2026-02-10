---
name: statistical-arbitrage
description: "Statistical Arbitrage workflows for quantitative research, implementation, and production controls. use when tasks involve cointegration spreads, hedge-ratio stability, and convergence timing."
---

# Statistical Arbitrage
## objective
Execute statistical arbitrage work with reproducible research, explicit controls, and deployable outputs.

## workflow
1. define hypothesis, trade horizon, and capital-allocation constraints.
2. build leak-safe features and align targets to executable decision times.
3. estimate signal edge, turnover impact, and capacity limits.
4. stress performance across volatility, liquidity, and crowding regimes.
5. promote only when net performance remains robust after full trading costs.

## required diagnostics
- signal monotonicity, decay profile, and hit-rate stability.
- capacity stress from participation growth and liquidity depletion.
- regime dependency and edge persistence after parameter shifts.
- cost-adjusted performance versus naive and benchmark alternatives.
- cointegration breakdown and half-life drift across regimes
- borrow, financing, and short-availability stress

## risk controls
- enforce gross and net exposure ceilings by strategy and instrument.
- enforce concentration and turnover caps to prevent capacity overload.
- enforce deactivation triggers for edge decay and drawdown breaches.

## outputs
- run `python scripts/statistical_arbitrage_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/statistical-arbitrage-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/statistical_arbitrage_diagnostics.py` for deterministic diagnostics.
- use `references/statistical-arbitrage-playbook.md` for the domain-specific checklist and delivery structure.

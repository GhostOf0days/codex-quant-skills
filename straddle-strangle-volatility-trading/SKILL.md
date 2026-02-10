---
name: straddle-strangle-volatility-trading
description: "Straddle and strangle volatility trading workflows for directional-agnostic volatility views, event-driven repricing, and convexity management. use when tasks involve long/short volatility structures around catalysts."
---

# Straddle Strangle Volatility Trading
## objective
Design and monitor straddle/strangle volatility trades with convexity and theta controls.

## workflow
1. define event thesis, holding horizon, and volatility view.
2. select strikes and expiries for straddle or strangle structures.
3. quantify convexity, theta decay, and break-even ranges.
4. stress scenarios for vol crush, gap moves, and skew shifts.
5. deploy only when expected move justifies premium and carry costs.

## required diagnostics
- expected-move versus implied-move gap analysis.
- gamma and theta tradeoff by days-to-expiry.
- volatility crush impact after scheduled events.
- break-even attainment probability from historical distributions.
- liquidity and slippage impact on net expectancy.

## risk controls
- enforce maximum premium-at-risk per event.
- enforce time-stop and loss-stop rules around theta decay.
- enforce position sizing caps during elevated implied vol.

## outputs
- run `python scripts/straddle_strangle_volatility_trading_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/straddle-strangle-volatility-trading-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/straddle_strangle_volatility_trading_diagnostics.py` for deterministic diagnostics.
- use `references/straddle-strangle-volatility-trading-playbook.md` for the domain checklist and delivery structure.

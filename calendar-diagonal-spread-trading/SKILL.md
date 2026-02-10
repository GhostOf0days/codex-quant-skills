---
name: calendar-diagonal-spread-trading
description: "Calendar and diagonal spread trading workflows for term-structure and skew-aware options positioning across maturities. use when tasks involve time-spread structures and maturity-relative volatility views."
---

# Calendar Diagonal Spread Trading
## objective
Trade calendar and diagonal spreads with term-structure diagnostics and carry controls.

## workflow
1. define maturity view and strike-selection logic for spread construction.
2. build calendar or diagonal structures with target greek profile.
3. quantify carry, theta, and term-vol spread exposures.
4. stress against surface twists, spot moves, and vol crush.
5. deploy only when expected carry-adjusted edge is positive.

## required diagnostics
- term-vol spread zscore and persistence metrics.
- theta carry versus vega risk decomposition.
- surface-twist sensitivity for calendar legs.
- legging slippage impact on net spread edge.
- post-event repricing behavior by maturity pair.

## risk controls
- enforce max vega concentration by expiry bucket.
- enforce per-structure stop criteria on term spread breaks.
- enforce liquidity minimums for each leg.

## outputs
- run `python scripts/calendar_diagonal_spread_trading_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/calendar-diagonal-spread-trading-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/calendar_diagonal_spread_trading_diagnostics.py` for deterministic diagnostics.
- use `references/calendar-diagonal-spread-trading-playbook.md` for the domain checklist and delivery structure.

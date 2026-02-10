---
name: volatility-skew-term-structure-trading
description: "Volatility Skew Term Structure Trading workflows for relative-volatility positioning across strikes and maturities, including skew dislocations and term-structure mean reversion. use when tasks involve volatility spread construction, skew/term diagnostics, vega-risk balancing, or production monitoring of volatility-relative-value books."
---

# Volatility Skew Term Structure Trading
## objective
Execute volatility-relative-value workflows with robust surface diagnostics and vega-aware risk controls.

## workflow
1. define vol-view hypothesis across skew and term dimensions.
2. build strike-tenor spread structures with balanced greek exposures.
3. compute skew and term dislocation metrics versus historical baselines.
4. stress position behavior under parallel and non-parallel surface shocks.
5. release only when carry, convexity, and liquidity risks are controlled.

## required diagnostics
- skew percentile and zscore by maturity bucket.
- term-structure slope and curvature stability.
- vega concentration across strike and tenor nodes.
- realized-versus-implied spread persistence.
- execution slippage impact on net vol edge.

## risk controls
- enforce vega and volga concentration limits.
- enforce term-bucket exposure caps and stop thresholds.
- enforce liquidity filters for wide or stale vol quotes.

## outputs
- run `python scripts/volatility_skew_term_structure_trading_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/volatility-skew-term-structure-trading-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/volatility_skew_term_structure_trading_diagnostics.py` for deterministic diagnostics.
- use `references/volatility-skew-term-structure-trading-playbook.md` for the domain checklist and delivery structure.

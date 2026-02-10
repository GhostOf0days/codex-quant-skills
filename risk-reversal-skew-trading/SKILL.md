---
name: risk-reversal-skew-trading
description: "Risk reversal and skew trading workflows for relative-value positioning across put-call skew and forward-looking downside pricing. use when tasks involve skew dislocations, risk-reversal construction, and skew mean reversion."
---

# Risk Reversal Skew Trading
## objective
Trade skew dislocations with risk-reversal structures and controlled vega/delta exposure.

## workflow
1. define skew thesis by underlier, maturity, and regime context.
2. construct risk-reversal legs with target delta and vega profile.
3. measure skew deviation against historical and cross-asset baselines.
4. stress against spot jumps, skew twists, and vol surface shifts.
5. deploy only when skew edge survives implementation and carry costs.

## required diagnostics
- skew zscore and percentile dynamics over rolling windows.
- carry and convexity contribution to risk-reversal pnl.
- cross-maturity skew consistency and basis risks.
- vega concentration and delta drift after spot shocks.
- net edge after slippage and funding adjustments.

## risk controls
- enforce skew-entry bands and stop-out criteria.
- enforce vega and delta limits per maturity bucket.
- enforce de-risking when skew regime shifts break assumptions.

## outputs
- run `python scripts/risk_reversal_skew_trading_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/risk-reversal-skew-trading-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/risk_reversal_skew_trading_diagnostics.py` for deterministic diagnostics.
- use `references/risk-reversal-skew-trading-playbook.md` for the domain checklist and delivery structure.

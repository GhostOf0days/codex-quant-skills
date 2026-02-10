# Option Spreads Combinations playbook

## mission
Run multi-leg structure workflows for options spread design, greek targeting, and execution-aware risk control.

## required input schema
- `timestamp`
- `strategy_id`
- `structure_type`
- `underlier`
- `expiry`
- `net_premium`
- `max_gain`
- `max_loss`
- `delta`
- `gamma`
- `vega`
- `theta`
- `slippage_bps`

## validation checklist
- verify payoff envelope and breakeven calculations.
- verify max-loss, margin, and tail-gap behavior.
- verify greek profile stability under vol and skew changes.
- verify slippage impact from multi-leg execution sequencing.
- verify event-window behavior around earnings or macro releases.

## release controls
- enforce risk-defined structure constraints.
- enforce per-leg liquidity and open-interest minimums.
- enforce legging timeout and auto-cancel safeguards.

## delivery package
- objective and structure rationale
- data lineage and liquidity assumptions
- payoff and greek specification
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

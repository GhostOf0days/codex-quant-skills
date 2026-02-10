# Straddle Strangle Volatility Trading playbook

## mission
Design and monitor straddle/strangle volatility trades with convexity and theta controls.

## required input schema
- `timestamp`
- `underlier`
- `structure_type`
- `premium_paid`
- `expected_move_pct`
- `realized_move_pct`
- `pnl`

## validation checklist
- expected-move versus implied-move gap analysis.
- gamma and theta tradeoff by days-to-expiry.
- volatility crush impact after scheduled events.
- break-even attainment probability from historical distributions.
- liquidity and slippage impact on net expectancy.

## release controls
- enforce maximum premium-at-risk per event.
- enforce time-stop and loss-stop rules around theta decay.
- enforce position sizing caps during elevated implied vol.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

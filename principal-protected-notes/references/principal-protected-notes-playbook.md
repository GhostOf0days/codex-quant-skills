# Principal Protected Notes playbook

## mission
Run principal-protected note workflows with explicit payoff decomposition, issuer-risk controls, and hedge-performance diagnostics.

## required input schema
- `timestamp`
- `note_id`
- `underlier`
- `note_price`
- `bond_floor`
- `option_cost`
- `participation_rate`
- `issuer_spread_bps`
- `implied_vol`
- `delta`
- `gamma`
- `vega`
- `hedge_slippage_bps`

## validation checklist
- verify note value equals bond floor plus option sleeve plus fees.
- verify participation-rate behavior under vol and funding shifts.
- verify greek exposure aggregation and hedge capacity.
- verify issuer-spread sensitivity and capital-protection robustness.
- verify payout replication error under stress scenarios.

## release controls
- enforce maximum pricing error and hedge slippage limits.
- enforce issuer and underlier concentration limits.
- enforce escalation on volatility-surface instability.

## delivery package
- payoff specification and structuring constraints
- data lineage and calibration assumptions
- decomposition and hedge framework
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

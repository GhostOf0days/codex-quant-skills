# Cross Listing Arbitrage playbook

## mission
Capture cross-listing dislocations with robust parity, fx, and conversion-friction controls.

## required input schema
- `timestamp`
- `home_ticker`
- `foreign_ticker`
- `home_price`
- `foreign_price`
- `fx_rate`
- `parity_gap_bps`
- `conversion_cost_bps`

## validation checklist
- parity gap distribution by listing pair and session overlap.
- fx adjustment error impact on trade signals.
- conversion-fee and custody-friction sensitivity.
- dislocation half-life and execution-delay decay.
- post-trade convergence attribution by component.

## release controls
- enforce minimum net-edge threshold after all conversion costs.
- enforce inventory and settlement exposure limits by venue.
- enforce suspension rules during fx-feed divergence.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

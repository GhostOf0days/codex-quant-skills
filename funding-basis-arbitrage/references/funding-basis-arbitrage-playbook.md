# Funding Basis Arbitrage playbook

## mission
Trade funding and basis dislocations with carry decomposition and liquidation-risk controls.

## required input schema
- `timestamp`
- `asset`
- `spot_price`
- `futures_price`
- `perp_funding_rate`
- `basis_bps`
- `net_carry_bps`
- `pnl`

## validation checklist
- basis level and zscore by tenor and venue.
- implied-versus-realized funding differential error.
- carry decomposition after fee and borrow adjustments.
- liquidation-spike sensitivity of basis pnl.
- net edge persistence versus transfer latency.

## release controls
- enforce funding-exposure caps per venue and asset.
- enforce liquidation-risk circuit breakers.
- enforce transfer and collateral health checks before sizing.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

# Forex Carry playbook

## mission
Execute carry-focused FX portfolios with explicit funding, roll, and drawdown controls.

## required input schema
- `timestamp`
- `currency_pair`
- `carry_bps`
- `spot_return`
- `basis_bps`
- `position_size`
- `pnl`

## validation checklist
- carry yield persistence and decay by currency cohort.
- downside tail behavior during risk-off episodes.
- spot-versus-carry return decomposition consistency.
- funding spread and basis sensitivity diagnostics.
- turnover impact on net carry realization.

## release controls
- enforce crash-risk hedge triggers and stop rules.
- enforce exposure caps in fragile high-yield currencies.
- enforce policy-event risk reduction windows.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

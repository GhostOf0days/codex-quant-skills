# Onchain Alpha playbook

## mission
Generate and validate onchain-derived alpha with timestamp integrity and execution-aware evaluation.

## required input schema
- `timestamp`
- `asset`
- `onchain_feature`
- `signal_value`
- `forward_return`
- `execution_slippage_bps`
- `pnl`

## validation checklist
- feature decay and information half-life diagnostics.
- wallet-cohort concentration and crowding indicators.
- onchain-to-market timestamp alignment error metrics.
- cross-venue execution slippage on signal triggers.
- performance stability across chain congestion regimes.

## release controls
- enforce anti-leakage checks on event finality and reorg handling.
- enforce capacity and crowding limits for deployable size.
- enforce fallback behavior during chain-data outages.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

# Synthetic Positions Put Call Parity playbook

## mission
Run synthetic replication and parity workflows with explicit carry assumptions and robust residual controls.

## required input schema
- `timestamp`
- `underlier`
- `expiry`
- `strike`
- `call_price`
- `put_price`
- `spot_price`
- `risk_free_rate`
- `dividend_yield`
- `borrow_rate`
- `time_to_expiry_years`

## validation checklist
- verify parity residual calculation with full carry terms.
- verify synthetic-long and synthetic-short payoff equivalence.
- verify residual stability by maturity and moneyness.
- verify sensitivity to dividend and borrow shocks.
- verify liquidity filters for stale or crossed quotes.

## release controls
- enforce residual alert thresholds and persistence windows.
- enforce stale-input quarantine for rates and dividend feeds.
- enforce hedge-size caps when parity confidence degrades.

## delivery package
- objective and market conventions
- data lineage and adjustment logic
- parity model and residual definitions
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

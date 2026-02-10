# Volatility Skew Term Structure Trading playbook

## mission
Run volatility-relative-value workflows focused on skew and term dislocations with greek-balanced structure design.

## required input schema
- `timestamp`
- `underlier`
- `expiry`
- `strike`
- `implied_vol`
- `realized_vol`
- `skew_zscore`
- `term_slope`
- `delta`
- `vega`
- `volga`
- `trade_slippage_bps`

## validation checklist
- verify skew and term metrics against rolling baselines.
- verify vega and volga concentration within limits.
- verify scenario pnl under surface twists and jumps.
- verify carry profile versus realized-vol outcomes.
- verify execution quality and fill assumptions.

## release controls
- enforce node-level exposure and concentration limits.
- enforce stop and de-risk conditions on surface regime breaks.
- enforce stale-quote and wide-market filters.

## delivery package
- objective and volatility thesis
- data lineage and interpolation assumptions
- structure design and greek targets
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

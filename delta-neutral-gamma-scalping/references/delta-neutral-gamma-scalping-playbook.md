# Delta Neutral Gamma Scalping playbook

## mission
Run delta-neutral gamma-scalping workflows with explicit hedge rules, pnl decomposition, and execution-cost controls.

## required input schema
- `timestamp`
- `book_id`
- `underlier_price`
- `position_delta`
- `position_gamma`
- `position_vega`
- `position_theta`
- `hedge_quantity`
- `hedge_price`
- `hedge_slippage_bps`
- `realized_vol`
- `implied_vol`
- `pnl`

## validation checklist
- verify delta band compliance across intraday windows.
- verify hedge error and hedge slippage decomposition.
- verify gamma capture versus theta decay attribution.
- verify realized-versus-implied spread effect on outcomes.
- verify resilience under jump and gap scenarios.

## release controls
- enforce hard delta and hedge-latency limits.
- enforce turnover and cost ceilings for hedge trades.
- enforce fallback execution policy during venue degradation.

## delivery package
- objective and hedge policy
- data lineage and greeks calculation assumptions
- hedge algorithm and neutrality bands
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

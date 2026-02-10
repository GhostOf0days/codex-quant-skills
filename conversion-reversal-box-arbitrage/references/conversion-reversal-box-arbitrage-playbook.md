# Conversion Reversal Box Arbitrage playbook

## mission
Run options financing-arbitrage workflows for conversion, reversal, and box structures with net-edge and execution-risk controls.

## required input schema
- `timestamp`
- `underlier`
- `expiry`
- `strike_low`
- `strike_high`
- `call_low`
- `put_low`
- `call_high`
- `put_high`
- `spot_price`
- `borrow_rate`
- `risk_free_rate`
- `transaction_cost_bps`

## validation checklist
- verify conversion and reversal valuation consistency.
- verify box-spread implied rate against benchmark financing.
- verify net-edge calculation after all explicit costs.
- verify sensitivity to borrow and dividend assumptions.
- verify execution feasibility under spread and latency stress.

## release controls
- enforce minimum expected edge and maximum slippage thresholds.
- enforce time-synchronized quote requirements across legs.
- enforce deactivation on persistent stale-book conditions.

## delivery package
- objective and arbitrage structure definitions
- data lineage and carry conventions
- implied-rate and net-edge model
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

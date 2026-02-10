# Zero Knowledge Proofs playbook

## mission
Run zero knowledge proofs workflows for proof-generation latency, verifier correctness, and privacy guarantees with reproducible diagnostics and controlled release criteria.

## required input schema
- `timestamp`
- `instrument`
- `signal_value`
- `forward_return`
- `position_size`
- `pnl`
- `turnover`
- `gross_exposure`
- `proof_size_bytes`
- `proof_latency_ms`
- `verify_latency_ms`
- `failure_rate`

## validation checklist
- signal monotonicity, decay profile, and hit-rate stability.
- capacity stress from participation growth and liquidity depletion.
- regime dependency and edge persistence after parameter shifts.
- cost-adjusted performance versus naive and benchmark alternatives.
- proof validity under malformed witness data
- latency regression after circuit complexity changes

## release controls
- enforce gross and net exposure ceilings by strategy and instrument.
- enforce concentration and turnover caps to prevent capacity overload.
- enforce deactivation triggers for edge decay and drawdown breaches.

## delivery package
- objective, mandate constraints, and benchmark definition
- data lineage, assumptions, and preprocessing decisions
- model or process specification with parameter settings
- diagnostic results, stress tests, and failure analysis
- production rollout, fallback criteria, and ownership

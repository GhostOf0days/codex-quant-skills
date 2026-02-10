# Interdealer Dealer Client Markets playbook

## mission
Run venue-channel diagnostics for interdealer and dealer-to-client workflows with quote-quality, response-time, and fill-quality controls.

## required input schema
- `timestamp`
- `instrument`
- `venue_channel`
- `counterparty`
- `quote_spread_bps`
- `response_time_ms`
- `hit_ratio`
- `fill_rate`
- `reject_rate`
- `slippage_bps`
- `information_leak_score`

## validation checklist
- verify quote quality by venue channel and session.
- verify response-time drift and reject clustering by counterparty.
- verify hit-ratio stability under volatility and spread widening.
- verify slippage attribution against protocol type and urgency.
- verify information-leakage proxy metrics around rfq bursts.

## release controls
- enforce channel-level guardrails for latency and reject rate.
- enforce escalation when quote-quality degradation persists.
- enforce fallback routing for channel outages or toxicity spikes.

## delivery package
- objective, market channels, and benchmark definition
- data lineage and protocol assumptions
- routing or pricing logic specification
- diagnostics and stress outcomes
- rollout controls, ownership, and rollback path

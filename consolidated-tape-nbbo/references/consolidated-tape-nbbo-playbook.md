# Consolidated Tape NBBO playbook

## mission
Run consolidated tape and nbbo workflows with cross-venue reconciliation, latency diagnostics, and market-integrity controls.

## required input schema
- `timestamp`
- `symbol`
- `venue`
- `feed_source`
- `bid_price`
- `ask_price`
- `bid_size`
- `ask_size`
- `trade_price`
- `trade_size`
- `sip_latency_ms`
- `direct_latency_ms`

## validation checklist
- verify nbbo reconstruction matches protected-quote rules.
- verify locked and crossed state detection across sessions.
- verify trade-through detection against reconstructed nbbo bounds.
- verify stale-quote and missing-venue handling.
- verify sip versus direct latency drift and outliers.

## release controls
- enforce crossed-market and trade-through maximum thresholds.
- enforce feed-source quality gates before publication.
- enforce escalation paths for sustained reconciliation failures.

## delivery package
- objective and market-structure assumptions
- data lineage and normalization rules
- nbbo reconstruction and surveillance logic
- diagnostics and stress outcomes
- production controls, ownership, and rollback path

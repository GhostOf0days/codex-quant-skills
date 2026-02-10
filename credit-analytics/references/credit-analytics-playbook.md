# Credit Analytics playbook

## mission
Build issuer and curve analytics for credit spread behavior, basis dislocations, and migration risk monitoring.

## required input schema
- `timestamp`
- `issuer_id`
- `tenor_years`
- `bond_spread_bps`
- `cds_spread_bps`
- `curve_slope_bps`
- `curve_curvature_bps`
- `rating_score`
- `liquidity_score`

## validation checklist
- verify bond-cds basis calculations and sign conventions.
- verify curve metric consistency across tenors.
- verify migration signal stability by rating cohorts.
- verify spread outlier flags after liquidity adjustment.
- verify point-in-time alignment across data sources.

## release controls
- enforce liquidity and stale-quote filters before metric publication.
- enforce anomaly alerting for basis and spread jumps.
- enforce traceable issuer mapping and symbol history controls.

## delivery package
- objective and spread convention assumptions
- data lineage and issuer mapping logic
- analytics definitions and computation steps
- validation and regime analysis
- production controls, ownership, and rollback path

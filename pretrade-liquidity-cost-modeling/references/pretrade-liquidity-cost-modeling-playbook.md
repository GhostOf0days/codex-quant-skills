# Pretrade Liquidity Cost Modeling playbook

## mission
Estimate pre-trade cost and liquidity risk with robust forecast diagnostics.

## required input schema
- `timestamp`
- `order_id`
- `predicted_impact_bps`
- `predicted_timing_bps`
- `predicted_completion_prob`
- `liquidity_score`
- `realized_cost_bps`

## validation checklist
- pre-trade impact forecast error by size bucket.
- completion probability calibration by urgency tier.
- liquidity regime classification stability.
- expected-cost versus realized-cost tracking error.
- order difficulty score drift over time.

## release controls
- enforce confidence bounds on forecasted costs.
- enforce manual review for low-confidence predictions.
- enforce periodic model recalibration and challenger testing.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

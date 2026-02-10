# Arbitrage Free Derivatives Pricing playbook

## mission
Build arbitrage-free pricing pipelines with explicit carry conventions and control-ready valuation diagnostics.

## required input schema
- `timestamp`
- `product_id`
- `market_price`
- `model_price`
- `discount_factor`
- `forward_price`
- `valuation_error`

## validation checklist
- pricing residual by product, strike, and maturity.
- curve-consistency and forward-construction diagnostics.
- no-arbitrage violations count and severity trends.
- sensitivity reconciliation across greeks and finite differences.
- daily model-versus-market control exceptions.

## release controls
- enforce valuation tolerance thresholds per product class.
- enforce independent price verification and signoff workflow.
- enforce rollback to validated baseline model on control breach.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

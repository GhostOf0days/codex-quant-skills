# Covered Call Cash Secured Put Income playbook

## mission
Run premium-income option overlays with robust assignment, downside, and carry diagnostics.

## required input schema
- `timestamp`
- `underlier`
- `strategy_type`
- `premium_collected`
- `assignment_flag`
- `downside_return`
- `pnl`

## validation checklist
- premium yield and drawdown profile by moneyness bucket.
- assignment rate and post-assignment inventory impact.
- downside participation versus benchmark underlier returns.
- event-risk sensitivity around earnings and macro dates.
- net income after transaction and hedge costs.

## release controls
- enforce max downside exposure and concentration limits.
- enforce pre-event de-risking for high-gap-risk names.
- enforce assignment handling runbooks with borrowing checks.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

---
name: market-transparency-offhours
description: "Market Transparency Offhours workflows for lit versus off-exchange transparency, after-hours liquidity behavior, and reporting-lag diagnostics. use when tasks involve premarket or postmarket execution quality, off-market trade analysis, reporting delay monitoring, or market-structure governance around transparency."
---

# Market Transparency Offhours
## objective
Execute transparency and offhours microstructure workflows with measurable execution-quality and reporting-lag controls.

## workflow
1. define session taxonomy, benchmark definitions, and transparency metrics.
2. ingest lit and off-exchange trade and quote streams with accurate timestamps.
3. measure spread, depth, slippage, and reporting lag by session and venue type.
4. stress conditions with low-liquidity windows, volatility spikes, and venue fragmentation.
5. release only when transparency metrics and execution-quality controls remain stable.

## required diagnostics
- spread and depth deterioration between regular and offhours sessions.
- off-exchange share and reporting-delay behavior by instrument cohort.
- execution slippage versus benchmark by session and venue type.
- quote-trade dislocation frequency around low-liquidity windows.
- transparency metric drift across volatility regimes.

## risk controls
- enforce session-specific guardrails for slippage and liquidity thresholds.
- enforce alerts on reporting-delay spikes and quote-trade dislocations.
- enforce fallback routing when transparency quality degrades.

## outputs
- run `python scripts/market_transparency_offhours_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/market-transparency-offhours-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/market_transparency_offhours_diagnostics.py` for deterministic diagnostics.
- use `references/market-transparency-offhours-playbook.md` for the domain checklist and delivery structure.

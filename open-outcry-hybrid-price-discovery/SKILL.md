---
name: open-outcry-hybrid-price-discovery
description: "Open Outcry Hybrid Price Discovery workflows for comparing auction, specialist or dmm, and continuous electronic mechanisms used to set market prices on venues such as nyse and similar markets. use when tasks involve opening/closing auction price formation, call-versus-continuous matching analysis, or mechanism-specific execution and governance controls."
---

# Open Outcry Hybrid Price Discovery
## objective
Analyze and monitor market price formation across open outcry, auction, and hybrid electronic mechanisms.

## workflow
1. define mechanism taxonomy across opening auction, continuous matching, and close auction states.
2. align trade, quote, and imbalance data around mechanism transition timestamps.
3. measure price discovery quality across indicative, uncross, and continuous prices.
4. stress mechanism behavior under volatility spikes and liquidity withdrawal.
5. release only when mechanism diagnostics are stable and interpretable.

## required diagnostics
- opening and closing auction price efficiency versus post-auction reference.
- indicative-to-match price drift and imbalance sensitivity.
- mechanism transition slippage from auction uncross to continuous trading.
- quote depth recovery speed after auction events.
- volatility clustering by mechanism type.

## risk controls
- enforce mechanism-specific execution guardrails around opens and closes.
- enforce imbalance and volatility-triggered throttles for fragile sessions.
- enforce incident escalation on repeated uncross dislocations.

## outputs
- run `python scripts/open_outcry_hybrid_price_discovery_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/open-outcry-hybrid-price-discovery-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/open_outcry_hybrid_price_discovery_diagnostics.py` for deterministic diagnostics.
- use `references/open-outcry-hybrid-price-discovery-playbook.md` for the domain checklist and delivery structure.

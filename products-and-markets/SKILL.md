---
name: products-and-markets
description: "Products And Markets workflows for quantitative research, implementation, and production controls. use when tasks involve products and markets workflows in production trading systems."
---

# Products And Markets
## objective
Execute products and markets work with reproducible research, explicit controls, and deployable outputs.

## workflow
1. define objective function, constraints, and benchmark selection.
2. construct allocations with explicit cost and capacity assumptions.
3. attribute active return into factor, selection, and implementation terms.
4. stress portfolio under macro, liquidity, and concentration shocks.
5. rebalance only when expected benefit exceeds turnover and impact costs.

## required diagnostics
- active-risk attribution by factor, sector, and region.
- tracking-error drift and benchmark mismatch diagnostics.
- turnover concentration and implementation-cost drag.
- scenario outcomes for correlated drawdown events.

## risk controls
- enforce concentration, leverage, and liquidity constraints.
- enforce turnover caps and rebalance cooldown windows.
- enforce benchmark and mandate compliance checks.

## outputs
- run `python scripts/products_and_markets_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/products-and-markets-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/products_and_markets_diagnostics.py` for deterministic diagnostics.
- use `references/products-and-markets-playbook.md` for the domain-specific checklist and delivery structure.

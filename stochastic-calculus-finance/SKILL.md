---
name: stochastic-calculus-finance
description: "Stochastic calculus for finance workflows focused on arbitrage-free pricing, measure changes, and martingale-based valuation logic. use when tasks involve theoretical pricing derivations and risk-neutral framework validation."
---

# Stochastic Calculus Finance
## objective
Apply stochastic calculus theory to finance models with rigorous measure and martingale checks.

## workflow
1. define probability space, filtrations, and process assumptions.
2. derive pricing dynamics under physical and risk-neutral measures.
3. validate no-arbitrage conditions and martingale properties.
4. connect theoretical results to implementable pricing formulas.
5. approve model only after theorem assumptions are explicitly verified.

## required diagnostics
- martingale tests under chosen numeraire.
- measure-change consistency diagnostics.
- boundary-condition and transversality checks.
- analytical-versus-numerical valuation parity.
- assumption-violation impact analysis.

## risk controls
- enforce documented assumption checklist per model.
- enforce independent derivation review for production models.
- enforce downgrade path when assumptions fail empirically.

## outputs
- run `python scripts/stochastic_calculus_finance_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/stochastic-calculus-finance-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/stochastic_calculus_finance_diagnostics.py` for deterministic diagnostics.
- use `references/stochastic-calculus-finance-playbook.md` for the domain checklist and delivery structure.

---
name: conversion-reversal-box-arbitrage
description: "Conversion Reversal Box Arbitrage workflows for options financing arbitrage, synthetic borrowing/lending extraction, and structure-consistency monitoring across calls, puts, and underlier legs. use when tasks involve conversion/reversal pricing, box-spread implied rate analysis, or production controls for low-latency options arbitrage execution."
---

# Conversion Reversal Box Arbitrage
## objective
Execute options financing-arbitrage workflows with robust mispricing diagnostics and execution-risk controls.

## workflow
1. define structure universe, carry conventions, and execution constraints.
2. compute conversion, reversal, and box values with full fee and borrow adjustments.
3. derive implied financing rates and compare against benchmark funding curves.
4. stress edge durability under spread widening, legging risk, and rate shocks.
5. release only when net edge remains positive after realistic implementation costs.

## required diagnostics
- implied-rate dispersion versus benchmark curves.
- conversion and reversal residual behavior by expiry.
- box-pricing consistency and no-arbitrage violations.
- edge decay from spreads, borrow, and execution latency.
- legging-risk impact on realized arbitrage capture.

## risk controls
- enforce minimum net-edge threshold after costs.
- enforce hard limits on legging latency and fill asymmetry.
- enforce kill-switch triggers on quote staleness and data divergence.

## outputs
- run `python scripts/conversion_reversal_box_arbitrage_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/conversion-reversal-box-arbitrage-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/conversion_reversal_box_arbitrage_diagnostics.py` for deterministic diagnostics.
- use `references/conversion-reversal-box-arbitrage-playbook.md` for the domain checklist and delivery structure.

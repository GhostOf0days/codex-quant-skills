---
name: fpga-engineering
description: "FPGA engineering workflows for hand-tuned low-latency hardware datapaths in feed handling, book building, and order-entry acceleration. use when tasks involve rtl-level timing closure, deterministic nanosecond pipelines, and production trading hardware controls."
---

# FPGA Engineering
## objective
Engineer ultra-low-latency FPGA datapaths for live trading with deterministic timing and fail-safe controls.

## workflow
1. define packet-to-decision latency budget and interface protocols.
2. implement rtl datapaths for decode, normalization, and decision logic.
3. close timing across pvt corners and route congestion scenarios.
4. validate functional correctness against software golden models.
5. promote bitstreams only after deterministic latency and recovery tests.

## required diagnostics
- timing slack distribution across top critical paths.
- packet-to-order latency histogram at p50/p99/p999.
- resource-utilization headroom by logic block type.
- functional mismatch rate versus software reference.
- replay and failover recovery latency metrics.

## risk controls
- enforce timing-closure margin thresholds before release.
- enforce checksum and protocol conformance gates.
- enforce rollback bitstream and hot-swap procedures.

## outputs
- run `python scripts/fpga_engineering_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/fpga-engineering-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/fpga_engineering_diagnostics.py` for deterministic diagnostics.
- use `references/fpga-engineering-playbook.md` for the domain checklist and delivery structure.

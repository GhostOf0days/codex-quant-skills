---
name: financial-computing-cpp
description: "C++ financial computing workflows for low-latency pricing and risk engines with deterministic memory and threading behavior. use when tasks involve performance-critical quant components that require native code and strict runtime control."
---

# Financial Computing C++
## objective
Design high-performance C++ quant components with predictable latency and numerical reliability.

## workflow
1. define latency budget, precision requirements, and concurrency model.
2. implement pricing or risk kernels with explicit memory ownership.
3. add deterministic tests for edge cases and numerical boundaries.
4. profile cache behavior, branch patterns, and lock contention.
5. promote only after stress tests under production throughput conditions.

## required diagnostics
- p50/p99 latency by function and code path.
- numerical parity versus validated reference implementations.
- allocator and object-lifetime diagnostics under load.
- contention and queue-depth behavior in multithreaded runs.
- fault-injection recovery behavior for feed and compute errors.

## risk controls
- enforce no-throw error boundaries in hot paths.
- enforce static analysis and sanitizer gates in ci.
- enforce rollback triggers on latency regression.

## outputs
- run `python scripts/financial_computing_cpp_diagnostics.py input.csv --output diagnostics.json` and keep the json artifact.
- write an implementation memo using `references/financial-computing-cpp-playbook.md` with assumptions, tests, limits, and rollout plan.

## resources
- use `scripts/financial_computing_cpp_diagnostics.py` for deterministic diagnostics.
- use `references/financial-computing-cpp-playbook.md` for the domain checklist and delivery structure.

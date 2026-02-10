# FPGA Engineering playbook

## mission
Engineer ultra-low-latency FPGA datapaths for live trading with deterministic timing and fail-safe controls.

## required input schema
- `timestamp`
- `pipeline_stage`
- `latency_ns`
- `timing_slack_ns`
- `lut_utilization`
- `bram_utilization`
- `mismatch_flag`

## validation checklist
- timing slack distribution across top critical paths.
- packet-to-order latency histogram at p50/p99/p999.
- resource-utilization headroom by logic block type.
- functional mismatch rate versus software reference.
- replay and failover recovery latency metrics.

## release controls
- enforce timing-closure margin thresholds before release.
- enforce checksum and protocol conformance gates.
- enforce rollback bitstream and hot-swap procedures.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

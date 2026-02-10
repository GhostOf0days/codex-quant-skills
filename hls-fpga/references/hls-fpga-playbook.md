# HLS FPGA playbook

## mission
Translate algorithmic kernels into efficient FPGA implementations using high-level synthesis and systematic pragma optimization.

## required input schema
- `timestamp`
- `kernel_name`
- `initiation_interval`
- `kernel_latency_cycles`
- `dsp_utilization`
- `bram_utilization`
- `cosim_mismatch_flag`

## validation checklist
- initiation interval and loop-latency target attainment.
- pragma sensitivity on area-throughput frontier.
- c-model versus rtl co-simulation mismatch rate.
- memory bandwidth bottleneck diagnostics.
- build-to-build reproducibility of synthesis outcomes.

## release controls
- enforce equivalence checks before bitstream handoff.
- enforce resource headroom guardrails per deployment target.
- enforce deterministic build environment pinning.

## delivery package
- objective and constraints
- data lineage and assumptions
- process or model specification
- diagnostics and stress outcomes
- production controls and rollback path

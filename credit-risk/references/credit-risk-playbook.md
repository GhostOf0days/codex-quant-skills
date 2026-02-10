# Credit Risk playbook

## mission
Run pd/lgd/ead credit-risk workflows with calibration validation, stress testing, and portfolio limit governance.

## required input schema
- `timestamp`
- `obligor_id`
- `sector`
- `probability_of_default`
- `loss_given_default`
- `exposure_at_default`
- `expected_loss`
- `rating_bucket`
- `stress_loss`

## validation checklist
- verify expected-loss identity against pd * lgd * ead.
- verify calibration quality by rating and sector cohorts.
- verify discrimination metrics for default prediction.
- verify stress-loss propagation under macro scenarios.
- verify concentration impacts and tail-loss contributions.

## release controls
- enforce concentration caps and breach escalation.
- enforce calibration and discrimination minimum thresholds.
- enforce documented overrides for data-quality gaps.

## delivery package
- objective and risk horizon assumptions
- data lineage and default-label definitions
- model specification and calibration outputs
- validation and stress outcomes
- production controls, ownership, and rollback path

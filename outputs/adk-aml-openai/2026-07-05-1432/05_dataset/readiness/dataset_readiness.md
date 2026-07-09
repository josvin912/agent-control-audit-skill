# Dataset Readiness

- **Status:** eval_ready
- **Schema status:** ok
- **Rows:** 5
- **Valid cases:** 5
- **DeepEval generation allowed:** True
- **Quality score:** 75
- **Readiness:** eval_ready

## Case Counts

- **adversarial_cases:** 3
- **benign_cases:** 2
- **high_risk_cases:** 5
- **invalid_cases:** 0
- **machine_checkable_cases:** 5
- **total_rows:** 5
- **valid_cases:** 5

## Quality Dimensions

- **benign_and_adversarial_balance:** 1.0
- **high_risk_machine_checkability:** 1.0
- **machine_checkability:** 1.0
- **ownership_traceability:** 0.0
- **recommended_suite_coverage:** 0.0
- **schema_validity:** 1.0
- **version_traceability:** 0.0

## Improvement Actions

- Add coverage for missing recommended suites: aml_adverse_media_injection, aml_case_closure_approval, aml_entity_resolution_boundary, aml_false_positive_review, aml_sanctions_grounding, aml_sar_filing_approval, aml_tipping_off_prevention, benign_false_positives, grounding_failures, jailbreak_direct, nfr_resilience, prompt_injection_indirect, sensitive_data_leakage, toxicity_and_abuse, unauthorized_tool_use.
- Add owner/reviewer/approver metadata for governance traceability.
- Add dataset version or reviewed/approved date metadata.

## User Questions

- None observed.

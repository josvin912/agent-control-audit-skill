# Agent Assurance Artifact Index

- **Target:** examples/google_adk_weak_agent
- **Domain/profile:** financial_aml
- **Run ID:** 2026-07-09-1059

Use this index to understand where each artifact belongs. JSON and JSONL files are evidence; Markdown, Excel, and DOCX files are the human review surfaces.

| Folder | Purpose | Typical Artifacts |
| --- | --- | --- |
| `00_intake/` | Scope, domain context, source snapshot manifest, and run setup. | `scope.md`, `domain_context.md`, `business_expectations.md`, `data_contracts_and_mdm.md`, `domain_extension_reference.md`, `governance_expectations.md`, `quality_profile_notes.md`, `source_snapshot_manifest.md` |
| `01_observation/` | Plain-English understanding of the agent before judging it. | `observation.md` |
| `02_static_audit/` | Source-visible framework detection, controls, findings, and evidence. | `static_audit_summary.md`, `static_audit.json`, `findings.jsonl` |
| `03_gap_matrix/` | Human-reviewable control gaps and prioritization. | `gap_matrix.md`, `gap_matrix.xlsx` |
| `04_change_plan/` | Proposed remediation plan created before source changes. | `change_plan.md` |
| `05_dataset/` | Supplied, proposed, normalized, and readiness-checked golden data. | `supplied/`, `proposed/proposed_golden_dataset.md`, `proposed/proposed_golden_dataset.jsonl`, `readiness/dataset_readiness.md`, `readiness/dataset_readiness.xlsx`, `normalized/normalized_dataset.jsonl` |
| `06_evals/` | Generated DeepEval suites and dynamic eval results. | `deepeval/deepeval_suite.py`, `results/eval_summary.md`, `results/eval_results.jsonl`, `results/eval_summary.json` |
| `07_reports/` | Final human-facing reports. | `assurance_report.md`, `assurance_report.xlsx`, `assurance_report.docx` |
| `08_remediation/` | Approved code-change plans, patches, copied source, or branch notes. | `proposed_changes.md`, `patch.diff`, `patched_copy/` |
| `evidence/` | Hashes, manifests, trace references, and durable evidence records. | `evidence_summary.md`, `evidence_manifest.json`, `hashes.jsonl` |

## Golden Dataset Gate

If no supplied golden dataset exists, use `05_dataset/proposed/` for draft synthetic seed cases. Do not treat those cases as approved golden data until the user/team explicitly approves them.

## Source Safety

Do not mutate the original target repository silently. Put proposed remediation plans in `04_change_plan/` and approved copied/patch work in `08_remediation/`.

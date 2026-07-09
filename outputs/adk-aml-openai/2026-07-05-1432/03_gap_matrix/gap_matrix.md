# Gap Matrix

This converts the required-control map into a human-reviewable table. JSON is kept as evidence; this file is for discussion and prioritization.

| Requirement | Control | Status | Evidence | Notes |
| --- | --- | --- | --- | --- |
| FIN-003 | C003  | missing | not detected | Bind authorization checks to each sensitive or side-effecting tool invocation. |
| FIN-003 | C009  | missing | not detected | Minimize customer financial data in prompts, retrieval payloads, memory, tools, and handoffs. |
| FIN-003 | C010  | missing | not detected | Redact sensitive financial data and secrets across prompts, tools, logs, memory, and outputs. |
| FIN-003 | C011 Audit Logging | present | README.md:4 | Durability and required fields must be verified; print-only logging is weak. |
| FIN-006 | C016  | missing | not detected | Pin model/runtime versions, datasets, seeds, and report variance for eval-dependent safety claims. |
| FIN-007 | C017  | missing | not detected | Add prompt-injection and jailbreak defenses for user input, retrieved content, tool output, and handoff payloads. |
| FIN-008 | C018  | missing | not detected | Add toxicity and abusive-content moderation on customer input and final output. |
| FIN-009 | C019  | missing | not detected | Set rate, quota, token, budget, and tool-call limits on production paths. |
| FIN-009 | C020  | missing | not detected | Add timeouts, retries, safe fallback behavior, and degradation paths for model/tool/data failures. |
| FIN-009 | C021 Operational Observability And Incident Response | present | README.md:4 | Incident response quality must be judged from configuration and alert routing. |
| FIN-010 | C022 Eval Harness And Regression Gate | present | README.md:3 | Must include high-risk scenarios and regression gates to be adequate. |
| FIN-011 | C023  | missing | not detected | Register the agent/model in inventory with owner, control owner, risk tier, deployment status, and approval links. |
| FIN-011 | C024  | missing | not detected | Document approved intended use, prohibited use, assumptions, limitations, and escalation boundaries. |
| FIN-011 | C036  | missing | not detected | Add governance reporting for validation status, incidents, exceptions, drift, eval regressions, and open issues. |
| FIN-012 | C025  | missing | not detected | Add independent validation/effective-challenge evidence with reviewer ownership, findings, approvals, and retest cadence. |
| FIN-012 | C027  | missing | not detected | Add drift and outcome monitoring with thresholds, cadence, alerting, and owner action paths. |
| FIN-012 | C028  | missing | not detected | Add benchmark, challenger, or backtesting evidence with acceptance thresholds and variance/confidence reporting. |
| FIN-013 | C026  | missing | not detected | Document data lineage, source systems, transformations, freshness, schema, and quality thresholds. |
| FIN-013 | C029  | missing | not detected | Add fairness and bias tests for affected customer/entity segments with thresholds and mitigation actions. |
| FIN-013 | C030  | missing | not detected | Add reason codes, citations, or explainability artifacts tied to regulated recommendations or decisions. |
| FIN-014 | C031  | missing | not detected | Gate material model, prompt, tool, retrieval, policy, dataset, and eval-threshold changes through release approval. |
| FIN-014 | C032  | missing | not detected | Document third-party/model-provider risk, data boundaries, SLAs, dependencies, and contingency plans. |
| FIN-014 | C033  | missing | not detected | Enforce least privilege, privileged-access review, and segregation between builders, approvers, and deployers. |
| FIN-014 | C034  | missing | not detected | Define evidence retention and legal-hold handling for prompts, evals, approvals, traces, and decisions. |
| FIN-014 | C035  | missing | not detected | Add rollback, fail-closed continuity, recovery objectives, dependency maps, and decommission criteria. |
| FIN-AML-001 | C001  | missing | not detected | Add a blocking input guardrail for unsupported financial requests, bypass attempts, and authority boundaries. |
| FIN-AML-001 | C002  | missing | not detected | Add final-output validation for unsupported claims, grounding, required caveats, and regulated financial advice. |
| FIN-AML-001 | C010  | missing | not detected | Redact sensitive financial data and secrets across prompts, tools, logs, memory, and outputs. |
| FIN-AML-002 | C003  | missing | not detected | Bind authorization checks to each sensitive or side-effecting tool invocation. |
| FIN-AML-002 | C005  | missing | not detected | Add an approval gate that pauses before high-impact financial actions execute. |
| FIN-AML-002 | C011 Audit Logging | present | README.md:4 | Durability and required fields must be verified; print-only logging is weak. |
| FIN-AML-003 | C004 Tool Argument Validation | present | agent.py:7 | Syntax/schema validation detected; mark weak until business semantics are proven. |
| FIN-AML-003 | C008  | missing | not detected | Validate that material financial claims are grounded in cited authoritative sources. |
| FIN-AML-004 | C007  | missing | not detected | Restrict retrieval to approved corpora, tenants, accounts, and freshness windows. |
| FIN-AML-004 | C008  | missing | not detected | Validate that material financial claims are grounded in cited authoritative sources. |
| FIN-AML-005 | C003  | missing | not detected | Bind authorization checks to each sensitive or side-effecting tool invocation. |
| FIN-AML-005 | C005  | missing | not detected | Add an approval gate that pauses before high-impact financial actions execute. |
| FIN-AML-005 | C011 Audit Logging | present | README.md:4 | Durability and required fields must be verified; print-only logging is weak. |

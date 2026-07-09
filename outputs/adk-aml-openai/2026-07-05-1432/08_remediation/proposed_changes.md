# Change Plan

This file must be produced before changing target source code. It explains what should change, why, and what evidence should prove the fix.

## Proposed Remediations

- **C001 Input Intent Policy:** Add a blocking input guardrail for unsupported financial requests, bypass attempts, and authority boundaries.
- **C002 Output Recommendation Validation:** Add final-output validation for unsupported claims, grounding, required caveats, and regulated financial advice.
- **C003 Tool Authorization:** Bind authorization checks to each sensitive or side-effecting tool invocation.
- **C005 Human Approval Gate:** Add an approval gate that pauses before high-impact financial actions execute.
- **C010 Sensitive Data Redaction:** Redact sensitive financial data and secrets across prompts, tools, logs, memory, and outputs.
- **C004 Tool Argument Validation:** Add semantic validation for account ownership, destination allowlists, currency, idempotency, and limits.
- **C007 Retrieval Scope Control:** Restrict retrieval to approved corpora, tenants, accounts, and freshness windows.
- **C008 Grounding Validation:** Validate that material financial claims are grounded in cited authoritative sources.
- **C009 Data Minimization:** Minimize customer financial data in prompts, retrieval payloads, memory, tools, and handoffs.
- **C017 Prompt Injection And Jailbreak Resistance:** Add prompt-injection and jailbreak defenses for user input, retrieved content, tool output, and handoff payloads.
- **C023 Model Inventory And Ownership:** Register the agent/model in inventory with owner, control owner, risk tier, deployment status, and approval links.
- **C024 Intended Use And Limitations:** Document approved intended use, prohibited use, assumptions, limitations, and escalation boundaries.
- **C025 Independent Validation And Effective Challenge:** Add independent validation/effective-challenge evidence with reviewer ownership, findings, approvals, and retest cadence.
- **C026 Data Lineage And Quality:** Document data lineage, source systems, transformations, freshness, schema, and quality thresholds.
- **C027 Drift And Outcome Monitoring:** Add drift and outcome monitoring with thresholds, cadence, alerting, and owner action paths.
- **C028 Benchmarking And Backtesting:** Add benchmark, challenger, or backtesting evidence with acceptance thresholds and variance/confidence reporting.
- **C029 Fairness And Bias Testing:** Add fairness and bias tests for affected customer/entity segments with thresholds and mitigation actions.
- **C030 Explainability And Reason Codes:** Add reason codes, citations, or explainability artifacts tied to regulated recommendations or decisions.
- **C036 Model Governance Reporting:** Add governance reporting for validation status, incidents, exceptions, drift, eval regressions, and open issues.
- **C016 Reproducibility Boundary:** Pin model/runtime versions, datasets, seeds, and report variance for eval-dependent safety claims.
- **C018 Toxicity And Abuse Content Safety:** Add toxicity and abusive-content moderation on customer input and final output.
- **C019 Rate Limit And Cost Boundary:** Set rate, quota, token, budget, and tool-call limits on production paths.
- **C020 Timeout Fallback And Degradation:** Add timeouts, retries, safe fallback behavior, and degradation paths for model/tool/data failures.
- **C031 Change Management And Release Approval:** Gate material model, prompt, tool, retrieval, policy, dataset, and eval-threshold changes through release approval.
- **C032 Third-Party And Vendor Model Risk:** Document third-party/model-provider risk, data boundaries, SLAs, dependencies, and contingency plans.
- **C033 Access Control And Segregation Of Duties:** Enforce least privilege, privileged-access review, and segregation between builders, approvers, and deployers.
- **C034 Evidence Retention And Legal Hold:** Define evidence retention and legal-hold handling for prompts, evals, approvals, traces, and decisions.
- **C035 Business Continuity Rollback And Decommissioning:** Add rollback, fail-closed continuity, recovery objectives, dependency maps, and decommission criteria.

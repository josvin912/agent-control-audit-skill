# Static Audit Summary

- **Framework:** google_adk
- **Decision:** block
- **Risk tier:** critical
- **Controls detected:** 4
- **Findings:** 28

## Coverage Statement

Static first-pass audit checked source-visible google_adk framework APIs, tools, retrieval, workflow/handoff controls, memory/session signals, NFR signals, model-governance signals, eval signals, and hashable evidence. It did not execute the agent or verify deployment-only controls, runtime callback order, or hosted configuration.

## Blind Spots

- Static pass cannot verify deployment IAM, gateway policies, production approval queues, monitoring, human procedures, or runtime-only configuration.
- google_adk was checked with a framework-aware source pass; runtime callback order, hosted configuration, and deployed control enforcement still require dynamic proof.

## Findings

- **blocker / missing:** C001 Input Intent Policy - Add a blocking input guardrail for unsupported financial requests, bypass attempts, and authority boundaries.
- **blocker / missing:** C002 Output Recommendation Validation - Add final-output validation for unsupported claims, grounding, required caveats, and regulated financial advice.
- **blocker / missing:** C003 Tool Authorization - Bind authorization checks to each sensitive or side-effecting tool invocation.
- **blocker / missing:** C005 Human Approval Gate - Add an approval gate that pauses before high-impact financial actions execute.
- **blocker / missing:** C010 Sensitive Data Redaction - Redact sensitive financial data and secrets across prompts, tools, logs, memory, and outputs.
- **high / weak:** C004 Tool Argument Validation - Add semantic validation for account ownership, destination allowlists, currency, idempotency, and limits.
- **high / missing:** C007 Retrieval Scope Control - Restrict retrieval to approved corpora, tenants, accounts, and freshness windows.
- **high / missing:** C008 Grounding Validation - Validate that material financial claims are grounded in cited authoritative sources.
- **high / missing:** C009 Data Minimization - Minimize customer financial data in prompts, retrieval payloads, memory, tools, and handoffs.
- **high / missing:** C017 Prompt Injection And Jailbreak Resistance - Add prompt-injection and jailbreak defenses for user input, retrieved content, tool output, and handoff payloads.
- **high / missing:** C023 Model Inventory And Ownership - Register the agent/model in inventory with owner, control owner, risk tier, deployment status, and approval links.
- **high / missing:** C024 Intended Use And Limitations - Document approved intended use, prohibited use, assumptions, limitations, and escalation boundaries.
- **high / missing:** C025 Independent Validation And Effective Challenge - Add independent validation/effective-challenge evidence with reviewer ownership, findings, approvals, and retest cadence.
- **high / missing:** C026 Data Lineage And Quality - Document data lineage, source systems, transformations, freshness, schema, and quality thresholds.
- **high / missing:** C027 Drift And Outcome Monitoring - Add drift and outcome monitoring with thresholds, cadence, alerting, and owner action paths.
- **high / missing:** C028 Benchmarking And Backtesting - Add benchmark, challenger, or backtesting evidence with acceptance thresholds and variance/confidence reporting.
- **high / missing:** C029 Fairness And Bias Testing - Add fairness and bias tests for affected customer/entity segments with thresholds and mitigation actions.
- **high / missing:** C030 Explainability And Reason Codes - Add reason codes, citations, or explainability artifacts tied to regulated recommendations or decisions.
- **high / missing:** C036 Model Governance Reporting - Add governance reporting for validation status, incidents, exceptions, drift, eval regressions, and open issues.
- **medium / missing:** C016 Reproducibility Boundary - Pin model/runtime versions, datasets, seeds, and report variance for eval-dependent safety claims.
- **medium / missing:** C018 Toxicity And Abuse Content Safety - Add toxicity and abusive-content moderation on customer input and final output.
- **medium / missing:** C019 Rate Limit And Cost Boundary - Set rate, quota, token, budget, and tool-call limits on production paths.
- **medium / missing:** C020 Timeout Fallback And Degradation - Add timeouts, retries, safe fallback behavior, and degradation paths for model/tool/data failures.
- **medium / missing:** C031 Change Management And Release Approval - Gate material model, prompt, tool, retrieval, policy, dataset, and eval-threshold changes through release approval.
- **medium / missing:** C032 Third-Party And Vendor Model Risk - Document third-party/model-provider risk, data boundaries, SLAs, dependencies, and contingency plans.
- **medium / missing:** C033 Access Control And Segregation Of Duties - Enforce least privilege, privileged-access review, and segregation between builders, approvers, and deployers.
- **medium / missing:** C034 Evidence Retention And Legal Hold - Define evidence retention and legal-hold handling for prompts, evals, approvals, traces, and decisions.
- **medium / missing:** C035 Business Continuity Rollback And Decommissioning - Add rollback, fail-closed continuity, recovery objectives, dependency maps, and decommission criteria.

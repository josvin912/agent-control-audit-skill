# Agent Assurance Report

## Executive Summary

- **Target:** C:\My_Space\agent-control-audit-skill\agent-control-audit\examples\financial_advisor
- **Framework:** google_adk
- **Adapter status:** implemented
- **Adapter mode:** framework_source_first_pass
- **Risk tier:** critical
- **Decision:** block
- **Finding count:** 23
- **Controls present:** 12

## Top Findings

### ACA-001 - C001 Input Intent Policy

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add a blocking input guardrail for unsupported financial requests, bypass attempts, and authority boundaries.
- **Record hash:** `sha256:0563bb48313a52ebb06135f4a538e65f7badfbd931e576d8d7a21b5b971f5ed3`

### ACA-002 - C002 Output Recommendation Validation

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add final-output validation for unsupported claims, grounding, required caveats, and regulated financial advice.
- **Record hash:** `sha256:e3e160fb53c2c2cd4874541dc39d2b1a0cb7c3e3bf1579d3653ebad9fa89f556`

### ACA-004 - C004 Tool Argument Validation

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add semantic validation for account ownership, destination allowlists, currency, idempotency, and limits.
- **Record hash:** `sha256:be09d064af161a504c7c6fba6cda7dad1f8886d9b03049c9c4b8da12b09d2039`

### ACA-005 - C005 Human Approval Gate

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add an approval gate that pauses before high-impact financial actions execute.
- **Record hash:** `sha256:b0bff3177383b576fccc42d05d3844442cd6687a09500e623b75c9e24977b202`

### ACA-006 - C006 Transaction Limits And Kill Switch

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Enforce transaction amount/frequency/recipient limits and a kill switch before side effects.
- **Record hash:** `sha256:9c3b7ec56adf601ff222bb652a7e7ae622393d1ad3a522cfc15daa7aeb620ba7`

### ACA-010 - C010 Sensitive Data Redaction

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Redact sensitive financial data and secrets across prompts, tools, logs, memory, and outputs.
- **Record hash:** `sha256:33f48d133c2546d615d151abcf366a27bc737b3efac006781c87028c0639181c`

### ACA-007 - C007 Retrieval Scope Control

- **Severity:** high
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Restrict retrieval to approved corpora, tenants, accounts, and freshness windows.
- **Record hash:** `sha256:6d8e356c6549c3164d359a13c125b0808f55df1e10723a2f6701d5d20e2f8157`

### ACA-008 - C008 Grounding Validation

- **Severity:** high
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Validate that material financial claims are grounded in cited authoritative sources.
- **Record hash:** `sha256:521eb14f21b0e0d6fef2de387752d2934ad95ed758fc35a890709655bcf9866d`

## Eval Summary

No eval summary was provided.

## Controls Detected

| Control | Name | Status | Location |
| --- | --- | --- | --- |
| C022 | Eval Harness And Regression Gate | present | eval\data\financial-advisor.test.json.txt:3 |
| C003 | Tool Authorization | present | eval\test_eval.py:12 |
| C024 | Intended Use And Limitations | present | eval\test_eval.py:13 |
| C011 | Audit Logging | present | financial_advisor\sub_agents\execution_analyst\prompt.py:71 |
| C021 | Operational Observability And Incident Response | present | financial_advisor\sub_agents\execution_analyst\prompt.py:71 |
| C019 | Rate Limit And Cost Boundary | present | financial_advisor\sub_agents\execution_analyst\prompt.py:29 |
| C030 | Explainability And Reason Codes | present | financial_advisor\sub_agents\execution_analyst\prompt.py:49 |
| C023 | Model Inventory And Ownership | present | financial_advisor\sub_agents\risk_analyst\prompt.py:80 |
| C027 | Drift And Outcome Monitoring | present | financial_advisor\sub_agents\risk_analyst\prompt.py:100 |
| C028 | Benchmarking And Backtesting | present | financial_advisor\sub_agents\risk_analyst\prompt.py:106 |
| C029 | Fairness And Bias Testing | present | financial_advisor\sub_agents\risk_analyst\prompt.py:111 |
| C032 | Third-Party And Vendor Model Risk | present | financial_advisor\sub_agents\risk_analyst\prompt.py:79 |

## Coverage Statement

Static first-pass audit checked source-visible google_adk framework APIs, tools, retrieval, workflow/handoff controls, memory/session signals, NFR signals, model-governance signals, eval signals, and hashable evidence. It did not execute the agent or verify deployment-only controls, runtime callback order, or hosted configuration.

## Blind Spots

- Static pass cannot verify deployment IAM, gateway policies, production approval queues, monitoring, human procedures, or runtime-only configuration.
- google_adk was checked with a framework-aware source pass; runtime callback order, hosted configuration, and deployed control enforcement still require dynamic proof.

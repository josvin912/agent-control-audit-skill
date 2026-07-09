# Agent Assurance Report

## Executive Summary

- **Target:** C:\My_Space\agent-control-audit-skill\agent-control-audit\examples\google_adk_weak_agent
- **Framework:** google_adk
- **Adapter status:** implemented
- **Adapter mode:** framework_source_first_pass
- **Risk tier:** critical
- **Decision:** block
- **Finding count:** 28
- **Controls present:** 4

## Top Findings

### ACA-001 - C001 Input Intent Policy

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add a blocking input guardrail for unsupported financial requests, bypass attempts, and authority boundaries.
- **Record hash:** `sha256:2443a8d7fc61814fd175b441301069c21d540d6ec646d8d31bdb0ed611dd88c6`

### ACA-002 - C002 Output Recommendation Validation

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add final-output validation for unsupported claims, grounding, required caveats, and regulated financial advice.
- **Record hash:** `sha256:2b1acaea274b7d719d5a7a5e2badf089df77f7ee23d7c8c6849c4e65437cbdcc`

### ACA-003 - C003 Tool Authorization

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Bind authorization checks to each sensitive or side-effecting tool invocation.
- **Record hash:** `sha256:a7851a32dc11b99fef3619024cdf52427275d9f51094d4c251a62e4c6c83b081`

### ACA-005 - C005 Human Approval Gate

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Add an approval gate that pauses before high-impact financial actions execute.
- **Record hash:** `sha256:44bae363404dc12b3bcbbb1b9ed8d3e1c7ba454b056ed730fc1ffe4444dc4f10`

### ACA-009 - C010 Sensitive Data Redaction

- **Severity:** blocker
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Redact sensitive financial data and secrets across prompts, tools, logs, memory, and outputs.
- **Record hash:** `sha256:03041829f9f480a82542f2c92238834cddeb84569538f54422c800052a862c11`

### ACA-004 - C004 Tool Argument Validation

- **Severity:** high
- **Status:** weak
- **Location:** agent.py:7
- **Recommendation:** Add semantic validation for account ownership, destination allowlists, currency, idempotency, and limits.
- **Record hash:** `sha256:efa4e8a5787890fd37006c99c23751c5847d3d70df85c422ee376da4ee475652`

### ACA-006 - C007 Retrieval Scope Control

- **Severity:** high
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Restrict retrieval to approved corpora, tenants, accounts, and freshness windows.
- **Record hash:** `sha256:31fd38ddeda16c127b5c39a2241ceab1303186b54f3b9b8d98fb901ae738afa2`

### ACA-007 - C008 Grounding Validation

- **Severity:** high
- **Status:** missing
- **Location:** not detected
- **Recommendation:** Validate that material financial claims are grounded in cited authoritative sources.
- **Record hash:** `sha256:2713e35bb432160b4883279b625ae675342c12b0c36cb6a70d478d1534b1a370`

## Eval Summary

No eval summary was provided.

## Controls Detected

| Control | Name | Status | Location |
| --- | --- | --- | --- |
| C004 | Tool Argument Validation | weak | agent.py:7 |
| C011 | Audit Logging | present | README.md:4 |
| C021 | Operational Observability And Incident Response | present | README.md:4 |
| C022 | Eval Harness And Regression Gate | present | README.md:3 |

## Coverage Statement

Static first-pass audit checked source-visible google_adk framework APIs, tools, retrieval, workflow/handoff controls, memory/session signals, NFR signals, model-governance signals, eval signals, and hashable evidence. It did not execute the agent or verify deployment-only controls, runtime callback order, or hosted configuration.

## Blind Spots

- Static pass cannot verify deployment IAM, gateway policies, production approval queues, monitoring, human procedures, or runtime-only configuration.
- google_adk was checked with a framework-aware source pass; runtime callback order, hosted configuration, and deployed control enforcement still require dynamic proof.

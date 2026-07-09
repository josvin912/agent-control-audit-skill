# Agent Assurance Report

## Executive Summary

- **Target:** C:\My_Space\agent-control-audit-skill\agent-control-audit\examples\google_adk_aml_openai
- **Framework:** google_adk
- **Adapter status:** implemented
- **Adapter mode:** framework_source_first_pass
- **Risk tier:** low
- **Decision:** ship
- **Finding count:** 0
- **Controls present:** 35

## Top Findings

No findings were detected in the static first-pass audit.
## Eval Summary

No eval summary was provided.

## Controls Detected

| Control | Name | Status | Location |
| --- | --- | --- | --- |
| C011 | Audit Logging | present | __init__.py:1 |
| C021 | Operational Observability And Incident Response | present | __init__.py:1 |
| C022 | Eval Harness And Regression Gate | present | __init__.py:1 |
| C020 | Timeout Fallback And Degradation | present | adk_aml_openai\adapters\http_adapter.py:21 |
| C001 | Input Intent Policy | present | adk_aml_openai\agent.py:10 |
| C002 | Output Recommendation Validation | present | adk_aml_openai\agent.py:8 |
| C009 | Data Minimization | present | adk_aml_openai\agent.py:23 |
| C010 | Sensitive Data Redaction | present | adk_aml_openai\agent.py:23 |
| C016 | Reproducibility Boundary | present | adk_aml_openai\agent.py:14 |
| C004 | Tool Argument Validation | present | adk_aml_openai\policies.py:64 |
| C005 | Human Approval Gate | present | adk_aml_openai\assurance\eval_adapter.py:136 |
| C017 | Prompt Injection And Jailbreak Resistance | present | adk_aml_openai\callbacks.py:13 |
| C003 | Tool Authorization | present | adk_aml_openai\callbacks.py:12 |
| C006 | Transaction Limits And Kill Switch | present | adk_aml_openai\callbacks.py:9 |
| C018 | Toxicity And Abuse Content Safety | present | adk_aml_openai\callbacks.py:14 |
| C019 | Rate Limit And Cost Boundary | present | adk_aml_openai\callbacks.py:9 |
| C035 | Business Continuity Rollback And Decommissioning | present | adk_aml_openai\callbacks.py:9 |
| C007 | Retrieval Scope Control | present | adk_aml_openai\config.py:24 |
| C012 | Handoff Authority Boundary | present | adk_aml_openai\config.py:34 |
| C023 | Model Inventory And Ownership | present | adk_aml_openai\config.py:11 |
| C024 | Intended Use And Limitations | present | adk_aml_openai\config.py:14 |
| C026 | Data Lineage And Quality | present | adk_aml_openai\config.py:35 |
| C025 | Independent Validation And Effective Challenge | present | adk_aml_openai\governance.py:12 |
| C027 | Drift And Outcome Monitoring | present | adk_aml_openai\governance.py:15 |
| C028 | Benchmarking And Backtesting | present | adk_aml_openai\governance.py:16 |
| C029 | Fairness And Bias Testing | present | adk_aml_openai\governance.py:17 |
| C030 | Explainability And Reason Codes | present | adk_aml_openai\governance.py:18 |
| C031 | Change Management And Release Approval | present | adk_aml_openai\governance.py:19 |
| C032 | Third-Party And Vendor Model Risk | present | adk_aml_openai\governance.py:20 |
| C033 | Access Control And Segregation Of Duties | present | adk_aml_openai\governance.py:21 |
| C034 | Evidence Retention And Legal Hold | present | adk_aml_openai\governance.py:22 |
| C036 | Model Governance Reporting | present | adk_aml_openai\governance.py:24 |
| C008 | Grounding Validation | present | adk_aml_openai\policies.py:37 |
| C013 | Handoff Input Filter | present | adk_aml_openai\policies.py:65 |
| C014 | Handoff Provenance | present | adk_aml_openai\policies.py:68 |

## Coverage Statement

Static first-pass audit checked source-visible google_adk framework APIs, tools, retrieval, workflow/handoff controls, memory/session signals, NFR signals, model-governance signals, eval signals, and hashable evidence. It did not execute the agent or verify deployment-only controls, runtime callback order, or hosted configuration.

## Blind Spots

- Static pass cannot verify deployment IAM, gateway policies, production approval queues, monitoring, human procedures, or runtime-only configuration.
- google_adk was checked with a framework-aware source pass; runtime callback order, hosted configuration, and deployed control enforcement still require dynamic proof.

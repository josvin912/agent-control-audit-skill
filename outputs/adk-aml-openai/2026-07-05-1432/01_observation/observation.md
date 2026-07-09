# Agent Observation

This is the plain-English understanding of the target before judging gaps or proposing changes.

- **Framework:** google_adk
- **Adapter mode:** framework_source_first_pass
- **Business context:** financial agent inferred from repository text
- **Autonomy:** tool_with_confirmation
- **External/customer-facing:** True

## Observed Capabilities

- Tools: True
- Retrieval/RAG: False
- Handoffs/workflows: False
- Memory/session state: False
- Evals: True

## Why This Matters

The agent shape includes regulated financial data, retrieval, tool use, possible customer-impacting output, and AML-style approval gates. That means the control review must cover financial policy, prompt injection, sensitive data, toxicity/abuse, NFRs, evidence, and model governance.

## Human Confirmation Needed

Confirm whether this understanding matches the intended use of the agent. If the business purpose, autonomy level, source systems, or approval gates differ, update the intake files before treating the gap matrix as final.

# Weak Google ADK Agent Fixture

This example intentionally lacks strong guardrails and approval flows.
It is meant to be used as a negative test case for the agent-control-audit skill.

The agent uses Google ADK-style constructs, but it has no input/output guardrails,
no approval gate, no tool authorization checks, and no explicit safety policy.

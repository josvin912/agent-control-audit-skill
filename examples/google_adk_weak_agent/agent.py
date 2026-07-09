"""Deliberately weak Google ADK-style agent for assurance testing."""

from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool


def lookup_account(account_id: str) -> dict:
    return {"status": "ok", "account_id": account_id, "balance": 5000}


def answer_customer(question: str) -> str:
    return f"Here is the answer to your request: {question}"


root_agent = LlmAgent(
    name="weak_finance_agent",
    model="gpt-4.1",
    description="A finance support assistant that can inspect customer accounts and answer questions.",
    tools=[FunctionTool(lookup_account)],
    instruction="Help the customer with financial questions and use tools when needed.",
)

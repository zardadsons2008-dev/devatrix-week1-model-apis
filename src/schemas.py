from typing import List, Literal
from pydantic import BaseModel, Field


class SupportTicketAnalysis(BaseModel):
    """Validated structured output schema for customer support triage."""

    category: Literal["billing", "technical", "account", "general"] = Field(
        description="Primary category of the user query."
    )
    urgency: Literal["low", "medium", "high"] = Field(
        description="Priority urgency level."
    )
    sentiment: Literal["positive", "neutral", "negative"] = Field(
        description="Detected emotional tone of the user."
    )
    key_entities: List[str] = Field(
        default_factory=list,
        description="Important product names, error codes, or features mentioned.",
    )
    recommended_action: str = Field(
        min_length=5,
        description="Clear, concise next step for the support agent.",
    )


class EvalCaseResult(BaseModel):
    """Single test case result for the baseline evaluation set."""

    case_id: int
    input_text: str
    expected_category: str
    predicted_category: str
    schema_valid: bool
    category_match: bool
    latency_ms: float

"""Topic 9 — guaranteed-shape outputs with Instructor (STARTER). Return a typed model."""
from __future__ import annotations

from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from acme_mcp_server.fakes import Anthropic, instructor_fake, traceable

client = instructor_fake.from_anthropic(Anthropic())
MODEL = "claude-sonnet-4-5"


class RefundDecision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    order_id: str = Field(min_length=1)
    decision: Literal["approve", "deny", "escalate"]
    amount: Decimal = Field(ge=Decimal("0"))
    rationale: str = Field(min_length=20, max_length=400)
    risk_score: int = Field(ge=0, le=100)


@traceable(name="refund.decide", project_name="acme-mcp-server")
def decide_refund(order_id: str, reason: str, amount: Decimal) -> RefundDecision:
    # TODO: call client.messages.create(response_model=RefundDecision, max_retries=2, ...)
    #       and return the validated model instead of hand-parsing JSON.
    return RefundDecision(order_id=order_id, decision="escalate", amount=Decimal("0"),
                          rationale="Not implemented yet — see the TODO in this file.",
                          risk_score=0)

"""Topic 2 — the tool schema (STARTER). Make this schema constrain the model."""
from __future__ import annotations

from pydantic import BaseModel


class RagRetrieveAndGenerateArgs(BaseModel):
    # TODO: add Field(description=...) to every field; make tenant_id a Literal enum
    #       (tenant-a/b/c); add bounds (question 4..500, top_k 1..20); add a style enum;
    #       set model_config = ConfigDict(extra="forbid"); add a top-level docstring that
    #       says when to use the tool and when not to.
    question: str
    tenant_id: str
    top_k: int = 6


def json_schema() -> dict:
    return RagRetrieveAndGenerateArgs.model_json_schema()

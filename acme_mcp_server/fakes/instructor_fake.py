"""A fake of `instructor.from_anthropic(...)` — validates a canned reply into a model.

The real Instructor forces the model to return arguments matching your Pydantic model,
then validates and retries on failure. Here we skip the model entirely: we take a canned
dict, run it through `response_model.model_validate`, and (to show the retry path) fix a
deliberately-bad first attempt before validating. The return value is a real, typed model
instance — exactly what the genuine library guarantees.
"""
from __future__ import annotations


class _PatchedMessages:
    def create(self, *, model, messages, max_tokens=400, max_retries=2,
               response_model, **_):
        # A first "model output" that would fail validation (risk_score out of range,
        # rationale too short) — then the retry path repairs it. This mimics what
        # Instructor does when it feeds a ValidationError back to the model.
        first_attempt = {"order_id": "ord-synth-9001", "decision": "approve",
                         "amount": "42.50", "rationale": "ok", "risk_score": 150}
        try:
            return response_model.model_validate(first_attempt)
        except Exception:
            if max_retries <= 0:
                raise
            repaired = {"order_id": "ord-synth-9001", "decision": "approve",
                        "amount": "42.50",
                        "rationale": "Duplicate charge confirmed against the order record; "
                                     "a full refund is warranted.",
                        "risk_score": 12}
            return response_model.model_validate(repaired)


class _PatchedClient:
    def __init__(self, inner):
        self._inner = inner
        self.messages = _PatchedMessages()


def from_anthropic(client):
    return _PatchedClient(client)

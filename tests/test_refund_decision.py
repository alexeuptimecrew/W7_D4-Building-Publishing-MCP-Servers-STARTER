"""Topic 9 — the call returns a validated, typed model (not a hand-parsed string)."""
from decimal import Decimal

import pytest

from acme_mcp_server.agent.refund_decision import RefundDecision, decide_refund

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


def test_returns_typed_validated_decision():
    d = decide_refund("ord-synth-9001", "duplicate charge", Decimal("42.50"))
    assert isinstance(d, RefundDecision)
    assert d.decision in ("approve", "deny", "escalate")
    assert 0 <= d.risk_score <= 100
    assert len(d.rationale) >= 20

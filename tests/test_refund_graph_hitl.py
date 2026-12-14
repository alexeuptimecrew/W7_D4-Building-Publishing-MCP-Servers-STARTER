"""Topic 6 — the graph pauses before the refund and only fires after human approval."""
import pytest

from acme_mcp_server import mock_backend
from acme_mcp_server.agent.refund_graph import kickoff, resume

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_pauses_then_fires_on_approve():
    await kickoff("ord-synth-9001", "tenant-a", thread_id="t-approve")
    assert mock_backend.refunds() == []          # paused: nothing fired yet
    await resume("t-approve", "approve")
    assert len(mock_backend.refunds()) == 1      # fired only after approval


async def test_deny_does_not_refund():
    await kickoff("ord-synth-9001", "tenant-a", thread_id="t-deny")
    await resume("t-deny", "deny")
    assert mock_backend.refunds() == []

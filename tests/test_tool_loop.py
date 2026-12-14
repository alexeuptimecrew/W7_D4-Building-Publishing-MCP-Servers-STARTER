"""Topic 4 — the loop converges to a final answer after one tool round trip."""
import pytest

from acme_mcp_server.agent.tool_loop import run

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_loop_converges_with_tool_result():
    out = await run("Get order ord-synth-9001 for tenant-a")
    assert "ord-synth-9001" in out

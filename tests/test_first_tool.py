"""Topic 1 — the first tool returns real data and raises typed errors."""
import pytest
from mcp import McpError

from acme_mcp_server.first_tool import orders_get_order

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_get_order_returns_seeded_order():
    order = await orders_get_order("ord-synth-9001", "tenant-a")
    assert order["order_id"] == "ord-synth-9001"
    assert order["tenant_id"] == "tenant-a"


async def test_missing_order_raises_mcp_error():
    with pytest.raises(McpError):
        await orders_get_order("ord-nope", "tenant-a")

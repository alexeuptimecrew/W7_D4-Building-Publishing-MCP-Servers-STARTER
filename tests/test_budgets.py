"""Topic 10 — the gate allows a small call and rejects over-budget ones before paying."""
import pytest
from mcp import McpError

from acme_mcp_server.budgets import check_budget
from acme_mcp_server.fakes import FakeRedis

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_small_call_allowed():
    n = await check_budget("orders.get_order", "tenant-a",
                           [{"role": "user", "content": "hi"}], None, FakeRedis())
    assert n > 0


async def test_oversized_call_rejected():
    with pytest.raises(McpError):
        await check_budget("rag.retrieve_and_generate", "tenant-a",
                           [{"role": "user", "content": "x" * 140_000}], None, FakeRedis())


async def test_per_tenant_daily_cap():
    redis = FakeRedis()
    with pytest.raises(McpError):
        for _ in range(300):
            await check_budget("rag.retrieve_and_generate", "tenant-b",
                               [{"role": "user", "content": "y" * 120_000}], None, redis)

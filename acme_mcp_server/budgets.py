"""Topic 10 — spend caps before you pay (STARTER). Implement check_budget."""
from __future__ import annotations

from mcp import McpError
from mcp.types import ErrorData

from acme_mcp_server.fakes import Anthropic, traceable

client = Anthropic()
MODEL = "claude-sonnet-4-5"

PER_CALL_INPUT_CEILING: dict[str, int] = {
    "rag.retrieve_and_generate": 32_000,
    "orders.get_order": 4_000,
    "orders.create_refund": 6_000,
}
PER_TENANT_DAILY_CEILING = 5_000_000


@traceable(name="budget.check", project_name="acme-mcp-server")
async def check_budget(tool_name, tenant_id, messages, tools, redis_client) -> int:
    # TODO: count tokens BEFORE paying via client.beta.messages.count_tokens(...).
    #       Reject over the per-call ceiling with McpError code 4290. Roll usage up per
    #       tenant per day in redis (incrby + expire) and reject over PER_TENANT_DAILY_CEILING
    #       with code 4292. Return the token count on success.
    return 0

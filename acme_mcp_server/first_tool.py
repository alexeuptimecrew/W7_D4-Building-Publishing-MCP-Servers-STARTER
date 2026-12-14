"""Topic 1 — your first tool (STARTER). Implement orders_get_order.

Run the real stdio server with:  python -m acme_mcp_server.first_tool
"""
from __future__ import annotations

import logging
import sys

from mcp import McpError
from mcp.server.fastmcp import FastMCP
from mcp.types import ErrorData

from .deps import current_ctx

logging.basicConfig(level=logging.INFO, stream=sys.stderr)  # keep logs off stdout

first_mcp = FastMCP(name="acme-mcp-server-first-tool")


async def orders_get_order(order_id: str, tenant_id: str) -> dict:
    # TODO: GET /orders/{order_id} via current_ctx().http, forwarding the X-Tenant header.
    #       Map 404 -> McpError(ErrorData(code=4040, ...)) and 5xx -> code 5030.
    #       Return r.json() on success.
    return {"order_id": order_id, "tenant_id": tenant_id, "status": "TODO"}


try:
    first_mcp.tool(
        name="orders.get_order",
        description="Fetch an order by id for the caller tenant.",
    )(orders_get_order)
except Exception:  # pragma: no cover
    pass


if __name__ == "__main__":
    first_mcp.run(transport="stdio")

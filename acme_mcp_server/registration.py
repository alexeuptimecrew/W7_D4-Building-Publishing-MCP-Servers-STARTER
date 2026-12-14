"""Topic 8 — publishing the manifest (STARTER). Generate it from the live server."""
from __future__ import annotations

import json

from acme_mcp_server.app import mcp


async def live_tool_names() -> list[str]:
    # TODO: return sorted names from `await mcp.list_tools()` so the list can't drift.
    return []


async def build_registration() -> dict:
    # TODO: build the manifest (name, version, transports stdio+sse, owners,
    #       observability, forward_hook) with tools = await live_tool_names().
    return {"name": "acme-mcp-server", "tools": []}


async def render() -> str:
    return json.dumps(await build_registration(), indent=2)

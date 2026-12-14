"""Topic 4 — the tool-use loop (STARTER). Implement run()."""
from __future__ import annotations

from acme_mcp_server.fakes import Anthropic, traceable

client = Anthropic()
MODEL = "claude-sonnet-4-5"
MAX_TURNS = 6

TOOLS = [
    {
        "name": "orders.get_order",
        "description": "Fetch an order by id for the caller tenant.",
        "input_schema": {
            "type": "object",
            "required": ["order_id", "tenant_id"],
            "properties": {
                "order_id": {"type": "string"},
                "tenant_id": {"type": "string", "enum": ["tenant-a", "tenant-b", "tenant-c"]},
            },
        },
    }
]


async def dispatch(tool_name: str, tool_input: dict) -> dict:
    from acme_mcp_server.first_tool import orders_get_order
    return await orders_get_order(**tool_input)


@traceable(name="agent.tool_loop", project_name="acme-mcp-server")
async def run(user_msg: str) -> str:
    # TODO: loop up to MAX_TURNS. Each turn: client.messages.create(tools=TOOLS, ...);
    #       append the assistant turn VERBATIM; if stop_reason == "end_turn" return the
    #       text; if "tool_use", dispatch each tool_use block and append a user message of
    #       tool_result blocks whose tool_use_id matches. Force tool_choice off on the last
    #       turn so it must summarise.
    return "(tool loop not implemented yet)"

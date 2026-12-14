"""Topic 1 — what's actually on the wire.

The SDK hides the JSON-RPC frames, but they're worth seeing once. These are the exact
messages a client and server exchange for a `tools/list` (discover) then a `tools/call`
(invoke). Nothing here runs a transport — it just prints the shapes so the protocol
stops being magic.
"""
from __future__ import annotations

import json

TOOLS_LIST_RESULT = {
    "jsonrpc": "2.0",
    "id": 1,
    "result": {
        "tools": [
            {
                "name": "orders.get_order",
                "description": "Fetch an order by id for the caller tenant.",
                "inputSchema": {
                    "type": "object",
                    "required": ["order_id", "tenant_id"],
                    "properties": {
                        "order_id": {"type": "string"},
                        "tenant_id": {"type": "string",
                                      "enum": ["tenant-a", "tenant-b", "tenant-c"]},
                    },
                },
            }
        ]
    },
}

TOOLS_CALL_REQUEST = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
        "name": "orders.get_order",
        "arguments": {"order_id": "ord-synth-9001", "tenant_id": "tenant-a"},
    },
}


def render() -> str:
    return (
        "-- client -> server: tools/list result (the catalogue) --\n"
        + json.dumps(TOOLS_LIST_RESULT, indent=2)
        + "\n\n-- client -> server: tools/call request (invoke one) --\n"
        + json.dumps(TOOLS_CALL_REQUEST, indent=2)
    )

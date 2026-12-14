"""Entry point: `python -m acme_mcp_server` launches the server over stdio.

This is exactly how Claude Desktop (or any local MCP client) would start it — the
manifest's stdio transport points here. The demo runner and tests drive the tools
directly instead, so you never need a live client to see the payoffs.
"""
from .app import mcp

if __name__ == "__main__":
    mcp.run(transport="stdio")

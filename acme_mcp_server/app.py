"""The canonical acme-mcp-server instance (Topic 1 infrastructure).

`app.py` owns the one `FastMCP` object and its `lifespan` (open a shared httpx client
on startup, close it on shutdown). The production tools live in `tools/orders.py` and
register themselves onto this instance when imported — that import happens at the bottom
of this file so `mcp` already exists by the time they attach.

Logs go to stderr on purpose: over stdio, stdout carries the JSON-RPC frames, so a stray
line on stdout would corrupt the wire.
"""
from __future__ import annotations

import logging
import sys
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import httpx
from mcp.server.fastmcp import FastMCP

from .deps import AppCtx, set_ctx
from .mock_backend import make_mock_transport

logging.basicConfig(level=logging.INFO, stream=sys.stderr)
log = logging.getLogger("acme-mcp-server")


@asynccontextmanager
async def lifespan(_: FastMCP) -> AsyncIterator[AppCtx]:
    # Open the shared client once. It's bound to the in-repo mock backend, so no network.
    client = httpx.AsyncClient(
        transport=make_mock_transport(),
        base_url="https://orders-svc.acme.example.internal",
        timeout=httpx.Timeout(5.0, connect=2.0),
    )
    ctx = AppCtx(http=client)
    set_ctx(ctx)  # also expose to direct callers via deps.current_ctx()
    log.info("acme-mcp-server ready")
    try:
        yield ctx
    finally:
        await client.aclose()


# NOTE: the lesson snippet passes `version="0.1.0"` here. We omit it so construction
# never trips on an SDK version that doesn't accept that kwarg — the version lives in
# the published manifest (registration.py) instead.
mcp = FastMCP(name="acme-mcp-server", lifespan=lifespan)

# Importing the tools module registers orders.get_order / orders.create_refund onto `mcp`.
from .tools import orders as _orders  # noqa: E402,F401

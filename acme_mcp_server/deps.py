"""Shared per-process context: one httpx client, opened once, reused by every tool.

The lesson's Topic 1 opens this in `lifespan` and the handler reaches it via the MCP
request context. Because this teaching build also calls the tool functions *directly*
(from the demo runner and tests, without a live MCP client), we expose a small
`current_ctx()` accessor that lazily opens the same shared client. Both paths — the real
server and the direct call — end up using one pooled client bound to the mock backend.
"""
from __future__ import annotations

from dataclasses import dataclass

import httpx

from .mock_backend import make_mock_transport

_BASE_URL = "https://orders-svc.acme.example.internal"


@dataclass
class AppCtx:
    http: httpx.AsyncClient


_ctx: AppCtx | None = None


def current_ctx() -> AppCtx:
    global _ctx
    if _ctx is None:
        _ctx = AppCtx(http=httpx.AsyncClient(
            transport=make_mock_transport(),
            base_url=_BASE_URL,
            timeout=httpx.Timeout(5.0, connect=2.0),
        ))
    return _ctx


def set_ctx(ctx: AppCtx) -> None:
    global _ctx
    _ctx = ctx


async def aclose() -> None:
    global _ctx
    if _ctx is not None:
        await _ctx.http.aclose()
        _ctx = None

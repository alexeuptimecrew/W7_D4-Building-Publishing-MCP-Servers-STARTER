"""An in-process fake of the W3D1 Spring Boot orders-svc — real httpx calls, no network.

We hand this to `httpx.AsyncClient(transport=...)`, so the tool wrappers (Topic 3) make
genuine HTTP requests that a MockTransport answers from an in-memory table. That means
the 200 / 404 paths, the `X-Tenant` header, and the refund state-change are all real
behaviour to exercise — just without a running Java service or Postgres.
"""
from __future__ import annotations

import json

import httpx

# Synthetic seed data only — tenant-a / tenant-b, ord-synth-*. No real customers.
_ORDERS: dict[tuple[str, str], dict] = {
    ("tenant-a", "ord-synth-9001"): {"order_id": "ord-synth-9001", "tenant_id": "tenant-a",
                                     "status": "open", "total": "42.50"},
    ("tenant-a", "ord-synth-9002"): {"order_id": "ord-synth-9002", "tenant_id": "tenant-a",
                                     "status": "draft", "total": "10.00"},
    ("tenant-b", "ord-synth-7777"): {"order_id": "ord-synth-7777", "tenant_id": "tenant-b",
                                     "status": "open", "total": "99.99"},
}

_REFUNDS: list[dict] = []  # records writes so the HITL graph / E2E can show state changed


def _handler(request: httpx.Request) -> httpx.Response:
    parts = request.url.path.strip("/").split("/")
    tenant = request.headers.get("X-Tenant", "")

    # GET /orders/{id}
    if request.method == "GET" and len(parts) == 2 and parts[0] == "orders":
        row = _ORDERS.get((tenant, parts[1]))
        if row is None:
            return httpx.Response(404, json={"title": f"order {parts[1]} not found"})
        return httpx.Response(200, json=row)

    # POST /orders/{id}/refunds
    if request.method == "POST" and len(parts) == 3 and parts[0] == "orders" and parts[2] == "refunds":
        row = _ORDERS.get((tenant, parts[1]))
        if row is None:
            return httpx.Response(404, json={"title": f"order {parts[1]} not found"})
        body = json.loads(request.content or b"{}")
        _REFUNDS.append({"order_id": parts[1], **body})
        updated = {**row, "status": "refunded", "refunded_amount": body.get("amount")}
        return httpx.Response(200, json=updated)

    return httpx.Response(404, json={"title": "unknown route"})


def make_mock_transport() -> httpx.MockTransport:
    return httpx.MockTransport(_handler)


def refunds() -> list[dict]:
    return list(_REFUNDS)


def reset() -> None:
    _REFUNDS.clear()

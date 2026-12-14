"""Topic 3 — wrapping the orders service (STARTER). Implement the two tool wrappers."""
from __future__ import annotations

from decimal import Decimal

from mcp import McpError
from mcp.types import ErrorData
from pydantic import BaseModel

from acme_mcp_server.app import mcp
from acme_mcp_server.deps import current_ctx
from acme_mcp_server.fakes import traceable


class GetOrderArgs(BaseModel):
    order_id: str
    tenant_id: str
    # TODO: constrain tenant_id with pattern=r"^tenant-[abc]$" and order_id min_length=1


class CreateRefundArgs(BaseModel):
    order_id: str
    amount: Decimal
    reason: str
    tenant_id: str
    # TODO: amount gt 0; reason 4..200; tenant_id pattern; order_id min_length


@traceable(name="orders.get_order", project_name="acme-mcp-server")
async def orders_get_order(args: GetOrderArgs, jwt: str) -> dict:
    # TODO: GET /orders/{args.order_id} with Authorization: Bearer <jwt> and X-Tenant.
    #       On non-200, raise a mapped McpError (400->4001, 401/403->4030, 404->4040,
    #       429->4290, else 5030). Return r.json() on success.
    return {"order_id": args.order_id, "tenant_id": args.tenant_id, "status": "TODO"}


@traceable(name="orders.create_refund", project_name="acme-mcp-server")
async def orders_create_refund(args: CreateRefundArgs, jwt: str) -> dict:
    # TODO: POST /orders/{args.order_id}/refunds with the auth + tenant headers and a
    #       payload of {orderId, amount (as str), reason}. Map errors as above.
    return {"order_id": args.order_id, "status": "TODO"}


for _fn, _name, _desc in (
    (orders_get_order, "orders.get_order", "Fetch a single order for the caller tenant."),
    (orders_create_refund, "orders.create_refund", "Apply a refund to an existing order."),
):
    try:
        mcp.tool(name=_name, description=_desc)(_fn)
    except Exception:  # pragma: no cover
        pass

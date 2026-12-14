"""Topic 3 — the wrapper validates, forwards, and maps errors (no re-implemented logic)."""
from decimal import Decimal

import pytest
from mcp import McpError
from pydantic import ValidationError

from acme_mcp_server.tools.orders import (
    CreateRefundArgs,
    GetOrderArgs,
    orders_create_refund,
    orders_get_order,
)

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_wrapped_get_order():
    o = await orders_get_order(GetOrderArgs(order_id="ord-synth-9001", tenant_id="tenant-a"),
                               jwt="jwt_synth")
    assert o["tenant_id"] == "tenant-a"


def test_bad_tenant_rejected_before_network():
    with pytest.raises(ValidationError):
        GetOrderArgs(order_id="x", tenant_id="not-a-tenant")


async def test_refund_changes_state():
    o = await orders_create_refund(
        CreateRefundArgs(order_id="ord-synth-9001", amount=Decimal("42.50"),
                         reason="duplicate charge", tenant_id="tenant-a"),
        jwt="jwt_synth")
    assert o["status"] == "refunded"


async def test_404_maps_to_mcp_error():
    with pytest.raises(McpError):
        await orders_get_order(GetOrderArgs(order_id="ord-nope", tenant_id="tenant-a"),
                               jwt="jwt_synth")

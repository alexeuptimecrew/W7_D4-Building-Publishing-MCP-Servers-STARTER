"""Topic 7 — end-to-end against the in-repo mock backend (no Testcontainers), plus a
trace-landed check. The lesson's version boots a real Postgres + Spring container over
stdio; this adaptation drives the same chain in-process so it runs anywhere."""
import pytest

from acme_mcp_server.fakes import list_runs
from acme_mcp_server.tools.orders import GetOrderArgs, orders_get_order

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_e2e_client_to_mock_backend():
    o = await orders_get_order(GetOrderArgs(order_id="ord-synth-9001", tenant_id="tenant-a"),
                               jwt="jwt_synth")
    assert o["order_id"] == "ord-synth-9001"


async def test_traceable_run_landed():
    await orders_get_order(GetOrderArgs(order_id="ord-synth-9001", tenant_id="tenant-a"),
                           jwt="jwt_synth")
    runs = list_runs(name="orders.get_order")
    assert runs, "no @traceable run recorded"
    assert runs[-1]["outputs"]["order_id"] == "ord-synth-9001"

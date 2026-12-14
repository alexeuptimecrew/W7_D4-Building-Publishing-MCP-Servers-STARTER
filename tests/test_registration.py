"""Topic 8 — the published manifest is derived from the live server, so it can't drift."""
import pytest

from acme_mcp_server import registration

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


async def test_manifest_tools_match_live_server():
    manifest = await registration.build_registration()
    live = await registration.live_tool_names()
    assert manifest["tools"] == live
    assert "orders.get_order" in manifest["tools"]
    assert manifest["transports"]["stdio"]["args"] == ["-m", "acme_mcp_server"]

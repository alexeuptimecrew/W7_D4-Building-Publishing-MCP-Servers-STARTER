"""Topic 2 — the emitted schema constrains the model."""
import pytest

from acme_mcp_server.schemas import json_schema

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


def test_schema_forbids_extra_and_enumerates_tenant():
    s = json_schema()
    assert s["additionalProperties"] is False
    assert "enum" in s["properties"]["tenant_id"]
    assert s["properties"]["question"]["maxLength"] == 500

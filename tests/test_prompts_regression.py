"""Topic 5 — every prompt version must clear its score floor (a real regression gate)."""
import pytest

from acme_mcp_server.prompts.orders_refund import MIN_SCORE, score

pytestmark = pytest.mark.skip(reason="TODO: implement this topic, then remove this line.")


@pytest.mark.parametrize("version", ["v1", "v2", "v3"])
def test_version_meets_floor(version):
    assert score(version) >= MIN_SCORE[version]

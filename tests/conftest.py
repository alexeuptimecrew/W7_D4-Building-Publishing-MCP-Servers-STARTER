import pytest

from acme_mcp_server import mock_backend
from acme_mcp_server.fakes import reset_traces


@pytest.fixture(autouse=True)
def _clean_state():
    # Fresh recorded refunds and traces before every test.
    mock_backend.reset()
    reset_traces()
    yield

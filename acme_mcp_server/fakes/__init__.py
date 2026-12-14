"""Local stand-ins for services that would otherwise need an API key or the network.

Everything here is deliberately tiny and deterministic so the whole project runs locally
with no secrets. In a real deployment you would delete this package and
import the genuine `anthropic`, `langsmith`, `redis`, and `instructor` clients — the
call surfaces below mirror theirs closely enough that the lesson code is unchanged.
"""
from .anthropic_fake import Anthropic
from .langsmith_fake import traceable, list_runs, RUNS, reset_traces
from .redis_fake import FakeRedis
from . import instructor_fake

__all__ = [
    "Anthropic",
    "traceable",
    "list_runs",
    "RUNS",
    "reset_traces",
    "FakeRedis",
    "instructor_fake",
]

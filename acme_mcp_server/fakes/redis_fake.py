"""A minimal async fake of `redis.asyncio.Redis` — an in-memory dict, no server.

Only the handful of operations the budget gate (Topic 10) uses are implemented.
The real client talks to a Redis process; this one keeps counters in a dict so the
per-tenant daily rollup demo runs with nothing installed.
"""
from __future__ import annotations


class FakeRedis:
    def __init__(self) -> None:
        self._store: dict[str, object] = {}

    async def get(self, key: str):
        return self._store.get(key)

    async def set(self, key: str, value, *args, **kwargs):
        self._store[key] = value
        return True

    async def incrby(self, key: str, amount: int) -> int:
        self._store[key] = int(self._store.get(key, 0)) + amount
        return self._store[key]  # type: ignore[return-value]

    async def expire(self, key: str, seconds: int) -> bool:
        return True  # no real TTL needed for the demo

    async def delete(self, key: str) -> int:
        return 1 if self._store.pop(key, None) is not None else 0

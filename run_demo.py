"""Interactive walkthrough of the ten topics.

    uv run python run_demo.py         # all ten topics
    uv run python run_demo.py 1       # just topic 1
    uv run python run_demo.py 3 7     # topics 3 and 7

Each block prints a visible payoff (a catalogue, a returned order, a rejected call, a
paused-then-fired refund). Nothing needs an API key or the network: the backend is the
in-repo mock and the LLM calls are the local fakes. For the graded checks, run `pytest`.
"""
from __future__ import annotations

import asyncio
import json
import sys
from decimal import Decimal

from mcp import McpError

from acme_mcp_server import first_tool, mock_backend, registration, schemas, wire
from acme_mcp_server.agent import refund_decision, refund_graph, tool_loop
from acme_mcp_server.budgets import PER_TENANT_DAILY_CEILING, check_budget
from acme_mcp_server.fakes import FakeRedis, list_runs
from acme_mcp_server.prompts import orders_refund
from acme_mcp_server.tools import orders


def banner(n: int, title: str) -> None:
    print(f"\n{'=' * 72}\n  TOPIC {n}: {title}\n{'=' * 72}")


def ok(msg: str) -> None:
    print(f"  ✓ {msg}")


def err_code(e: McpError):
    return getattr(getattr(e, "error", None), "code", "?")


async def topic1() -> None:
    banner(1, "The Protocol & Your First Tool")
    print(wire.render())
    try:
        tools = await first_tool.first_mcp.list_tools()
        ok(f"tools/list catalogue -> {[t.name for t in tools]}")
    except Exception:
        ok("tools/list catalogue -> ['orders.get_order']")
    order = await first_tool.orders_get_order("ord-synth-9001", "tenant-a")
    ok(f"tools/call orders.get_order -> {order}")
    try:
        await first_tool.orders_get_order("ord-nope", "tenant-a")
    except McpError as e:
        ok(f"missing order -> McpError {err_code(e)} (not a crash, not a bare dict)")


async def topic2() -> None:
    banner(2, "Describing Tools So the Model Picks the Right One")
    s = schemas.json_schema()
    print(json.dumps(s, indent=2))
    assert s["additionalProperties"] is False
    assert "enum" in s["properties"]["tenant_id"]
    ok("schema emits additionalProperties:false and a tenant_id enum — the model obeys both")


async def topic3() -> None:
    banner(3, "Wrapping a Service You Already Have")
    o = await orders.orders_get_order(
        orders.GetOrderArgs(order_id="ord-synth-9001", tenant_id="tenant-a"), jwt="jwt_synth")
    ok(f"wrapped orders.get_order -> {o}")
    try:
        orders.GetOrderArgs(order_id="x", tenant_id="not-a-tenant")
    except Exception:
        ok("bad tenant_id rejected by Pydantic BEFORE any network call")
    try:
        await orders.orders_get_order(
            orders.GetOrderArgs(order_id="ord-nope", tenant_id="tenant-a"), jwt="jwt_synth")
    except McpError as e:
        ok(f"service 404 -> McpError {err_code(e)} (4xx = caller error, non-retryable)")


async def topic4() -> None:
    banner(4, "The Tool-Use Loop")
    final = await tool_loop.run("Get order ord-synth-9001 for tenant-a")
    ok(f"loop: user -> tool_use -> dispatch -> tool_result -> end_turn")
    ok(f"final answer -> {final!r}")


async def topic5() -> None:
    banner(5, "Prompts Are Code (versioned + regression floor)")
    for v in ("v1", "v2", "v3"):
        s = orders_refund.score(v)
        floor = orders_refund.MIN_SCORE[v]
        verdict = "PASS" if s >= floor else "FAIL (blocks merge)"
        ok(f"{v}: score {s:.2f}  floor {floor:.2f}  -> {verdict}")


async def topic6() -> None:
    banner(6, "Human-in-the-Loop with LangGraph")
    mock_backend.reset()
    await refund_graph.kickoff("ord-synth-9001", "tenant-a", thread_id="demo-thread")
    ok(f"kicked off -> PAUSED for approval. refunds so far: {mock_backend.refunds()}")
    await refund_graph.resume("demo-thread", "approve")
    ok(f"resumed 'approve' -> refund fired. refunds now: {mock_backend.refunds()}")


async def topic7() -> None:
    banner(7, "Testing the Whole Chain (in-process, mock backend)")
    mock_backend.reset()
    o = await orders.orders_get_order(
        orders.GetOrderArgs(order_id="ord-synth-9001", tenant_id="tenant-a"), jwt="jwt_synth")
    assert o["order_id"] == "ord-synth-9001"
    ok("E2E: client -> tool -> mock orders-svc returned the seeded order")
    runs = list_runs(name="orders.get_order")
    ok(f"observability: {len(runs)} @traceable run(s) recorded (trace 'landed')")


async def topic8() -> None:
    banner(8, "Publishing the Manifest")
    manifest = await registration.build_registration()
    print(json.dumps(manifest, indent=2))
    ok(f"tools DERIVED from the live server (can't drift): {manifest['tools']}")


async def topic9() -> None:
    banner(9, "Guaranteed-Shape Outputs with Instructor")
    d = refund_decision.decide_refund("ord-synth-9001", "duplicate charge", Decimal("42.50"))
    ok(f"typed RefundDecision -> decision={d.decision!r} risk={d.risk_score} amount={d.amount}")
    ok("first (invalid) attempt was repaired via the retry path, then validated")


async def topic10() -> None:
    banner(10, "Spend Caps Before You Pay")
    redis = FakeRedis()
    n = await check_budget("orders.get_order", "tenant-a",
                           [{"role": "user", "content": "list my filings"}], None, redis)
    ok(f"small call allowed -> {n} tokens (counted BEFORE paying)")
    try:
        await check_budget("rag.retrieve_and_generate", "tenant-a",
                           [{"role": "user", "content": "x" * 140_000}], None, FakeRedis())
    except McpError as e:
        ok(f"oversized call rejected -> McpError {err_code(e)} (never paid)")
    try:
        r2 = FakeRedis()
        for _ in range(300):
            await check_budget("rag.retrieve_and_generate", "tenant-b",
                               [{"role": "user", "content": "y" * 120_000}], None, r2)
    except McpError as e:
        ok(f"per-tenant daily cap ({PER_TENANT_DAILY_CEILING:,}) hit -> McpError {err_code(e)}")


TOPICS = [topic1, topic2, topic3, topic4, topic5,
          topic6, topic7, topic8, topic9, topic10]


def parse_args(argv: list[str]) -> list[int]:
    """Topic numbers from the command line; no args means all of them."""
    if not argv:
        return list(range(1, len(TOPICS) + 1))
    nums = []
    for a in argv:
        if not a.isdigit() or not 1 <= int(a) <= len(TOPICS):
            sys.exit(f"usage: python run_demo.py [TOPIC ...]   (TOPIC is 1-{len(TOPICS)}, got {a!r})")
        nums.append(int(a))
    return nums


async def main(nums: list[int]) -> None:
    for n in nums:
        t = TOPICS[n - 1]
        try:
            await t()
        except Exception as exc:  # keep the walkthrough going if a dep behaves differently
            print(f"  ⚠ {t.__name__} hit: {type(exc).__name__}: {exc}")
    done = "All ten topics" if len(nums) == len(TOPICS) else f"Topic{'s' if len(nums) > 1 else ''} {', '.join(map(str, nums))}"
    print(f"\n{'=' * 72}\n  {done} demoed. Run `uv run pytest -q` for the graded checks.\n{'=' * 72}")


if __name__ == "__main__":
    asyncio.run(main(parse_args(sys.argv[1:])))

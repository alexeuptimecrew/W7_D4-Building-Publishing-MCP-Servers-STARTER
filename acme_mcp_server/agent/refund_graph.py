"""Topic 6 — human-in-the-loop with LangGraph (STARTER). Build the graph."""
from __future__ import annotations


# TODO: build a StateGraph with nodes plan -> approve_refund -> execute.
#   - plan: fetch the order (orders_get_order), put a proposal on the state.
#   - approve_refund: call interrupt({...}) to PAUSE for a human; store the decision.
#   - execute: if decision == "approve", call orders_create_refund; else mark denied.
#   Compile with a MemorySaver checkpointer. Implement kickoff() and resume() to run and
#   resume the graph by thread_id (resume via Command(resume=decision)).


async def kickoff(order_id: str, tenant_id: str, thread_id: str) -> dict:
    return {"status": "TODO — not implemented"}


async def resume(thread_id: str, decision: str) -> dict:
    return {"status": "TODO — not implemented"}

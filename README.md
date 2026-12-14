# W7_D4 — Building & Publishing MCP Servers · STARTER

Same project as the solution, with each topic's core left for you to implement. The
infrastructure (mock backend, fakes, the MCP server wiring) is all in place, so the
project boots and `run_demo.py` runs immediately — the payoffs just show placeholder
("TODO") results until you fill in the code.

## Run it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) installed:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then, from the project folder:

```bash
uv sync                    # creates .venv and installs all deps (incl. dev) from uv.lock
uv run python run_demo.py  # watch the placeholders; implement a topic and re-run to light it up
uv run python run_demo.py 1    # run just one topic (1-10); several work too: `... run_demo.py 3 7`
uv run pytest -q           # tests are skipped until you implement each topic (remove the skip)
```

`uv run` always uses the project's `.venv`, so you never need to activate it. If you
also need Python itself, `uv sync` downloads a matching version (3.11+) automatically.

## Your job, topic by topic

Implement the TODO in each file; remove the `pytestmark` skip from the matching test as you go.

| # | Topic | Implement in |
| --- | --- | --- |
| 1 | Protocol & first tool | `acme_mcp_server/first_tool.py` |
| 2 | Tool schemas | `acme_mcp_server/schemas.py` |
| 3 | Wrapping a service | `acme_mcp_server/tools/orders.py` |
| 4 | Tool-use loop | `acme_mcp_server/agent/tool_loop.py` |
| 5 | Prompts as versioned code | `acme_mcp_server/prompts/orders_refund.py` |
| 6 | LangGraph human-in-the-loop | `acme_mcp_server/agent/refund_graph.py` |
| 7 | Testing end-to-end | `tests/test_e2e_mock.py` (unskip; it drives the mock backend) |
| 8 | Publishing the manifest | `acme_mcp_server/registration.py` |
| 9 | Instructor structured output | `acme_mcp_server/agent/refund_decision.py` |
| 10 | Token budgets | `acme_mcp_server/budgets.py` |

No API keys or network needed — every external service is faked in-repo (see the `fakes/`
package and `mock_backend.py`). When you finish a topic, re-run `uv run python run_demo.py <N>` and
watch that section switch from "TODO" to a real payoff.

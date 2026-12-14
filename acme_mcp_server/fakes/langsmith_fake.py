"""A fake of LangSmith's `@traceable` — records runs in memory instead of shipping them.

The real decorator exports each call to the LangSmith service over the network. Here we
just append a record to an in-process list, so the "did the trace land?" test (Topic 7)
can assert observability works without any account, key, or async exporter delay.
"""
from __future__ import annotations

import functools
import inspect

RUNS: list[dict] = []


def traceable(name: str | None = None, project_name: str | None = None, **_):
    def decorator(fn):
        run_name = name or fn.__name__

        if inspect.iscoroutinefunction(fn):
            @functools.wraps(fn)
            async def awrapper(*args, **kwargs):
                out = await fn(*args, **kwargs)
                RUNS.append({"name": run_name, "project": project_name,
                             "inputs": {"args": args, "kwargs": kwargs}, "outputs": out})
                return out
            return awrapper

        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            out = fn(*args, **kwargs)
            RUNS.append({"name": run_name, "project": project_name,
                         "inputs": {"args": args, "kwargs": kwargs}, "outputs": out})
            return out
        return wrapper

    return decorator


def list_runs(name: str | None = None, project_name: str | None = None) -> list[dict]:
    return [r for r in RUNS
            if (name is None or r["name"] == name)
            and (project_name is None or r["project"] == project_name)]


def reset_traces() -> None:
    RUNS.clear()

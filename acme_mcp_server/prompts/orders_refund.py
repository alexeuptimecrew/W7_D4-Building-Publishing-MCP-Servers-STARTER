"""Topic 5 — prompts as versioned code (STARTER). Write real templates + keep the floors."""
from __future__ import annotations

from collections.abc import Callable

MODEL = "claude-sonnet-4-5"

# TODO: write three real templates — v1 zero-shot, v2 few-shot, v3 chain-of-thought —
#       each using {order_id} {tenant_id} {reason} and staying under ~80 words.
_TEMPLATES: dict[str, str] = {"v1": "TODO {reason}", "v2": "TODO {reason}", "v3": "TODO {reason}"}


class _Chain:
    def __init__(self, invoke: Callable[[dict], str]) -> None:
        self._invoke = invoke

    def invoke(self, variables: dict) -> str:
        return self._invoke(variables)


def build_chain(version: str) -> _Chain:
    # TODO: format _TEMPLATES[version] with the variables and return the model's answer.
    #       (Offline, return a grounded sentence that cites variables['reason'].)
    return _Chain(lambda variables: "(not implemented)")


GOLDEN = [
    {"order_id": "ord-synth-1001", "tenant_id": "tenant-a", "reason": "duplicate charge",
     "must_contain": ["duplicate"]},
    {"order_id": "ord-synth-1002", "tenant_id": "tenant-b", "reason": "late delivery",
     "must_contain": ["delivery"]},
    {"order_id": "ord-synth-1003", "tenant_id": "tenant-c", "reason": "damaged item",
     "must_contain": ["damaged"]},
]
MIN_SCORE = {"v1": 0.66, "v2": 0.83, "v3": 0.83}


def score(version: str) -> float:
    chain = build_chain(version)
    passed = 0
    for case in GOLDEN:
        out = chain.invoke(case).lower()
        if all(tok in out for tok in case["must_contain"]) and len(out.split()) <= 90:
            passed += 1
    return passed / len(GOLDEN)

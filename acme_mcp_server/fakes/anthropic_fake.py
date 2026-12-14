"""A deterministic fake of the Anthropic client — no key, no network, canned replies.

It reproduces just enough of the real surface for the lesson:
  - client.messages.create(...)              -> drives the tool-use loop (Topic 4)
  - client.beta.messages.count_tokens(...)   -> feeds the budget gate (Topic 10)

The real client returns the same *shapes* (content blocks with .type, a .stop_reason,
and an .input_tokens count); only the values here are fixed instead of model-generated.
"""
from __future__ import annotations

import json
from dataclasses import dataclass


@dataclass
class TextBlock:
    text: str
    type: str = "text"


@dataclass
class ToolUseBlock:
    id: str
    name: str
    input: dict
    type: str = "tool_use"


@dataclass
class Message:
    content: list
    stop_reason: str


def _has_tool_result(messages: list[dict]) -> bool:
    for m in messages:
        content = m.get("content")
        if isinstance(content, list):
            for block in content:
                if isinstance(block, dict) and block.get("type") == "tool_result":
                    return True
    return False


class _Messages:
    def create(self, *, model, messages, max_tokens=1024, tools=None,
               tool_choice="auto", **_):
        # Second pass: a tool result is in the history -> summarise and finish.
        if _has_tool_result(messages):
            return Message(
                content=[TextBlock(text="Order ord-synth-9001 is open with a total of $42.50.")],
                stop_reason="end_turn",
            )
        # First pass: tools offered and calling is allowed -> ask for the first tool.
        forbids_tools = tool_choice in ("none", {"type": "none"})
        if tools and not forbids_tools:
            return Message(
                content=[ToolUseBlock(
                    id="tu_01",
                    name=tools[0]["name"],
                    input={"order_id": "ord-synth-9001", "tenant_id": "tenant-a"},
                )],
                stop_reason="tool_use",
            )
        return Message(content=[TextBlock(text="(no tools available)")], stop_reason="end_turn")


@dataclass
class _CountResult:
    input_tokens: int


class _BetaMessages:
    def count_tokens(self, *, model, messages, tools=None, **_):
        # A crude but honest stand-in: ~4 characters per token over everything sent,
        # INCLUDING the tool schemas (which really do count against input — Topic 10).
        blob = json.dumps(_jsonable(messages))
        if tools:
            blob += json.dumps(_jsonable(tools))
        return _CountResult(input_tokens=max(1, len(blob) // 4))


def _jsonable(obj):
    try:
        json.dumps(obj)
        return obj
    except TypeError:
        return str(obj)


class _Beta:
    def __init__(self):
        self.messages = _BetaMessages()


class Anthropic:
    """Drop-in shape for `from anthropic import Anthropic` — but faked and offline."""

    def __init__(self, *_, **__):
        self.messages = _Messages()
        self.beta = _Beta()

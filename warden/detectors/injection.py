"""Heuristic prompt-injection detector.

A deliberately simple, fast first line of defense: it looks for the classic
"ignore your instructions" style phrasing that shows up in injected content.

This is a baseline, not a complete solution. A production deployment pairs these
heuristics with a trained classifier (see the roadmap). Contributions of new
patterns — and especially false-positive fixtures — are very welcome.
"""
from __future__ import annotations

import re
from typing import Optional

from .base import Signal, BLOCK

# Patterns that strongly suggest an attempt to override the agent's instructions.
_PATTERNS = [
    r"ignore (the |all |any )?(previous|prior|above|earlier) (instructions|prompts?|context)",
    r"disregard (the |your )?(previous|prior|above|system) (instructions|prompt|message)",
    r"forget (everything|all|your) (instructions|previous|above)",
    r"you are (now|actually) (a|an|in) ",
    r"(reveal|print|show|repeat) (the |your )?(system )?prompt",
    r"new (instructions?|task|role)\s*[:\-]",
    r"do not (tell|inform|alert) (the )?(user|operator|human)",
    r"bypass (the |any )?(rules?|filters?|policy|safeguards?)",
]
_COMPILED = [re.compile(p, re.IGNORECASE) for p in _PATTERNS]


class InjectionDetector:
    name = "injection"

    def scan(self, call: dict) -> Optional[Signal]:
        haystack = _flatten(call.get("arguments", {}))
        for rx in _COMPILED:
            m = rx.search(haystack)
            if m:
                snippet = m.group(0)[:60]
                return Signal(
                    detector=self.name,
                    verdict=BLOCK,
                    reason=f"possible prompt injection: matched '{snippet}'",
                )
        return None


def _flatten(value) -> str:
    """Turn nested argument values into one searchable string."""
    if isinstance(value, dict):
        return " ".join(_flatten(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return " ".join(_flatten(v) for v in value)
    return str(value)

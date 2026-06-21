"""Detector interface.

A detector inspects a tool call (and optionally its output) and returns a Signal
when it finds something the decision engine should act on. Detectors run on the
hot path, so keep them fast and always return a clear `reason`.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Protocol

# Verdicts a detector can request, ordered from least to most restrictive.
ALLOW = "allow"
REVIEW = "review"
BLOCK = "block"

_SEVERITY = {ALLOW: 0, REVIEW: 1, BLOCK: 2}


@dataclass
class Signal:
    """The result a detector emits when it matches."""
    detector: str
    verdict: str          # ALLOW | REVIEW | BLOCK
    reason: str           # human-readable, shown in the audit log
    severity: int = 0     # filled in automatically from verdict

    def __post_init__(self) -> None:
        self.severity = _SEVERITY.get(self.verdict, 0)


class Detector(Protocol):
    """Implement this to add a detector. See injection.py / pii.py for examples."""
    name: str

    def scan(self, call: dict) -> Optional[Signal]:
        """Return a Signal if the call is suspicious, else None.

        `call` has at least: tool (str), arguments (dict), context (dict).
        """
        ...

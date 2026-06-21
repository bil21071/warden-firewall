"""PII and secret detector.

Scans outbound tool arguments for personal data and credentials. The baseline is
regex-based; a production deployment would augment it with a library such as
Microsoft Presidio for broader entity coverage and context-aware matching.

When `egress.block_pii` / `egress.block_secrets` is set in policy, the decision
engine turns these signals into BLOCK verdicts.
"""
from __future__ import annotations

import re
from typing import Optional

from .base import Signal, REVIEW

_RULES = [
    ("email",        r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"),
    ("us_ssn",       r"\b\d{3}-\d{2}-\d{4}\b"),
    ("credit_card",  r"\b(?:\d[ \-]*?){13,16}\b"),
    ("aws_key",      r"\bAKIA[0-9A-Z]{16}\b"),
    ("openai_key",   r"\bsk-[A-Za-z0-9]{20,}\b"),
    ("bearer_token", r"\bBearer\s+[A-Za-z0-9\-._~+/]{20,}=*"),
    ("private_key",  r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----"),
]
_COMPILED = [(label, re.compile(rx)) for label, rx in _RULES]

_SECRET_LABELS = {"aws_key", "openai_key", "bearer_token", "private_key"}


class PIIDetector:
    name = "pii"

    def scan(self, call: dict) -> Optional[Signal]:
        haystack = _flatten(call.get("arguments", {}))
        found = []
        kinds = set()
        for label, rx in _COMPILED:
            if rx.search(haystack):
                found.append(label)
                kinds.add("secret" if label in _SECRET_LABELS else "pii")
        if not found:
            return None
        return Signal(
            detector=self.name,
            verdict=REVIEW,  # engine may escalate to BLOCK based on egress policy
            reason=f"sensitive data in arguments: {', '.join(sorted(found))}",
        )

    @staticmethod
    def kinds(signal_reason: str) -> set:
        return {"secret"} if "key" in signal_reason or "token" in signal_reason else {"pii"}


def _flatten(value) -> str:
    if isinstance(value, dict):
        return " ".join(_flatten(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return " ".join(_flatten(v) for v in value)
    return str(value)

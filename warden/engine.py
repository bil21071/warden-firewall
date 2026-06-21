"""Decision engine.

Orchestrates one tool-call decision: run scanners, evaluate policy, then combine
everything into a single verdict (the most restrictive signal wins). Returns a
structured Decision suitable for both the API response and the audit log.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Optional

from .detectors import default_detectors
from .policy import Policy, most_restrictive, ALLOW, BLOCK


@dataclass
class Decision:
    decision: str                 # allow | block | review
    reason: str
    scanners: dict = field(default_factory=dict)
    latency_ms: int = 0

    def as_dict(self) -> dict:
        return {
            "decision": self.decision,
            "reason": self.reason,
            "scanners": self.scanners,
            "latency_ms": self.latency_ms,
        }


class Engine:
    def __init__(self, policy: Policy, detectors: Optional[list] = None):
        self.policy = policy
        self.detectors = detectors if detectors is not None else default_detectors()

    def decide(self, tool: str, arguments: dict, context: Optional[dict] = None) -> Decision:
        started = time.perf_counter()
        call = {"tool": tool, "arguments": arguments or {}, "context": context or {}}

        verdict, reason = ALLOW, "no policy or signal triggered a restriction"
        scanners: dict = {}

        # 1) run detectors
        for det in self.detectors:
            sig = det.scan(call)
            if sig is None:
                scanners[det.name] = "clean"
                continue
            scanners[det.name] = sig.reason
            v = sig.verdict
            # egress policy can escalate a PII "review" into a hard block
            if det.name == "pii":
                is_secret = ("key" in sig.reason) or ("token" in sig.reason)
                if is_secret and self.policy.egress.get("block_secrets"):
                    v = BLOCK
                elif self.policy.egress.get("block_pii"):
                    v = BLOCK
            if most_restrictive(verdict, v) != verdict:
                verdict, reason = v, sig.reason

        # 2) evaluate policy
        pol = self.policy.evaluate(tool, arguments or {})
        if most_restrictive(verdict, pol.action) != verdict:
            verdict, reason = pol.action, pol.reason

        latency = int((time.perf_counter() - started) * 1000)
        return Decision(decision=verdict, reason=reason, scanners=scanners, latency_ms=latency)

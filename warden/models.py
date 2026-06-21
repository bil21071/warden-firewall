"""API request/response models."""
from __future__ import annotations

from typing import Any, Dict

try:
    from pydantic import BaseModel, Field
except ImportError:  # pragma: no cover - models are only needed for the web API
    BaseModel = object  # type: ignore

    def Field(*_a, **_k):  # type: ignore
        return None


class DecisionRequest(BaseModel):
    agent_id: str = Field(..., description="Identity of the calling agent")
    tool: str = Field(..., description="Name of the tool being called")
    arguments: Dict[str, Any] = Field(default_factory=dict)
    context: Dict[str, Any] = Field(default_factory=dict)


class DecisionResponse(BaseModel):
    decision: str
    reason: str
    scanners: Dict[str, str] = Field(default_factory=dict)
    latency_ms: int = 0

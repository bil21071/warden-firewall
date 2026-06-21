"""Warden API — the decision endpoint your interceptor calls.

Run locally:
    uvicorn warden.main:app --reload

POST /v1/decide  ->  { decision, reason, scanners, latency_ms }
GET  /healthz    ->  { status: "ok" }
"""
from __future__ import annotations

import os

from fastapi import FastAPI

from .engine import Engine
from .policy import Policy
from .models import DecisionRequest, DecisionResponse

POLICY_PATH = os.environ.get("WARDEN_POLICY", "policies/default.yaml")

app = FastAPI(title="Warden — the Agent Firewall", version="0.1.0")

try:
    _policy = Policy.from_file(POLICY_PATH)
except Exception:  # fall back to a safe default if the file is missing
    _policy = Policy.from_dict({"default_action": "review"})

engine = Engine(_policy)


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}


@app.post("/v1/decide", response_model=DecisionResponse)
def decide(req: DecisionRequest) -> DecisionResponse:
    d = engine.decide(req.tool, req.arguments, {**req.context, "agent_id": req.agent_id})
    return DecisionResponse(**d.as_dict())

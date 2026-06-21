"""Policy engine.

Loads a declarative policy (YAML) and evaluates a tool call against it. No `eval`
is used — constraints are parsed into a tiny, safe expression checker that supports
comparisons (== != < <= > >=) and `in <named_list>`.

Policy shape (see policies/default.yaml):

    default_action: review
    lists:
      approved_accounts: ["acct_88", "acct_90"]
    tools:
      transfer_funds:
        action: review
        constraints: ["amount <= 1000", "account in approved_accounts"]
        rate_limit: 30/min
    egress:
      block_pii: true
      block_secrets: true
"""
from __future__ import annotations

import operator
from dataclasses import dataclass, field
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None

ALLOW, REVIEW, BLOCK = "allow", "review", "block"
_RANK = {ALLOW: 0, REVIEW: 1, BLOCK: 2}

_OPS = {
    "==": operator.eq, "!=": operator.ne,
    "<=": operator.le, ">=": operator.ge,
    "<": operator.lt, ">": operator.gt,
}


@dataclass
class PolicyResult:
    action: str
    reason: str
    violated: list = field(default_factory=list)


class Policy:
    def __init__(self, data: dict):
        self.default_action: str = data.get("default_action", REVIEW)
        self.tools: dict = data.get("tools", {}) or {}
        self.lists: dict = data.get("lists", {}) or {}
        self.egress: dict = data.get("egress", {}) or {}

    # ---- loading ----
    @classmethod
    def from_file(cls, path: str) -> "Policy":
        if yaml is None:
            raise RuntimeError("PyYAML is required to load policy files")
        with open(path, "r", encoding="utf-8") as fh:
            return cls(yaml.safe_load(fh) or {})

    @classmethod
    def from_dict(cls, data: dict) -> "Policy":
        return cls(data)

    # ---- evaluation ----
    def evaluate(self, tool: str, arguments: dict) -> PolicyResult:
        rule = self.tools.get(tool)
        if rule is None:
            return PolicyResult(self.default_action, f"no rule for '{tool}', using default")

        action = rule.get("action", self.default_action)
        if action == BLOCK:
            return PolicyResult(BLOCK, f"tool '{tool}' is blocked by policy")

        violated = [c for c in rule.get("constraints", []) if not self._check(c, arguments)]
        if violated:
            return PolicyResult(BLOCK, f"constraint failed: {violated[0]}", violated)

        return PolicyResult(action, f"tool '{tool}' permitted by policy ({action})")

    # ---- safe constraint checking ----
    def _check(self, constraint: str, args: dict) -> bool:
        parts = constraint.split()
        # form: <field> in <list_name>
        if len(parts) == 3 and parts[1] == "in":
            field_name, _, list_name = parts
            allowed = self.lists.get(list_name, [])
            return args.get(field_name) in allowed
        # form: <field> <op> <literal>
        if len(parts) == 3 and parts[1] in _OPS:
            field_name, op, raw = parts
            if field_name not in args:
                return False
            return _OPS[op](args[field_name], _coerce(raw))
        # unknown constraint form: fail closed
        return False


def _coerce(token: str) -> Any:
    low = token.lower()
    if low in ("true", "false"):
        return low == "true"
    try:
        return int(token)
    except ValueError:
        pass
    try:
        return float(token)
    except ValueError:
        pass
    return token.strip("'\"")


def most_restrictive(*actions: str) -> str:
    return max(actions, key=lambda a: _RANK.get(a, 0))

"""Warden CLI.

    warden policy add --tool transfer_funds --action review
    warden policy list
    warden check --tool transfer_funds --args '{"amount": 250}'

Kept intentionally small — it edits the YAML policy file and runs the engine
against an ad-hoc call so you can sanity-check rules from the terminal.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

try:
    import yaml
except ImportError:
    yaml = None

from .engine import Engine
from .policy import Policy

POLICY_PATH = os.environ.get("WARDEN_POLICY", "policies/default.yaml")


def _load_raw(path: str) -> dict:
    if not os.path.exists(path):
        return {"default_action": "review", "tools": {}}
    with open(path, "r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def _save_raw(path: str, data: dict) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        yaml.safe_dump(data, fh, sort_keys=False)


def cmd_policy_add(args) -> int:
    data = _load_raw(args.policy)
    data.setdefault("tools", {})[args.tool] = {"action": args.action}
    _save_raw(args.policy, data)
    print(f"✓ {args.tool} -> {args.action}  ({args.policy})")
    return 0


def cmd_policy_list(args) -> int:
    data = _load_raw(args.policy)
    print(f"default_action: {data.get('default_action', 'review')}")
    for tool, rule in (data.get("tools") or {}).items():
        print(f"  {tool}: {rule.get('action')}")
    return 0


def cmd_check(args) -> int:
    if yaml is None:
        print("PyYAML is required", file=sys.stderr)
        return 1
    policy = Policy.from_file(args.policy)
    engine = Engine(policy)
    arguments = json.loads(args.args) if args.args else {}
    d = engine.decide(args.tool, arguments)
    print(json.dumps(d.as_dict(), indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="warden", description="The Agent Firewall CLI")
    p.add_argument("--policy", default=POLICY_PATH, help="path to policy.yaml")
    sub = p.add_subparsers(dest="cmd", required=True)

    pol = sub.add_parser("policy", help="manage policy")
    polsub = pol.add_subparsers(dest="action_cmd", required=True)
    add = polsub.add_parser("add", help="add/update a tool rule")
    add.add_argument("--tool", required=True)
    add.add_argument("--action", required=True, choices=["allow", "block", "review"])
    add.set_defaults(func=cmd_policy_add)
    lst = polsub.add_parser("list", help="list policy rules")
    lst.set_defaults(func=cmd_policy_list)

    chk = sub.add_parser("check", help="run the engine against one call")
    chk.add_argument("--tool", required=True)
    chk.add_argument("--args", help='JSON arguments, e.g. \'{"amount": 250}\'')
    chk.set_defaults(func=cmd_check)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

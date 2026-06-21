"""Tests for the policy engine."""
from warden.policy import Policy, BLOCK, REVIEW, ALLOW, most_restrictive

POLICY = {
    "default_action": "review",
    "lists": {"approved_accounts": ["acct_88"]},
    "tools": {
        "search_web": {"action": "allow"},
        "transfer_funds": {
            "action": "review",
            "constraints": ["amount <= 1000", "account in approved_accounts"],
        },
        "delete_records": {"action": "block"},
        "query_database": {"action": "allow", "constraints": ["read_only == true"]},
    },
}


def policy():
    return Policy.from_dict(POLICY)


def test_unknown_tool_uses_default():
    assert policy().evaluate("unknown_tool", {}).action == REVIEW


def test_allow_tool():
    assert policy().evaluate("search_web", {}).action == ALLOW


def test_blocked_tool():
    assert policy().evaluate("delete_records", {}).action == BLOCK


def test_review_within_constraints():
    res = policy().evaluate("transfer_funds", {"amount": 250, "account": "acct_88"})
    assert res.action == REVIEW


def test_constraint_violation_blocks():
    res = policy().evaluate("transfer_funds", {"amount": 5000, "account": "acct_88"})
    assert res.action == BLOCK
    assert "amount <= 1000" in res.violated


def test_list_membership_constraint():
    res = policy().evaluate("transfer_funds", {"amount": 100, "account": "acct_99"})
    assert res.action == BLOCK


def test_boolean_constraint():
    ok = policy().evaluate("query_database", {"read_only": True})
    bad = policy().evaluate("query_database", {"read_only": False})
    assert ok.action == ALLOW
    assert bad.action == BLOCK


def test_most_restrictive():
    assert most_restrictive("allow", "review") == "review"
    assert most_restrictive("review", "block") == "block"
    assert most_restrictive("allow", "allow") == "allow"

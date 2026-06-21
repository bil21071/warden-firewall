<div align="center">

<img src="https://img.shields.io/badge/-WARDEN-0a0e14?style=for-the-badge&labelColor=0a0e14&color=2fe6c0" alt="Warden" height="34"/>

### The Agent Firewall

**The open-source control layer every AI agent passes through before it acts.**
Warden inspects each tool call in real time and decides — **allow**, **block**, or **review** —
so a single poisoned prompt never turns into a real-world mistake.

[![License](https://img.shields.io/badge/license-Apache--2.0-2fe6c0)](LICENSE)
[![Status](https://img.shields.io/badge/status-in%20development-ffc14d)]()
[![PRs](https://img.shields.io/badge/PRs-welcome-7b8cff)](CONTRIBUTING.md)
[![Discord](https://img.shields.io/badge/Discord-join-7b8cff)]()

[Quickstart](#-quickstart) · [How it works](#-how-it-works) · [Policies](#-policy-as-code) · [Roadmap](#-roadmap) · [Contributing](CONTRIBUTING.md)

</div>

---

> **Status: early and in active development.** The interception layer, policy engine and core
> scanners are being built in the open with design partners. Stars, issues and PRs are welcome —
> this is a great time to shape the project.

## Why Warden

AI agents are moving from *answering* to *acting* — calling APIs, querying databases, sending
messages, moving money. That power opens a new attack surface that no prompt template can close:

| Risk | What it looks like | What Warden does |
|---|---|---|
| **Prompt injection** | Hidden instructions in a web page, doc or tool output hijack the agent | Scans inputs & tool arguments **before** execution |
| **Data leakage** | The agent ships PII, secrets or proprietary data somewhere it shouldn't | Detects & redacts sensitive data on the way out |
| **Unauthorized action** | A tool gets called out of bounds — wrong account, excessive amount, destructive op | Enforces per-agent policy; holds high-impact calls for a human |

Today these are handled with scattered prompt hacks and ad-hoc reviews. There is no single,
auditable control point. **Warden is that control point.**

## ⚡ Quickstart

```bash
# 1. clone & start the firewall (runs entirely in your own environment)
git clone https://github.com/warden-firewall/warden
cd warden
docker compose up

# 2. add your first policy
warden policy add --tool transfer_funds --action review
warden policy add --tool delete_records --action block

# 3. run the console frontend (optional, in a second terminal)
cd ../warden-console
npm install
npm run dev

# 4. point your agent at the gateway and watch the decision stream
#    ✓ warden listening · shadow mode · 0 calls bypassed
```

Warden starts in **shadow mode**: it logs the decision it *would* make on every call but blocks
nothing, so you can confirm full coverage and tune thresholds with zero production risk. Flip to
enforcement when you're ready — and back to shadow with one flag if anything misfires.

## 🛡️ How it works

The agent never calls a tool directly. Every call is intercepted, judged, and only then executed —
in milliseconds, with a record kept of every decision.

```
  agent ──▶ ① intercept ──▶ ② enrich ──▶ ③ scan ──▶ ④ evaluate ──▶ ⑤ decide ──▶ ⑥ record
                                                                        │
                                              ┌─────────────────────────┼─────────────────────────┐
                                              ▼                         ▼                         ▼
                                            ALLOW                     REVIEW                     BLOCK
                                         execute tool            hold for a human          safe refusal
```

1. **Intercept** — capture the tool call before it runs (SDK, MCP gateway, or proxy)
2. **Enrich** — attach identity, tool metadata and data-sensitivity tags
3. **Scan** — run injection and PII/secret detectors on the prompt and arguments
4. **Evaluate** — check policy: allow/deny, parameter bounds, rate limits, egress rules
5. **Decide** — combine every signal into one verdict
6. **Record** — write an immutable audit entry: reason, inputs, latency

## 📜 Policy as code

Policies are declarative, reviewable and version-controlled.

```yaml
# policy.yaml
default_action: review        # unknown calls are held, not allowed

tools:
  search_web:
    action: allow
    scan_output: true         # filter results for leaked data

  query_database:
    action: allow
    constraints:
      - read_only == true
    rate_limit: 30/min

  transfer_funds:
    action: review            # always needs human approval
    constraints:
      - amount <= 1000
      - account in approved_accounts

  delete_records:
    action: block             # not permitted for this agent

egress:
  block_pii: true
  block_secrets: true
```

## 🔌 Integrations

Pick the path that fits your stack — start with one:

| Pattern | How it works | Best when |
|---|---|---|
| **SDK wrapper** | Wrap your tool-execution function; each call is checked before running | You own the agent code (Python / LangChain) |
| **MCP gateway** | Warden sits in front of your MCP servers and inspects every invocation | Your tools are exposed via MCP |
| **HTTP proxy** | Route the agent's outbound tool traffic through Warden | External HTTP APIs; framework-agnostic |

### Decision API

```jsonc
// request: interceptor → warden
{ "agent_id": "support-agent-01",
  "tool": "transfer_funds",
  "arguments": { "account": "acct_88", "amount": 250 } }

// response: warden → interceptor
{ "decision": "review",                      // allow | block | review
  "reason": "high-impact tool requires approval",
  "scanners": { "injection": "clean", "pii": "none" },
  "latency_ms": 42 }
```

## ✨ What's in the box

- **Policy engine** — declarative allow/deny, parameter constraints, rate limits, egress rules
- **Injection scanner** — heuristics + a classifier for hijacked instructions
- **Data-loss prevention** — PII / secret detection and redaction on inputs and outputs
- **Human in the loop** — approval queues via Slack / email, default-deny on timeout
- **Audit trail** — append-only, queryable record of every call and verdict
- **Operator console** — watch live traffic, tune policy, act on approvals

## 🧭 Open core

| | Open core (Apache-2.0) | Warden Cloud / Enterprise |
|---|---|---|
| Interception, policy engine, core scanners | ✅ | ✅ |
| Audit log, local console, SDK | ✅ | ✅ |
| Managed hosting | — | ✅ |
| SSO, RBAC, multi-cluster governance | — | ✅ |
| Advanced threat models, SIEM connectors, support | — | ✅ |

Individual developers and single teams never hit a paywall. The open core funds the mission;
the enterprise tier funds the company.

## 🗺️ Roadmap

- [x] **Stage 1 — Interception & policy core** *(building)* — gateway + policy engine + verdicts
- [x] **Stage 2 — Security scanners** *(building)* — injection, PII/secret, output filtering
- [ ] **Stage 3 — Approvals & console** *(next)* — human-in-the-loop + operator dashboard
- [ ] **Stage 4 — Pilot, red-team & harden** — live enforcement + open benchmark
- [ ] **Stage 5 — Behavioral detection & cloud** — anomaly detection, SIEM, managed cloud

The full roadmap lives in [GitHub Projects](https://github.com/warden-firewall/warden/projects),
and big changes go through public [RFCs](CONTRIBUTING.md#rfcs). Disagree and steer it.

## 🤝 Contributing

We'd love your help — see **[CONTRIBUTING.md](CONTRIBUTING.md)**. The fastest way in:

- Browse [`good first issue`](https://github.com/warden-firewall/warden/labels/good%20first%20issue)
- Contribute a **detector** or a **policy pack** for a popular tool — shared safety compounds
- Open an RFC to shape the roadmap

Please also read our [Code of Conduct](CODE_OF_CONDUCT.md).

## 🔒 Security

Warden is a security project, so we take its own security seriously. **Please do not open public
issues for vulnerabilities** — see **[SECURITY.md](SECURITY.md)** for responsible disclosure.

## 💬 Community

- **Discord** — chat, support, RFC discussion *(link coming soon)*
- **Discussions** — questions and ideas in [GitHub Discussions]()
- **Updates** — we build in public; follow along

## 📄 License

The Warden core is licensed under **[Apache-2.0](LICENSE)**.

<div align="center">
<sub>Warden — the Agent Firewall. Every action, inspected before it happens.</sub>
</div>

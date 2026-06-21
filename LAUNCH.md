# Launch copy — Warden

Copy-paste starting points for launch day. Edit the bracketed bits, and **don't add metrics you
can't back up** — this audience checks. Honesty ("early, in development, here's what works") plays
better than hype.

---

## Show HN

**Title**

> Show HN: Warden – an open-source firewall for AI agents that take actions

**Body**

> Hi HN. We're building Warden, an open-source control layer that sits between an AI agent's
> reasoning and its ability to act. Every tool call (function call, API request, DB query, MCP
> invocation) is intercepted, checked against policy and a few security scanners, and either
> allowed, blocked, or held for human review — with an audit record of every decision.
>
> The motivation: agents are moving from answering to *acting*, and the moment they can call APIs
> or move money, a single prompt injection or a mis-scoped tool becomes a real-world problem. Today
> that's handled with scattered prompt hacks and code review. We wanted one auditable control point,
> like a firewall but for tool calls instead of packets.
>
> What's there now: the interception layer, a declarative policy engine (allow/deny, parameter
> bounds, rate limits, egress rules), and core scanners for prompt injection and PII/secrets. It
> runs entirely in your own environment, starts in a shadow mode that logs decisions without
> blocking, and integrates via an SDK wrapper, an MCP gateway, or an HTTP proxy.
>
> It's early and in active development, and the core is Apache-2.0. We'd love feedback on the
> policy model and the detector interface, and we're especially interested in attacks we *don't*
> catch yet.
>
> Repo: [github.com/warden-firewall/warden]
> How it works / demo: [your-site-url]

**First comment (post it yourself, right after submitting)**

> A few honest caveats: this is early — Stages 3–5 on the roadmap (approvals UI, the public
> red-team benchmark, behavioral detection) aren't built yet. The hard open problem is keeping
> false positives low without weakening detection; we tune thresholds on real traffic in shadow
> mode first. Happy to go deep on the architecture or the threat model in the comments.

---

## X / Twitter thread

**1/**
> AI agents are about to do something.
>
> Call an API. Query a DB. Send money.
>
> One poisoned prompt and that action goes wrong — irreversibly.
>
> So we're building Warden: an open-source firewall for AI agents. 🧵

**2/**
> A normal firewall inspects packets.
>
> Warden inspects *tool calls*.
>
> Every action an agent wants to take is intercepted and judged before it runs:
> ✅ allow ⏸️ review ⛔ block
>
> …with an audit record of every decision.

**3/**
> The three risks it's built around:
>
> • Prompt injection — hijacked instructions hidden in inputs
> • Data leakage — PII/secrets walking out
> • Unauthorized action — the wrong tool, the wrong amount
>
> Today these are handled with prompt hacks. Warden makes them one control point.

**4/**
> Policy is code:
>
> transfer_funds → review (amount <= 1000)
> delete_records → block
> query_db → allow (read_only)
>
> Reviewable. Versioned. Runs entirely in your own cloud — we never see your traffic.

**5/**
> It starts in shadow mode: logs the decision it *would* make, blocks nothing.
>
> Confirm coverage, tune thresholds, then enforce. Rollback is one flag.
>
> Integrates via SDK, MCP gateway, or HTTP proxy.

**6/**
> Why open source? A security layer earns trust only if you can read exactly how it decides.
>
> Core is Apache-2.0. Fork it, audit it, ship community detectors and policy packs.
>
> It's early and we're building in public. ⭐ + PRs welcome:
> [github.com/warden-firewall/warden]

---

## LinkedIn / one-liner

> Warden is the open-source agent firewall — the trust layer for autonomous AI. Every tool call an
> agent makes is validated, monitored and governed in real time: allow, block, or review. Building
> in public, core is Apache-2.0. [link]

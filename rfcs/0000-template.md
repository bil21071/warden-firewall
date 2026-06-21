# RFC 0000 — <title>

- **Status:** Draft
- **Author(s):** @your-handle
- **Created:** YYYY-MM-DD
- **Tracking issue:** #____

> Copy this file to `rfcs/NNNN-short-title.md` (use the next free number) and open it as a PR.
> Discussion happens in the PR. A maintainer merges once there's rough consensus.

## Summary

One paragraph: what is this and what changes for users?

## Motivation

What problem does this solve? Who hurts today, and how? If this addresses a threat, describe the
threat model concretely. Why is the status quo not good enough?

## Guide-level explanation

Explain the proposal as if it already shipped and you're teaching it to a new contributor or user.
Use examples — policy snippets, API calls, CLI output. Show the happy path.

```yaml
# example, if relevant
```

## Reference-level explanation

The technical detail: data structures, the decision contract, new interfaces, edge cases, and how
it interacts with existing components (interception, policy engine, scanners, audit).

## Performance & security impact

Warden runs on the hot path and is itself a security control. Call out:

- Latency impact (this runs per tool call).
- New attack surface or failure modes.
- Fail-open vs fail-closed behavior.

## Drawbacks

Why might we *not* do this?

## Alternatives

What else was considered, and why is this the chosen approach?

## Unresolved questions

What's still open and should be settled during review or before stabilization?

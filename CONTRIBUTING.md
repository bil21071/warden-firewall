# Contributing to Warden

Thanks for helping build the agent firewall. Warden is open source because a security layer
earns trust only if anyone can read exactly how it makes decisions — and that includes you.

This guide gets you from clone to merged PR.

## Ways to contribute

You don't have to write core code to make a real difference:

- **🐛 Report bugs** — open an issue with steps to reproduce. (For *vulnerabilities*, use
  [SECURITY.md](SECURITY.md) instead — never a public issue.)
- **🧪 Contribute a detector** — a new injection heuristic, a PII recognizer, an output filter.
- **📦 Contribute a policy pack** — a ready-made policy for a popular tool or framework. These
  compound: one good policy protects everyone who uses that tool.
- **📖 Improve docs** — clarify the quickstart, fix a typo, add an integration example.
- **💡 Open an RFC** — propose a meaningful change to architecture or behavior.

New here? Start with a [`good first issue`](https://github.com/warden-firewall/warden/labels/good%20first%20issue).
They're scoped to take an afternoon.

## Development setup

```bash
git clone https://github.com/warden-firewall/warden
cd warden

# start the stack (firewall + datastore + console)
docker compose up

# run the test suite
make test

# run linters / formatters before committing
make lint
```

> Requirements: Docker + Docker Compose. A Python 3.11+ toolchain is needed only if you're
> working on the core service directly rather than in containers.

## Pull request flow

1. **Fork** the repo and create a branch: `git checkout -b feat/short-description`
2. **Make focused changes** — one logical change per PR is easiest to review.
3. **Add tests.** New detectors and policy logic must come with tests; bug fixes should add a
   regression test.
4. **Run `make lint` and `make test`** locally — green before you push.
5. **Write a clear PR description**: what changed, why, and how you verified it.
6. **Link the issue** it closes (`Closes #123`).

We use [Conventional Commits](https://www.conventionalcommits.org/) for titles, e.g.
`feat(scanner): add base64 secret detector` or `fix(policy): respect rate_limit on review verdict`.

A maintainer will review within a few days. Expect a couple of rounds of feedback — it's a security
tool, so we're deliberate.

## Contributing a detector

Detectors are pluggable. A detector receives a tool call (and optionally the output) and returns a
signal the decision engine combines into a verdict. Keep them:

- **Fast** — they run on the hot path; aim for low single-digit milliseconds where possible.
- **Explainable** — return a clear `reason`. "Blocked" with no reason erodes trust.
- **Tested** — include both true-positive and false-positive fixtures.

See `detectors/` for existing examples and the detector interface.

## Contributing a policy pack

A policy pack is a reviewed `policy.yaml` fragment for a specific tool or ecosystem. Include a short
README explaining the threat model it addresses and any assumptions. See `policies/community/`.

## RFCs

Large or breaking changes — new architecture, a change to the decision contract, a new verdict type
— go through a lightweight RFC:

1. Copy `rfcs/0000-template.md` to `rfcs/0000-my-proposal.md`.
2. Open it as a PR. Discussion happens in the PR.
3. A maintainer merges it once there's rough consensus. Then implementation can begin.

This keeps every major decision public and reviewable.

## Ground rules

- Be respectful — see our [Code of Conduct](CODE_OF_CONDUCT.md).
- By contributing, you agree your work is licensed under the project's [Apache-2.0](LICENSE) license.
- When in doubt, open a draft PR or a discussion early. We'd rather talk sooner than later.

Welcome aboard. 🛡️

# Security Policy

Warden is a security project. We hold our own code to the standard we ask others to trust it with.
If you find a vulnerability, thank you — please report it responsibly.

## Reporting a vulnerability

**Do not open a public issue, pull request, or discussion for security vulnerabilities.**
Public disclosure before a fix puts every user at risk.

Instead, report privately through one of:

- **GitHub Security Advisories** — use the **"Report a vulnerability"** button under the repo's
  **Security** tab (preferred — it keeps the report private and tracked).
- **Email** — `security@warden.dev` *(replace with your real address)*. If you'd like, encrypt with
  our PGP key published at `https://warden.dev/.well-known/security.txt`.

Please include:

- A description of the issue and its impact.
- Steps to reproduce, or a proof of concept.
- Affected version(s) / commit, and any relevant configuration.

## What to expect

| Stage | Target |
|---|---|
| Acknowledgement of your report | within **2 business days** |
| Initial assessment & severity | within **5 business days** |
| Fix or mitigation for valid high-severity issues | as fast as we can, coordinated with you |
| Public disclosure | **after** a fix is available, crediting you (unless you prefer otherwise) |

We practice **coordinated disclosure**: we'll agree on a timeline with you and won't disclose
details until users can update.

## Scope

In scope: the Warden core (interception, policy engine, scanners, decision engine, console, SDK)
in this repository.

Out of scope: issues in third-party dependencies (report those upstream, but do tell us so we can
pin or patch), social-engineering, and anything requiring physical access to a user's machine.

## Safe harbor

We will not pursue or support legal action against researchers who:

- Make a good-faith effort to follow this policy,
- Avoid privacy violations, data destruction, and service disruption, and
- Give us reasonable time to remediate before any public disclosure.

Thank you for helping keep Warden — and everyone who relies on it — safe.

# Community policy packs

A **policy pack** is a reviewed `policy.yaml` fragment for a specific tool or ecosystem.
Drop one in here to protect everyone who uses that tool — shared safety compounds.

## Contributing a pack

Create a folder named after the tool/ecosystem and include:

```
policies/community/<tool-name>/
├── policy.yaml      # the rules
└── README.md        # the threat model it addresses + any assumptions
```

Keep packs minimal and well-commented. Explain *why* each rule exists — a reviewer (and
the next contributor) should understand the threat without guessing.

See [CONTRIBUTING.md](../../CONTRIBUTING.md) for the full flow.

## Example skeleton

```yaml
# policies/community/github/policy.yaml
tools:
  create_repo:
    action: review
  delete_repo:
    action: block
  add_collaborator:
    action: review
```

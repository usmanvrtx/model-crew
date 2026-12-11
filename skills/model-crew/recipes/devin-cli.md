# Recipe: Devin CLI

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Subagents](https://docs.devin.ai/cli/subagents.md)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.devin/agents/<role>.md` or `.agents/agents/<role>.md` | YAML frontmatter `model` |
| Routing note | `AGENTS.md` | between `model-crew` markers |

## Valid model values

Aliases such as `sonnet`, or ids from the CLI's model list. A subagent without
`model` doesn't inherit the parent's model. It uses a routed default
subagent model, so always set `model` for every crew role.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: sonnet
allowed-tools:
  - read
---
<role prompt from references/roles.md>
```

## Verify

Delegate a small task to `investigator` and check which model ran.

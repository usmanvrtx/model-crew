# Recipe: Goose

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Custom agents](https://goose-docs.ai/docs/guides/context-engineering/custom-agents/)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.agents/agents/<role>.md` | YAML frontmatter `model` |
| Routing note | `AGENTS.md` (or `.goosehints`) | between `model-crew` markers |

Goose also reads `.goose/agents/` and `.claude/agents/`, but its docs
recommend `.agents/agents/` for shared project agents.

## Valid model values

A model name from the provider the user has configured in goose, for example
`gpt-5.5`. The agent file has no provider field, so pick models from the
provider the user is already using.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: <model name>
---
<role prompt from references/roles.md>
```

## Verify

Ask goose to delegate a small task to `investigator`, and check which model it
reports.

# Recipe: Augment (Auggie CLI)

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Subagents](https://docs.augmentcode.com/cli/subagents)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.augment/agents/<role>.md` | YAML frontmatter `model` |
| Routing note | `AGENTS.md` | between `model-crew` markers |

## Valid model values

A model name, or part of one such as `sonnet` or `haiku`. Auggie picks the
closest match. Run `auggie model list` to see what the user's plan allows.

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

Delegate a small task to `investigator` and check which model ran.

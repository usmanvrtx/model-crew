# Recipe: Kiro

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Custom agent configuration](https://kiro.dev/docs/custom-agents/configuration-reference/), [Subagents](https://kiro.dev/docs/custom-agents/subagents/)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.kiro/agents/<role>.md` (or `.json`) | frontmatter `model` |
| Coordinator model | pick it with `/model` | |

## Valid model values

The id must match one returned by Kiro's model service. Run `/model` in a chat
to list them. An unavailable model makes the first prompt fail. It doesn't
fall back to another model, so check each id.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: <model id from /model>
tools: ["read"]
---
<role prompt from references/roles.md>
```

## Caveat and verify

Kiro's docs confirm that custom agents run as subagents with their own tools
and permissions. They don't say whether a subagent uses its own `model`. Tell
the user, then run a small delegated task and check which model ran.

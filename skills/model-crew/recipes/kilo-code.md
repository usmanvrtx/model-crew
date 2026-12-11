# Recipe: Kilo Code

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Custom subagents](https://kilo.ai/docs/customize/custom-subagents)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.kilo/agents/<role>.md` (or the `agent` key in `kilo.jsonc`) | YAML frontmatter `model`, `mode: subagent` |
| Explorer override | `.kilo/agents/explore.md` | the built-in subagent is named `explore` |
| Coordinator model | pick it in Kilo's model selector | |
| Routing note | `AGENTS.md` | between `model-crew` markers |

## Valid model values

Use `provider/model-id`, for example `anthropic/claude-sonnet-4-20250514`. A
subagent with no `model` uses the calling agent's model.

## Agent file template

```markdown
---
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
mode: subagent
model: <provider/model-id>
permission:
  edit: deny
---
<role prompt from references/roles.md>
```

The file name is the agent name.

## Verify

Restart Kilo, then delegate a small task to `investigator`.

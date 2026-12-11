# Recipe: Cursor

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Subagents](https://docs.grok.com/build/agents-window/subagents)
(`cursor.com/docs/subagents` redirects there)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.cursor/agents/<role>.md` | YAML frontmatter `model` |
| Coordinator model | none in project files | pick it in Cursor's model picker |
| Routing note | `AGENTS.md` | between `model-crew` markers |

Cursor also reads `.claude/agents/`, but `.cursor/agents/` wins when names
clash. If the repo already has Claude Code agents, write Cursor's own files
instead of relying on that compatibility.

The docs say the terminal UI reads `.grok/agents/`, not `.cursor/agents/`.
Ask which one the user works in.

## Valid model values

`inherit` (the default) or a model id from Cursor's model picker. An id can
take options in brackets, for example `claude-opus-5[effort=high]` or
`composer-2.5[fast=true]`. Suggest the picker's fastest model for light roles.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: <model id>
---
<role prompt from references/roles.md>
```

## Caveat and verify

The docs say that a blocked or unavailable model falls back to a compatible
one, without failing. Cursor forum reports from 2026 say some versions ignore a subagent's `model`
and run the parent's model or a "fast" model instead. Tell the user about
this. Ask them to check the model shown on the subagent's run in the Agents
window after a small test task.

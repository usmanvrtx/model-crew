# Recipe: Gemini CLI

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Subagents](https://geminicli.com/docs/core/subagents.md)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.gemini/agents/<role>.md` | YAML frontmatter `model` |
| Explorer override | `.gemini/settings.json` | `agents.overrides.codebase_investigator` (set `model` there) |
| Coordinator model | pick it with `/model` | |
| Routing note | `GEMINI.md` (or `AGENTS.md` if the project uses that) | between `model-crew` markers |

Subagents are on by default. If `experimental.enableAgents` is `false` in the
settings, tell the user to turn it on.

## Valid model values

`inherit` (the default) or a Gemini model name, such as
`gemini-3-flash-preview` for light roles. Use `/model` to see what the user
can use.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: <model name>
---
<role prompt from references/roles.md>
```

`name` (lowercase, hyphens or underscores) and `description` are required.
Leaving out `tools` gives the agent every tool. For read-only roles, add a
`tools` list with only the read and search tools. Take the exact tool names
from the Gemini CLI docs or `/tools`, and don't guess them.

## Verify

Run `/agents` to see the new agents, then delegate a small task to
`investigator`.

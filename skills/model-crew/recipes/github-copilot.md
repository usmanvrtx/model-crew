# Recipe: GitHub Copilot (VS Code and Copilot CLI)

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md), [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.github/agents/<role>.agent.md` | YAML frontmatter `model` |
| Coordinator model | pick it in the Copilot model picker | |
| Routing note | `.github/copilot-instructions.md` or `AGENTS.md` | between `model-crew` markers |

VS Code also reads `.claude/agents/`. Prefer `.github/agents/` for Copilot.

## Valid model values

In VS Code, `model` takes one model or a list, and Copilot uses the first one
that is available. GitHub's cloud agent reference documents a single name only,
so write one name if the team uses it. Take the names from the Copilot model picker. Add
`model-policy: required` only if the user wants that model enforced.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
tools: ['read', 'search']
model: <model name>
---
<role prompt from references/roles.md>
```

For the coordinator to delegate, its agent needs the `agent` tool in
`tools`. Crew agents stay callable as subagents unless
`disable-model-invocation: true` is set.

## Verify

Ask Copilot in agent mode to "use the investigator agent to list the
top-level folders", then check which model the subagent's run shows.

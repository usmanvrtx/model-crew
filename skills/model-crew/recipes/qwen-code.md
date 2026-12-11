# Recipe: Qwen Code

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Sub-agents](https://qwenlm.github.io/qwen-code-docs/en/users/features/sub-agents/)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One agent per role | `.qwen/agents/<role>.md` | YAML frontmatter `model` |
| Routing note | `QWEN.md` or `AGENTS.md` | between `model-crew` markers |

## Valid model values

- `inherit`: the main session's model (the default)
- `fast`: the configured `fastModel`, a good choice for light roles
- a model id, such as `glm-5`
- `authType:modelId`, such as `openai:gpt-4o`, to name the provider too

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: fast
---
<role prompt from references/roles.md>
```

## Verify

Delegate a small task to `investigator` and check which model ran.

# Recipe: Factory Droid

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Custom droids (subagents)](https://docs.factory.com/harness/subagents.md)

## Where things go

| What | File | Key |
| --- | --- | --- |
| One droid per role | `.factory/droids/<role>.md` | YAML frontmatter `model`, `reasoningEffort` |
| Routing note | `AGENTS.md` | between `model-crew` markers |

## Valid model values

`inherit` (the default), a public model id from Factory's Models page such as
`claude-opus-5-5`, or a `custom:` id for bring-your-own-key models (see
`droid exec --help`). `reasoningEffort` is `low`, `medium` or `high`, and it
is ignored when `model` is `inherit`.

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
model: <model id>
reasoningEffort: medium
tools: read-only
---
<role prompt from references/roles.md>
```

The body can't be empty. For `tester`, use `tools: ["Read", "Grep", "Glob", "Edit", "Create", "Execute"]`.

## Verify

Delegate a small task to `investigator` and check which model ran.

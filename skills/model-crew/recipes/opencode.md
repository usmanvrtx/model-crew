# Recipe: OpenCode

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Agents](https://opencode.ai/docs/agents/),
[Config](https://opencode.ai/docs/config/), [CLI](https://opencode.ai/docs/cli/commands/)

## Where things go

| What | File | Key |
| --- | --- | --- |
| Coordinator model | `opencode.json` (or `.opencode/opencode.json`) | top-level `"model"` |
| One agent per role | `.opencode/agents/<role>.md` | YAML frontmatter `model`, `mode: subagent` |
| Explorer override | `.opencode/agents/explore.md` | the built-in subagent is named `explore` |
| Routing note | `AGENTS.md` | between `model-crew` markers |

## Valid model values

The format is `provider/model-id`, for example `anthropic/claude-sonnet-5-5`.
Run `opencode models` to list the models this user can actually use, and only
offer ids from that list. OpenCode works with many providers, so the user may
mix them, for example a Claude coordinator with a local or cheaper model for
the crew.

| Tier | Suggest |
| --- | --- |
| frontier (coordinator) | the strongest model from `opencode models` |
| mid | a mid-size model from the same list |
| light / lightest | the smallest or fastest model from the list |

If a subagent has no `model`, it uses the model of the agent that called it.
That is the behaviour this skill fixes.

## Agent file template

The permission syntax depends on the version, so run `opencode --version`
first. Never put both `permission` and `permissions` in one file.

OpenCode 2 ([migration guide](https://opencode.ai/docs/migrate-v1)):

```markdown
---
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
mode: subagent
model: anthropic/claude-sonnet-5-5
permissions:
  - action: edit
    resource: "*"
    effect: deny
---
<role prompt from references/roles.md>
```

OpenCode 1:

```markdown
---
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change.
mode: subagent
model: anthropic/claude-sonnet-5-5
permission:
  edit: deny
---
<role prompt from references/roles.md>
```

- The file name is the agent name (`reviewer.md` gives `reviewer`).
- `description` is required.
- Read-only roles get the edit deny rule. Leave it out for `tester`.

## Slash command

OpenCode's `/` menu does not list skills (checked in 2.2.0). You can still
mention `@model-crew`. To get `/model-crew`, copy
[commands/model-crew.md](../commands/model-crew.md) from this skill to
`.opencode/commands/model-crew.md` in the project, or to
`~/.config/opencode/commands/model-crew.md` for all projects.

## Reload and verify

- Restart OpenCode after writing the files.
- Manual check: mention `@investigator` with a small task and check which
  model it ran on.

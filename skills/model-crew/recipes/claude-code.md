# Recipe: Claude Code

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Subagents](https://code.claude.com/docs/en/sub-agents),
[Model configuration](https://code.claude.com/docs/en/model-config)

## Where things go

| What | File | Key |
| --- | --- | --- |
| Coordinator model | `.claude/settings.json` | `"model"` (merge into the existing JSON, don't replace it) |
| One agent per role | `.claude/agents/<role>.md` | YAML frontmatter `model` |
| Explorer override | `.claude/agents/Explore.md` | a project agent named `Explore` replaces the built-in one |
| Routing note | `CLAUDE.md` | between `model-crew` markers |

## Valid model values

The aliases are `fable`, `opus`, `sonnet` and `haiku`. You can also use a full
model id, such as `claude-opus-5-5`, or `inherit`, which uses the
coordinator's model.

| Tier | Suggest |
| --- | --- |
| frontier (coordinator) | `opus`, or `fable` for the hardest work |
| mid | `sonnet` |
| light / lightest | `haiku` |

## Agent file template

```markdown
---
name: reviewer
description: Reviews code changes for bugs, security issues and missing tests. Use after any code change, before finishing.
tools: Read, Grep, Glob, Bash
model: sonnet
---
<role prompt from references/roles.md>
```

- `name` and `description` are required. The description decides when the
  coordinator delegates, so say when to use the agent.
- `tools`: leave out `Edit` and `Write` for read-only roles. For `tester`,
  include `Edit, Write, Bash`.

For the explorer override, use `name: Explore`, the investigator's
description, tool list (`Read, Grep, Glob, Bash`), model and role prompt.

## What can override the file's model

- A `model` passed when the subagent is started beats the file's `model`. When
  you delegate to a crew role, don't pass one.
- The `CLAUDE_CODE_SUBAGENT_MODEL` environment variable applies only to agents
  with no `model` of their own. With `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` also
  set, Claude Code ignores every file's `model`. If either is set, tell the
  user.

## Reload and verify

- Claude Code watches `.claude/agents/`, so new files load within a few
  seconds without a restart. If an agent doesn't show up, restart Claude Code.
- The coordinator model in `.claude/settings.json` applies from the next
  session.
- Manual check: delegate a small task, then run `/tasks`. It shows the model
  on each subagent's row.

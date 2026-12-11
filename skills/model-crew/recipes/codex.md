# Recipe: OpenAI Codex

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents.md),
[Config basics](https://learn.chatgpt.com/docs/config-file/config-basic.md)

## Where things go

| What | File | Key |
| --- | --- | --- |
| Coordinator model | `.codex/config.toml` | top-level `model` |
| One agent per role | `.codex/agents/<role>.toml` (one agent per file) | `model`, `model_reasoning_effort` |
| Explorer override | `.codex/agents/explorer.toml` | a custom agent named `explorer` replaces the built-in one |
| Fallback for other subagents (optional) | `.codex/config.toml` | `[agents]` `default_subagent_model`, `default_subagent_reasoning_effort` |
| Routing note | `AGENTS.md` | between `model-crew` markers |

Codex loads a project's `.codex/` folder only when the user trusts the
project. Tell the user this.

## Valid model values

Model ids change often, so don't hardcode them. Ask the user to open the
`/model` picker in Codex and pick from it, or read the ids from their existing
`~/.codex/config.toml`. Suggest by tier:

| Tier | Suggest |
| --- | --- |
| frontier (coordinator) | the strongest model in `/model`, effort `high` |
| mid | a strong model, effort `medium` |
| light / lightest | the smallest or fastest model listed (often a "mini" variant), effort `low` |

## Agent file template

```toml
name = "reviewer"
description = "Reviews code changes for bugs, security issues and missing tests. Use after any code change."
model = "<model id from /model>"
model_reasoning_effort = "medium"
developer_instructions = """
<role prompt from references/roles.md>
"""
```

- `name`, `description` and `developer_instructions` are required.
- Codex ignores `sandbox_mode` in agent files, because subagents inherit the
  parent's sandbox. So the role prompt must state the read-only rule itself.

## Reload and verify

- Restart Codex after writing the files.
- Manual check: ask Codex to "use the investigator agent to list the
  top-level folders", then check that the subagent ran with the chosen model.

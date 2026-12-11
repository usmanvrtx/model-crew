# Agent support index

Last verified: 2026-12-11. Find the host agent by its markers, then open its
recipe. For an agent that isn't listed, follow
`references/research-checklist.md`.

| Agent | Markers in the repo | Support | Recipe |
| --- | --- | --- | --- |
| Claude Code | `.claude/`, `CLAUDE.md` | Full | [claude-code.md](claude-code.md) |
| OpenAI Codex | `.codex/`, `AGENTS.md` | Full | [codex.md](codex.md) |
| OpenCode | `.opencode/`, `opencode.json` | Full | [opencode.md](opencode.md) |
| Cursor | `.cursor/` | Full, but see the recipe's caveat | [cursor.md](cursor.md) |
| Gemini CLI | `.gemini/`, `GEMINI.md` | Full | [gemini-cli.md](gemini-cli.md) |
| GitHub Copilot | `.github/agents/`, `.github/copilot-instructions.md` | Full | [github-copilot.md](github-copilot.md) |
| Kilo Code | `.kilo/`, `kilo.jsonc` | Full | [kilo-code.md](kilo-code.md) |
| Kiro | `.kiro/` | Likely; not confirmed in the docs | [kiro.md](kiro.md) |
| Goose | `.goose/`, `.goosehints`, `.agents/agents/` | Full | [goose.md](goose.md) |
| Devin CLI | `.devin/`, `.agents/agents/` | Full | [devin-cli.md](devin-cli.md) |
| Augment (Auggie CLI) | `.augment/` | Full | [augment.md](augment.md) |
| Factory Droid | `.factory/` | Full | [factory-droid.md](factory-droid.md) |
| Qwen Code | `.qwen/`, `QWEN.md` | Full | [qwen-code.md](qwen-code.md) |
| Aider | `.aider.conf.yml`, `.aider*` | Partial: architect, editor and weak models, no subagents | [aider.md](aider.md) |
| Roo Code | `.roomodes`, `.roo/` | Partial: per-mode models, set in the UI only. Discontinued May 2026 | [roo-code.md](roo-code.md) |
| Amp | `.amp/`, `AGENTS.md` | Not supported: custom agents and their models come from plugins, not project files ([docs](https://ampcode.com/docs/models-and-subagents)) | none |
| Cline | `.clinerules` | Not supported: has subagents but no per-subagent model setting ([docs](https://docs.cline.bot/features/subagents)) | none |
| Windsurf (IDE) | `.windsurf/` | Unknown: no documented per-subagent model setting | research it |

`AGENTS.md` alone doesn't identify an agent, because many agents read it. Ask
the user if it's the only marker.

For "Not supported", tell the user plainly, and offer only the routing note in
the project instructions file. Don't write config the agent will ignore.

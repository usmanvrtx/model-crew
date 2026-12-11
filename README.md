# Model Crew

**Your frontier model coordinates. Lighter models do the legwork.**

Most coding agents run every subagent (reviews, test runs, codebase searches)
on the same expensive model you picked for the main session. Model Crew is an
[Agent Skill](https://agentskills.io) that fixes this. It asks which model
should coordinate and which lighter model should handle each kind of work,
then writes your project's own agent config.

```
            ┌──────────────────────────────┐
            │  Coordinator (frontier)      │  plans, decides, edits
            └──────┬──────────┬────────┬───┘
                   │          │        │  delegates
            ┌──────▼───┐ ┌────▼───┐ ┌──▼───────────┐
            │ reviewer │ │ tester │ │ investigator │
            │   mid    │ │ light  │ │   lightest   │
            └──────────┘ └────────┘ └──────────────┘
```

## Works in any agent

The skill doesn't hardcode one tool. It tells the agent running it to:

1. Work out which agent it is running in.
2. Use a bundled **recipe** if one exists (15 agents ship with one), or
   **research its own docs** if not.
3. Ask you for the coordinator model and a model for each role.
4. Show you the planned files and wait for your OK.
5. Write the config, add a short delegation note to `CLAUDE.md` / `AGENTS.md`,
   and verify the result.

Everything it writes is plain, committed project config. It keeps working if
you uninstall the skill, and your whole team gets it through git.

### Supported agents

| Support | Agents |
| --- | --- |
| **Full** (recipe included) | Claude Code, OpenAI Codex, OpenCode, Cursor\*, Gemini CLI, GitHub Copilot, Kilo Code, Kiro\*, Goose, Devin CLI, Augment (Auggie), Factory Droid, Qwen Code |
| **Partial** | Aider (architect, editor and weak models, no subagents), Roo Code (per-mode models, set in the UI only; discontinued May 2026) |
| **Not supported** | Amp (model set by plugins only), Cline (no per-subagent model) |
| **Any other agent** | The skill researches the agent's own docs and tells you whether it can be done |

\* Cursor: some versions are reported to ignore a subagent's model. Kiro: the
docs don't confirm that subagents use their own model. The skill warns you
and asks you to verify.

Details and file paths for each agent are in
[`skills/model-crew/recipes/INDEX.md`](skills/model-crew/recipes/INDEX.md).

## Install

**Any agent (recommended, needs Node.js 22.20 or later):**

```bash
npx skills add usmanvrtx/model-crew        # this project
npx skills add usmanvrtx/model-crew -g     # all your projects
```

**Claude Code plugin:**

```bash
claude plugin marketplace add usmanvrtx/model-crew
claude plugin install model-crew@model-crew
```

**Manual:** copy `skills/model-crew/` into your agent's skills folder:

| Agent | Project folder | Global folder |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex, OpenCode, Cursor, Gemini CLI, Copilot | `.agents/skills/` | see your agent's docs |

## Use

In your project, run:

- Claude Code: `/model-crew`, or `/model-crew:model-crew` if you installed the plugin
- Codex: `$model-crew`
- Anything else: "set up model crew for this project"

Answer the questions, approve the plan, and commit the files. Run it again
any time you want to change models. It remembers your choices in
`.model-crew.json`.

## Default roles

| Role | Job | Edits code? | Suggested tier |
| --- | --- | --- | --- |
| `reviewer` | Reviews diffs for bugs, security and missing tests | No | mid |
| `tester` | Writes and runs tests | Test files only | light |
| `investigator` | Searches code, logs and docs | No | lightest |

You can drop any role or add your own during setup.

Reviewer and investigator are meant to be read-only. Where an agent gives them
a shell (as in Claude Code, which they need for `git diff`), that rule is an
instruction in the prompt, not a hard block.

## Repo layout

```
skills/model-crew/
├── SKILL.md                     the instructions the agent follows
├── recipes/                     one recipe per agent + INDEX.md support table
└── references/                  role prompts, research checklist
.claude-plugin/                  Claude Code plugin + marketplace manifest
tests/                           consistency checks
```

## Contributing

The easiest contribution is a recipe for another agent. Run the skill in that
agent, let it fill in `references/research-checklist.md`, and open a PR that
adds `skills/model-crew/recipes/<agent>.md`.

Run the checks before you open a PR:

```bash
python3 -m unittest discover -s tests
```

To check a real setup in Claude Code (makes model calls), follow the steps in
`tests/e2e/claude_code_e2e.py`.

## License

MIT

<div align="center">

# 🧑‍✈️ Model Crew

### Stop paying top-tier prices for routine work.

Your best model plans. Lighter models do the legwork.

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Version 0.2.0](https://img.shields.io/badge/version-0.2.0-green)
![Works across coding agents](https://img.shields.io/badge/works-across%20coding%20agents-8A2BE2)

[**Quick start**](#-quick-start) · [**Why**](#-why-model-crew) · [**Your crew**](#-meet-your-crew) · [**FAQ**](#-faq)

<img src="assets/hero.svg" alt="A top-tier coordinator model delegates to a mid-model reviewer, a light-model tester and a lightest-model investigator" width="100%">

</div>

## 🤔 Why Model Crew?

Would you ask your most senior engineer to search for a file? Your coding agent
often does exactly that: one powerful, expensive model for **every** job.

<div align="center">
<img src="assets/before-after.svg" alt="Without Model Crew every job uses the top-tier model. With it, only planning does." width="100%">
</div>

| | What you get |
| --- | --- |
| 💸 | **Lower cost.** Routine work is billed at lighter-model rates |
| 🔋 | **Longer limits.** Your top model's quota goes to the hard problems |
| ⚡ | **Faster routine tasks.** Lighter models usually answer sooner |
| 🧹 | **A cleaner main session.** Subagents do the reading and report only the result |
| 👀 | **A second pair of eyes.** The reviewer starts fresh, without the author's assumptions |
| 🤝 | **One setup for the team.** The config lives in git |

> [!NOTE]
> How much you save depends on your models, your prices and how much work gets
> delegated. Delegating a very small task can cost more than doing it directly.

## 🚀 Quick start

<div align="center">
<img src="assets/steps.svg" alt="Three steps: install, choose models, approve the plan" width="100%">
</div>

**1. Install** in your project folder (needs Node.js 22.20 or later):

```bash
npx skills add usmanvrtx/model-crew
```

**2. Run it.** Type `/` in your agent and pick `model-crew`:

```text
/model-crew
```

**3. Answer a few questions, approve the plan, and commit the new files.**

## 👀 What it looks like

An example setup. The exact wording and file names depend on your coding agent.

```text
You:    /model-crew

Agent:  Which model should coordinate?          → top-tier model
        Keep reviewer, tester, investigator?    → yes
        Models for each role?                   → mid, light, lightest

        Plan:
          coordinator setting                   top-tier model
          reviewer agent file                   mid model
          tester agent file                     light model
          investigator agent file               lightest model
          project instructions file             delegation note
          .model-crew.json                      your choices
        Approve?                                → yes
```

Nothing is written before you approve.

## 👥 Meet your crew

| Role | Job | Edits code? | Suggested tier |
| --- | --- | --- | --- |
| `reviewer` | Reviews diffs for bugs, security and missing tests | No | mid |
| `tester` | Writes and runs tests | Test files only | light |
| `investigator` | Searches code, logs and docs | No | lightest |

You can drop any role or add your own.

These edit limits are instructions in each agent's prompt. Where an agent can
run shell commands, they are not a hard block.

## 💬 Ways to start it

How you start a skill depends on your coding agent. Use the one it supports:

| Style | Type |
| --- | --- |
| Slash command | `/model-crew` |
| Dollar mention | `$model-crew` |
| At mention | `@model-crew` |
| Plain sentence | `set up model crew for this project` |

Setup starts straight away. You can add what you want after the name, such as
`/model-crew change the tester model`.

**No `/model-crew` in the menu?** Some agents don't list skills there. Copy
[the command file](skills/model-crew/commands/model-crew.md) into your agent's
commands folder, then restart the agent.

Run it again any time to change models, add a role or drop one. It remembers
your choices in `.model-crew.json`.

## 📚 More

<details>
<summary><b>How it works</b></summary>

1. Works out which agent it is running in.
2. Uses a bundled **recipe** for that agent, or reads the agent's own docs.
3. Asks which model should coordinate and which model each role gets.
4. Shows the files it will create, change or delete, and waits for your OK.
5. Writes the config and a short delegation note in your project instructions file.
6. Checks the result.

Everything it writes is plain project config. It keeps working if you uninstall
the skill, and your team gets it through git.

</details>

<details>
<summary><b>Install options (all projects, or by hand)</b></summary>

```bash
npx skills add usmanvrtx/model-crew -g     # all your projects
```

Or copy it by hand:

```bash
git clone https://github.com/usmanvrtx/model-crew.git
```

Then copy `model-crew/skills/model-crew/` into your coding agent's skills
folder. Your agent's documentation says where that folder is.

</details>

<details>
<summary><b>Which agents work?</b></summary>

Model Crew works with any coding agent that supports Agent Skills and lets you
choose a model for each subagent. If an agent can't do that, the skill tells
you before it writes anything.

See [the support index](skills/model-crew/recipes/INDEX.md) for which agents
have a ready-made recipe. Recipes are written from each agent's documentation
and have not all been tried inside the agent itself.

</details>

<details>
<summary><b>Update and uninstall</b></summary>

```bash
npx skills update model-crew
npx skills remove model-crew
```

Uninstalling the skill leaves your config in place. To undo the setup too,
delete the files listed in `.model-crew.json`, the block between the
`model-crew` markers in your instructions file, and any model setting it added.

</details>

## ❓ FAQ

**Which model actually ran?** Each recipe says how to check it in your coding
agent.

**A role is not using its model.** Reload or restart your agent, and check that
no global setting overrides subagent models.

**I already have an agent called `reviewer`.** It is not overwritten. The skill
asks whether to change only its model or create `crew-reviewer`.

## 🛠️ Contributing

The easiest contribution is a recipe for another agent. Run the skill in that
agent, let it fill in `references/research-checklist.md`, and open a PR that
adds `skills/model-crew/recipes/<agent>.md`.

```
skills/model-crew/
├── SKILL.md       the instructions the agent follows
├── commands/      slash command file for agents that need one
├── recipes/       one recipe per agent + INDEX.md support table
└── references/    role prompts, research checklist
assets/            README illustrations
tests/             consistency checks
```

Run the checks before you open a PR:

```bash
python3 -m unittest discover -s tests
```

## 📄 License

[MIT](LICENSE)

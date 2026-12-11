---
name: model-crew
description: Assigns a model to each kind of work in this project, so a frontier model coordinates and lighter, cheaper models run subagent work such as code review, testing and investigation. Works in any coding agent. It identifies the agent it is running in, follows a bundled recipe or researches that agent's own docs, asks the user which models to use, writes the project config, and verifies it. Use when the user wants different models for subagents, wants to cut token cost, or says "set up model crew".
license: MIT
argument-hint: "[what to change]"
metadata:
  author: model-crew contributors
  version: "0.2.0"
---

# Model Crew

Goal: the main session (the **coordinator**) runs on a frontier model, and each
subagent role (the **crew**) runs on a model the user picked for that kind of
work. You do this by writing the project's own agent configuration, so it keeps
working after this skill is gone and the whole team gets it through git.

## Starting

The user may start this skill with a command (such as `/model-crew`), a mention
or a sentence. If they add no other request, don't ask what they want to do:
begin step 1 at once. If `.model-crew.json` exists, follow **Re-runs** under
step 5. Treat any text after the command as what they want changed.

## Rules

- Never invent a config key, file path or model id. Use a recipe from
  `recipes/`, or the agent's official documentation. If you can't confirm
  something, tell the user and ask.
- Write nothing until the user approves the plan in step 4.
- Write to project files by default (the repo). Only write to user-level
  config such as `~/...` if the user asks for it.
- Never read, copy or write API keys or other secrets.
- When you re-run, keep the user's hand edits. This skill owns only the model
  lines, the routing note between its markers, and the files and entries listed
  in `.model-crew.json`.

## Step 1: Identify the host agent

Work out which agent you are running in. Your own system context usually says
so. Then check the repo for the agents' marker files:

[recipes/INDEX.md](recipes/INDEX.md) lists the markers (folders and files)
for 18 agents, and how well each one supports per-role models.

If more than one agent is present, ask the user which ones to configure. You
can configure several at once. Configure your own host agent first, because
that is the only one you can verify.

## Step 2: Learn how this agent configures subagent models

If [recipes/INDEX.md](recipes/INDEX.md) has a recipe for the agent, read that
recipe and use it. If the index marks the agent "Not supported" or "Partial",
tell the user what that means before you go on.

If there is no recipe, research it yourself and fill in
[references/research-checklist.md](references/research-checklist.md). Use, in
order: the agent's built-in help or docs command, its official docs site, then
its source repository. Do not rely on blog posts alone.

You need these five answers before you continue:

1. Can a project define its own subagents or roles? In which file and format?
2. Can each subagent have its own model? Which field holds it?
3. Which model ids are valid here, and how can the user list them?
4. What are the built-in subagents (for example an explorer), and can a
   project override them?
5. Is there a setting for the coordinator's (main session's) model?

If the agent **cannot** set a model per subagent, say so plainly. Offer the
closest option it does have, such as one shared model for all subagents, or a
routing note only. Never fake support.

## Step 3: Interview the user

Ask these questions. Use the agent's question or choice UI if it has one.
Offer defaults so the user can simply say yes.

1. **Coordinator model.** Which frontier model runs the main session? Suggest
   the strongest model the recipe lists. If this agent has no project setting
   for it, tell the user to pick it in the agent's model picker.
2. **Roles.** The defaults are below. Ask the user whether to keep them, drop
   any, or add a custom role (name, one-line job, read-only or not).
3. **Model per role.** Suggest a model by tier from the recipe, and accept any
   valid model id.
4. **Explorer override.** Should the agent's built-in explorer subagent also
   run on the investigator's model? Default: yes.

| Role | Job | Writes code? | Suggested tier |
| --- | --- | --- | --- |
| `reviewer` | Reviews diffs for bugs, security and missing tests | No | mid |
| `tester` | Writes and runs tests, reports failures | Test files only | light |
| `investigator` | Searches the codebase and logs, answers "where/why" questions | No | lightest, fastest |

The role prompts are in [references/roles.md](references/roles.md).

## Step 4: Show the plan and wait

Before you build the plan, check for name clashes. A clash is an agent file for
a role (or for the explorer override) that already exists and that
`.model-crew.json` doesn't list: the user wrote it. Never overwrite it. Ask
whether to change only its model line or to create the role under another name,
such as `crew-reviewer`. If they keep their own agent next to yours, tell them
both can be picked for the same work.

Then show one short table: each file you will create, change or **delete**, and
the model each role gets. For files that already exist, show the diff. If a
read-only role keeps a shell tool, say that "read-only" is then only an
instruction in its prompt, not something the agent enforces. Ask the user to
approve. Stop here until they say yes.

## Step 5: Write the config

1. For each new role, write one agent file in the format the recipe or your
   research gave you, under the name agreed in step 4. Use the role prompt from
   `references/roles.md`. For a file this skill wrote earlier, change only its
   model line.
2. If the user chose the explorer override, write it the way the recipe says.
3. If the user chose a coordinator model and the agent has a project setting
   for it, set it.
4. Add a routing note to the project instructions file (`CLAUDE.md`,
   `AGENTS.md`, or whatever this agent reads). Put it between markers, and
   replace only what is between them on re-runs. Write one line for each role
   you configured, using the agent's real name (`crew-reviewer` if you renamed
   it). Leave out dropped roles and add custom ones. This is the default case:

   ```markdown
   <!-- model-crew:start -->
   ## Delegation
   Delegate to subagents instead of doing this work yourself:
   - Code review after changes → `reviewer`
   - Writing or running tests → `tester`
   - Searching code, logs or docs → `investigator`
   Keep planning, decisions and final edits in the main session.
   <!-- model-crew:end -->
   ```

5. If the recipe has a **Slash command** section, add that command file to the
   project so the team can type `/model-crew`. List it in the plan and in
   `files`. Never overwrite a command file the user wrote.
6. Save the choices to `.model-crew.json` in the repo root. For each role,
   record its model and the file that defines it, so a re-run knows which agent
   is which even after a rename. `files` lists the agent files this skill
   created. Leave out files the user wrote, even if you changed a model line in
   one (still record that path under its role):

   ```json
   {
     "version": 1,
     "agents": {
       "claude-code": {
         "coordinator": "opus",
         "roles": {
           "reviewer": { "model": "sonnet", "file": ".claude/agents/crew-reviewer.md" },
           "tester": { "model": "haiku", "file": ".claude/agents/tester.md" },
           "investigator": { "model": "haiku", "file": ".claude/agents/investigator.md" }
         },
         "explorerOverride": true,
         "files": [".claude/agents/crew-reviewer.md", ".claude/agents/tester.md",
                   ".claude/agents/investigator.md", ".claude/agents/Explore.md"]
       }
     }
   }
   ```

### Re-runs

Read `.model-crew.json` first and ask only about what the user wants to change.
An older file may hold just a model name for a role. Match that role to its
file in `files`.

- **Changed model:** edit only the model line in that role's file.
- **Dropped role, or explorer override turned off:** list the deletion in the
  step 4 plan. Delete the file only if it is in `files`. If the user has edited
  it since this skill wrote it, say so and ask whether to delete or keep it.
  Then remove it from `files`, `roles` and the routing note.
  A file the user keeps is still a working agent that can be delegated to, so
  tell them that.
- **Entry in a shared file** (such as `settings.json` or `kilo.jsonc`): remove
  only the entry this skill added, never the file.
- **File the user wrote:** never delete it.

## Step 6: Verify

1. Re-read every file you wrote and check that it parses (YAML, TOML or JSON).
   If no parser is available, check it by eye and say so. Check that deleted
   files are gone and that the routing note names only agents that exist.
2. Check that each model id matches the format the recipe or docs require.
3. Tell the user whether the agent needs a restart or reload to pick up new
   agents. The recipe says.
4. If you are running in the agent you configured, and the agent can load new
   agents without a restart, run a smoke test: delegate a tiny task, such as
   "list the top-level folders", to `investigator`. Report which model handled
   it if the agent shows that. Otherwise give the user the recipe's manual
   check.

## Step 7: Summarize

In five lines or fewer: the models chosen, the files written, how to check
them, and that re-running this skill changes the models. Suggest committing
the new files.

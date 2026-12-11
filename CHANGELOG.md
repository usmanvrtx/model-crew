# Changelog

## 0.2.0

- Start the skill by command or mention, with no prompt to write.
- Added a `/model-crew` command file for agents whose slash menu does not list
  skills.

## 0.1.0

- First release.
- Agent-agnostic setup flow: identify the agent, use a recipe or research its docs, interview, plan, write, verify.
- Recipes for 15 agents. Support table in `skills/model-crew/recipes/INDEX.md`.
- Default roles: reviewer, tester and investigator, plus custom roles.
- Name clashes are found before the plan is shown, and the plan lists deletions.
- `.model-crew.json` records each role's model and file.

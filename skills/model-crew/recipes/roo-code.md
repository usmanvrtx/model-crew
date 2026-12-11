# Recipe: Roo Code (partial support)

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

**Discontinued:** the Roo Code extension was shut down and its
[repository](https://github.com/RooCodeInc/Roo-Code) was archived on
May 15, 2026. Tell the user this first, and use this recipe only if they still
run an installed copy.

Docs: [Custom modes](https://roocodeinc.github.io/Roo-Code/features/custom-modes)

Roo Code's Orchestrator mode hands subtasks to other modes, and each mode
remembers its own model ("sticky models"). But the model is chosen in the UI.
A `.roomodes` file can't set it, so this skill can't write it.

What to do:

1. Optionally add `reviewer`, `tester` and `investigator` custom modes to
   `.roomodes`, with role prompts from `references/roles.md`.
2. Tell the user to switch to each mode once and pick its model in the model
   selector. Roo then remembers that model for the mode.
3. Tell the user to keep Orchestrator on the frontier model.

# Research checklist (for agents without a recipe)

Fill this in before you interview the user. Cite a source URL or command for
every answer. Where you can't find an answer, write "unknown". Don't guess.

```
Agent: <name and version>
Docs used: <urls / commands>

1. Project subagent definitions:  <path + format>           source:
2. Per-subagent model field:      <field name / "not supported">  source:
3. Valid model ids + how to list: <format + command>        source:
4. Built-in subagents + override: <names + how>             source:
5. Coordinator model setting:     <file + key / "picker only">    source:
6. Project instructions file:     <AGENTS.md / other>       source:
7. Reload needed after writing?:  <yes/no + how>            source:
8. How to see which model ran:    <command / UI>            source:
```

Where to look, in order:

1. The agent's own help: `<agent> --help`, a `/help` command, or built-in docs.
2. The official docs site. Search for "<agent> subagents", "<agent> custom
   agents", "<agent> agent config model".
3. The agent's source repo: the config schema, or example agent files.

If answer 2 is "not supported", stop and tell the user. Offer what the agent
does support (a single subagent model, a routing note only, or nothing).

After a successful setup, offer to save this filled checklist as a new recipe
in `recipes/<agent>.md` so the user can contribute it back upstream.

# Recipe: Aider (partial support)

Last verified: 2026-12-11. If the official docs disagree with this file, the
docs win. Tell the user so they can report it.

Docs: [Config file](https://aider.chat/docs/config/aider_conf.html), [Chat modes](https://aider.chat/docs/usage/modes.html)

Aider has no subagents, so the review, test and investigate roles don't
apply. It does split work across models, and that is the closest match:

| Aider setting | Role it plays | Suggest |
| --- | --- | --- |
| `model` + `architect: true` | coordinator: plans the change | frontier |
| `editor-model` | carries out the edits the architect describes | mid or light |
| `weak-model` | commit messages and history summaries | lightest |

Tell the user that only this split is possible. Then, if they agree, write it
to `.aider.conf.yml` in the repo root:

```yaml
model: <frontier model>
architect: true
editor-model: <light model>
weak-model: <lightest model>
```

Skip the routing note, because Aider doesn't delegate.

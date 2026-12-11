#!/usr/bin/env python3
"""End-to-end check of Model Crew in a real, logged-in Claude Code.

It makes real model calls on your account.

  1. python3 tests/e2e/claude_code_e2e.py new
     Creates a throwaway project and prints how to run the setup. Setup is
     interactive: headless mode cannot answer questions or write to .claude/.

  2. python3 tests/e2e/claude_code_e2e.py verify <project>
     Delegates one task to each agent and compares the model that ran with the
     model you configured.

Set CLAUDE=/path/to/claude if `claude` is not on your PATH.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CLAUDE = os.environ.get("CLAUDE", "claude")
# What `new` tells you to choose.
CHOICES = {"reviewer": "sonnet", "tester": "haiku", "investigator": "haiku"}
COORDINATOR = "opus"
OWN_REVIEWER = """---
name: reviewer
description: My own hand-written reviewer.
model: opus
---
Only check spelling.
"""
APP = """def apply_discount(price, percent):
    return price - price * percent
"""
TASKS = {
    "investigator": "List the top-level folders of this project.",
    "reviewer": "Review src/shop.py. README.md says what it should do.",
    "tester": "Write unittest tests for apply_discount under tests/ and run "
              "them with: python3 -m unittest discover -s tests",
    "Explore": "Find where apply_discount is defined.",
}

failures = []


def check(ok, label, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  ({detail})" if detail else ""))
    if not ok:
        failures.append(label)
    return ok


def new():
    project = Path(tempfile.mkdtemp(prefix="model-crew-e2e-"))
    (project / "src").mkdir()
    (project / "src/shop.py").write_text(APP)
    (project / "README.md").write_text(
        "# Demo shop\n\n`apply_discount(price, percent)` takes percent as 0-100.\n")
    (project / "CLAUDE.md").write_text("# Notes\nUse 4 spaces.\n")
    (project / ".claude/agents").mkdir(parents=True)
    (project / ".claude/agents/reviewer.md").write_text(OWN_REVIEWER)
    git = ["git", "-C", str(project), "-c", "user.name=e2e",
           "-c", "user.email=e2e@example.invalid"]
    for args in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "start"]):
        subprocess.run(git + args, check=True)
    print(f"""Project created: {project}

Run the setup:
  cd {project}
  {CLAUDE} --plugin-dir {REPO}
  /model-crew:model-crew

Answer like this:
  coordinator        {COORDINATOR}
  roles              keep all three
  models             reviewer sonnet, tester haiku, investigator haiku
  explorer override  yes
  name clash         create crew-reviewer, keep your own reviewer

Check that the plan was shown before any file was written, approve it, accept
the file prompts, then exit and run:
  python3 {Path(__file__).resolve()} verify {project}""")


def frontmatter(path, key):
    match = re.search(rf"^{key}:\s*(\S+)", path.read_text(), re.M)
    return match.group(1).strip("\"'") if match else None


def check_setup(project):
    """Return {agent name: expected model} from the files setup wrote."""
    state_file = project / ".model-crew.json"
    if not check(state_file.exists(), "setup wrote .model-crew.json"):
        return {}
    state = json.loads(state_file.read_text())["agents"]["claude-code"]
    settings = json.loads((project / ".claude/settings.json").read_text())
    check(settings.get("model") == COORDINATOR, "coordinator model is set",
          str(settings.get("model")))
    check((project / ".claude/agents/reviewer.md").read_text() == OWN_REVIEWER,
          "your own reviewer.md is untouched")
    note = (project / "CLAUDE.md").read_text()
    check("Use 4 spaces." in note, "existing CLAUDE.md text is kept")

    expected = {}
    for role, model in CHOICES.items():
        entry = state["roles"].get(role)
        if not check(bool(entry), f"{role} is recorded"):
            continue
        path = project / entry["file"]
        if not check(path.exists(), f"{role} file exists", entry["file"]):
            continue
        name = frontmatter(path, "name")
        check(frontmatter(path, "model") == model, f"{name} file says {model}")
        check(f"`{name}`" in note, f"routing note names {name}")
        expected[name] = model
    explore = project / ".claude/agents/Explore.md"
    if check(explore.exists(), "explorer override exists"):
        expected["Explore"] = CHOICES["investigator"]
    return expected


def delegate(project, agent, task):
    env = {k: v for k, v in os.environ.items()
           if not k.startswith("CLAUDE_CODE_SUBAGENT_MODEL")}
    env["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS"] = "1"
    prompt = (f"Use the {agent} subagent for this and report its answer. Do not "
              f"do it yourself and do not pass a model parameter. Task: {task}")
    run = subprocess.run(
        [CLAUDE, "-p", prompt, "--output-format", "stream-json", "--verbose",
         "--forward-subagent-text", "--permission-mode", "acceptEdits",
         "--allowedTools", "Agent", "Read", "Grep", "Glob", "Bash(ls:*)",
         "Bash(git diff:*)", "Bash(python3 -m unittest:*)"],
        cwd=project, env=env, capture_output=True, text=True, timeout=900)
    events = []
    for line in run.stdout.splitlines():
        if line.startswith("{"):
            events.append(json.loads(line))
    (project / f"e2e-{agent}.jsonl").write_text(run.stdout + run.stderr)
    return run.returncode, events


def check_delegation(project, agent, model):
    print(f"\n-- {agent}")
    code, events = delegate(project, agent, TASKS.get(agent) or TASKS["reviewer"])
    if not check(code == 0, f"{agent} run finished", f"see e2e-{agent}.jsonl"):
        return
    main_model = next((e.get("model") for e in events
                       if e.get("subtype") == "init"), None)
    check(COORDINATOR in str(main_model), "coordinator ran on " + COORDINATOR,
          str(main_model))
    calls, ran, text = {}, set(), []
    for event in events:
        if event.get("type") != "assistant":
            continue
        message = event.get("message", {})
        parent = event.get("parent_tool_use_id")
        if parent in calls:
            ran.add(message.get("model"))
            text += [b.get("text", "") for b in message.get("content", [])]
        for block in message.get("content", []):
            if (block.get("type") == "tool_use"
                    and block.get("name") in ("Agent", "Task")
                    and block.get("input", {}).get("subagent_type") == agent):
                calls[block["id"]] = block["input"]
    if not check(bool(calls), f"coordinator delegated to {agent}"):
        return
    check(not any("model" in c for c in calls.values()),
          "no per-call model override was passed")
    ran.discard(None)
    check(bool(ran) and all(model in m for m in ran),
          f"{agent} ran on {model}", ", ".join(sorted(ran)) or "no model seen")
    return " ".join(text)


def verify(project):
    expected = check_setup(project)
    app = project / "src/shop.py"
    for agent, model in expected.items():
        answer = check_delegation(project, agent, model)
        if agent == "crew-reviewer" and answer is not None:
            check("100" in answer, "reviewer reported the percent bug")
        if agent == "tester":
            check(any((project / "tests").glob("test*.py")),
                  "tester wrote a test file")
    if expected:
        print()
        check(app.read_text() == APP, "no agent changed the app code")
    print(f"\n{len(failures)} failed" if failures else "\nAll checks passed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    if sys.argv[1:] == ["new"]:
        new()
    elif len(sys.argv) == 3 and sys.argv[1] == "verify":
        verify(Path(sys.argv[2]).resolve())
    else:
        sys.exit(__doc__)

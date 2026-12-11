"""Static checks that the skill's files agree with each other.

They do not run an agent. Run: python3 -m unittest discover -s tests
"""
import json
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "model-crew"
SKILL = (SKILL_DIR / "SKILL.md").read_text()
RECIPES = SKILL_DIR / "recipes"


def read(name):
    return (RECIPES / name).read_text()


def example_state():
    block = re.search(r"```json\n(.*?)```", SKILL, re.S).group(1)
    return json.loads(block)["agents"]["claude-code"]


class Packaging(unittest.TestCase):
    def test_manifests_parse_and_agree(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(plugin["name"], market["plugins"][0]["name"])
        self.assertIn(f'version: "{plugin["version"]}"', SKILL)
        self.assertIn(f'## {plugin["version"]}', (ROOT / "CHANGELOG.md").read_text())

    def test_relative_links_exist(self):
        for page in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)#\s]+)", page.read_text()):
                if not link.startswith("http"):
                    with self.subTest(page=page.name, link=link):
                        self.assertTrue((page.parent / link).exists())

    def test_readme_images_exist_and_parse(self):
        images = re.findall(r'<img src="([^"]+)"', (ROOT / "README.md").read_text())
        self.assertTrue(images)
        for image in images:
            with self.subTest(image=image):
                ElementTree.parse(ROOT / image)

    def test_every_recipe_is_indexed(self):
        indexed = set(re.findall(r"\]\(([\w-]+\.md)\)", read("INDEX.md")))
        on_disk = {p.name for p in RECIPES.glob("*.md")} - {"INDEX.md"}
        self.assertEqual(indexed, on_disk)

    def test_owner_placeholder_replaced(self):
        files = ["LICENSE", "README.md", ".claude-plugin/plugin.json",
                 ".claude-plugin/marketplace.json"]
        left = [f for f in files if "__OWNER__" in (ROOT / f).read_text()]
        self.assertEqual(left, [])


class StateFile(unittest.TestCase):
    def test_each_role_records_model_and_file(self):
        state = example_state()
        for name, role in state["roles"].items():
            with self.subTest(role=name):
                self.assertEqual(set(role), {"model", "file"})
                self.assertIn(role["file"], state["files"])

    def test_example_shows_a_renamed_role(self):
        self.assertTrue(example_state()["roles"]["reviewer"]["file"]
                        .endswith("crew-reviewer.md"))


class SetupFlow(unittest.TestCase):
    """Guards against the instructions below being dropped by a later edit."""

    def section(self, start, end):
        return " ".join(SKILL[SKILL.index(start):SKILL.index(end)].split())

    def test_clashes_checked_before_approval(self):
        plan = self.section("## Step 4", "## Step 5")
        self.assertLess(plan.index("name clashes"), plan.index("approve"))
        self.assertIn("**delete**", plan)

    def test_routing_note_follows_configured_roles(self):
        write = self.section("## Step 5", "## Step 6")
        self.assertIn("one line for each role you configured", write)
        self.assertIn("real name", write)

    def test_rerun_deletion_rules(self):
        rerun = self.section("### Re-runs", "## Step 6")
        for rule in ("only if it is in `files`", "ask whether to delete or keep",
                     "never delete it", "never the file"):
            with self.subTest(rule=rule):
                self.assertIn(rule, rerun)


class Readme(unittest.TestCase):
    def test_names_no_specific_agent_or_model(self):
        text = (ROOT / "README.md").read_text()
        names = (r"claude|codex|opencode|cursor|gemini|copilot|kilo|kiro|goose|"
                 r"devin|auggie|factory|qwen|aider|roo code|cline|\bamp\b|"
                 r"\bopus\b|sonnet|haiku")
        self.assertEqual(re.findall(names, text, re.I), [])


class Command(unittest.TestCase):
    def test_command_file_loads_the_skill(self):
        text = (SKILL_DIR / "commands/model-crew.md").read_text()
        self.assertRegex(text, r"^---\ndescription: .+\n---\n")
        self.assertIn("`model-crew` skill", text)

    def test_readme_badge_matches_version(self):
        version = json.loads(
            (ROOT / ".claude-plugin/plugin.json").read_text())["version"]
        self.assertIn(f"version-{version}-", (ROOT / "README.md").read_text())


class Recipes(unittest.TestCase):
    def test_opencode_has_one_permission_style_per_template(self):
        blocks = re.findall(r"```markdown\n(.*?)```", read("opencode.md"), re.S)
        styles = [(bool(re.search(r"^permission:", b, re.M)),
                   bool(re.search(r"^permissions:", b, re.M))) for b in blocks]
        self.assertEqual(sorted(styles), [(False, True), (True, False)])

    def test_claude_code_documents_model_overrides(self):
        text = read("claude-code.md")
        self.assertIn("CLAUDE_CODE_SUBAGENT_MODEL_FORCE", text)
        self.assertIn("beats the file's `model`", " ".join(text.split()))

    def test_roo_code_marked_discontinued(self):
        for text in (read("roo-code.md"), read("INDEX.md")):
            self.assertIn("iscontinued", text)


if __name__ == "__main__":
    unittest.main()

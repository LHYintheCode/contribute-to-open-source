from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "contribute-to-open-source"


class SkillContentTests(unittest.TestCase):
    def read(self, relative: str) -> str:
        return (SKILL / relative).read_text(encoding="utf-8")

    def test_frontmatter_has_only_required_fields(self):
        text = self.read("SKILL.md")
        match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        self.assertIsNotNone(match)
        keys = [
            line.split(":", 1)[0].strip()
            for line in match.group(1).splitlines()
            if ":" in line
        ]
        self.assertEqual(keys, ["name", "description"])
        self.assertIn("name: contribute-to-open-source", match.group(1))
        self.assertIn("GitHub", match.group(1))

    def test_orchestrator_defines_states_and_public_action_gate(self):
        text = self.read("SKILL.md")
        headings = re.findall(r"^### (\d+)\. (.+)$", text, re.MULTILINE)
        self.assertEqual(
            headings,
            [
                ("1", "Understand"),
                ("2", "Evaluate"),
                ("3", "Select"),
                ("4", "Claim"),
                ("5", "Decide"),
                ("6", "Prepare"),
                ("7", "Implement"),
                ("8", "Verify"),
                ("9", "Publish"),
                ("10", "Follow"),
                ("11", "Close"),
            ],
        )
        self.assertIn("exact preview", text)
        self.assertIn("explicit confirmation", text)
        self.assertIn("Never publish", text)

    def test_orchestrator_links_each_on_demand_reference(self):
        text = self.read("SKILL.md")
        destinations = set(re.findall(r"\[[^\]]+\]\(([^)]+)\)", text))
        required = {
            "references/issue-selection.md",
            "references/contribution-workflow.md",
            "references/github-decisions.md",
            "references/troubleshooting.md",
            "assets/claim-comment.md",
            "scripts/preflight.py",
        }
        self.assertTrue(
            required.issubset(destinations),
            f"missing destinations: {sorted(required - destinations)}",
        )

    def test_orchestrator_contains_stop_conditions(self):
        text = self.read("SKILL.md")
        for phrase in (
            "security vulnerability",
            "breaking change",
            "major refactor",
            "license",
            "competing work",
        ):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()

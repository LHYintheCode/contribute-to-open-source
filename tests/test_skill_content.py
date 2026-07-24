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

    def test_issue_guidance_distinguishes_authority_levels(self):
        text = self.read("references/issue-selection.md")
        normalized = " ".join(text.split())
        for phrase in (
            "Maintainer",
            "Formal assignee",
            "Reporter",
            "Level A",
            "Level B",
            "Level C",
            "Level D",
        ):
            self.assertIn(phrase, text)
        self.assertIn("Only assignment of the current user", normalized)
        self.assertIn("assignment to another contributor", normalized)
        self.assertIn("Conflict checks take precedence over Levels A-C", text)

    def test_github_guidance_requires_read_only_refresh_and_preview(self):
        text = self.read("references/github-decisions.md")
        normalized = " ".join(text.split())
        self.assertIn("Refresh before publishing", text)
        self.assertIn("authorAssociation", text)
        self.assertIn("assignees", text)
        self.assertIn("isDraft", text)
        self.assertIn("Preview", text)
        self.assertIn("explicit confirmation", text)
        for field in (
            "Action:",
            "Account/repository:",
            "Target:",
            "Exact content:",
            "Evidence:",
            "Risk/reversibility:",
        ):
            self.assertIn(field, text)
        self.assertIn("closedByPullRequestsReferences", text)
        self.assertIn("issues/NUMBER/timeline", text)
        self.assertIn("issues/NUMBER/comments", text)
        self.assertIn("author_association", text)
        self.assertIn(
            "search results are candidates requiring inspection", normalized
        )
        self.assertIn("https://github.com/OWNER/REPO/issues/NUMBER", text)
        self.assertNotIn('"#NUMBER" in:body', text)

        powershell = "\n".join(
            re.findall(r"```powershell\n(.*?)\n```", text, re.DOTALL)
        )
        self.assertIn(".source.issue.pull_request != null", powershell)
        self.assertNotIn('event == "cross-referenced"', powershell)
        for mutation_flag in (
            " -X ",
            " --method ",
            " -f ",
            " -F ",
            " --field ",
            " --raw-field ",
            " --input ",
        ):
            self.assertNotIn(mutation_flag, powershell)

        powershell_lower = powershell.lower()
        for mutation in (
            "issue edit",
            "issue comment",
            "pr create",
            "pr edit",
            "pr merge",
            "repo fork",
            "workflow run",
            "run rerun",
        ):
            self.assertNotIn(mutation, powershell_lower)

    def test_claim_asset_does_not_overstate_assignment(self):
        text = self.read("assets/claim-comment.md")
        normalized = " ".join(text.split())
        self.assertIn("Proposed plan", text)
        self.assertIn("formally assigned", text)
        self.assertIn("reporter", text)
        self.assertIn("not formal assignment or maintainer approval", normalized)
        self.assertNotIn("permission from the reporter", text.lower())

    def test_workflow_preserves_user_work_and_test_evidence(self):
        text = self.read("references/contribution-workflow.md")
        for phrase in (
            "origin",
            "upstream",
            "dirty worktree",
            "targeted",
            "not run",
            "Draft",
            "branch deletion",
            "gh repo fork OWNER/REPO --remote=false",
            "git fetch upstream",
            "defaultBranchRef",
            "git switch -c",
            "upstream/$defaultBranch",
        ):
            self.assertIn(phrase, text)

        fork_lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip().startswith("gh repo fork")
        ]
        self.assertTrue(fork_lines)
        for line in fork_lines:
            self.assertIn("--remote=false", line)

        for fragment in (
            "git reset --hard",
            "git clean -f",
            "git checkout --",
            "git push --force",
            "git remote -v",
        ):
            self.assertNotIn(fragment, text)

        skill_text = self.read("SKILL.md")
        destinations = set(re.findall(r"\[[^\]]+\]\(([^)]+)\)", skill_text))
        self.assertIn("assets/pull-request-body.md", destinations)

    def test_troubleshooting_covers_safe_443_and_ci_diagnosis(self):
        text = self.read("references/troubleshooting.md")
        for phrase in (
            "port 443",
            "DNS",
            "command-scoped",
            "proxy secrets",
            "dirty worktree",
            "Diagnose before rerunning",
            "--name-only",
            "userinfo",
            "query",
            "fragment",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("git config --show-origin --get-regexp", text)
        self.assertNotIn("git remote -v", text)

    def test_pull_request_asset_records_validation_limits(self):
        text = self.read("assets/pull-request-body.md")
        for phrase in (
            "Summary",
            "Why",
            "Validation",
            "Not run",
            "Closes",
            "Review notes",
            "Use only when merging should close the issue",
            "`Closes OWNER/REPO#123`",
            "`Related to OWNER/REPO#123`",
            "remove unused",
            "placeholders",
            "exit 0",
            "key result",
        ):
            self.assertIn(phrase, text)
        self.assertNotIn("Closes #<issue-number>", text)


if __name__ == "__main__":
    unittest.main()

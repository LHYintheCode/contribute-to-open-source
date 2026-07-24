from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import importlib.util
import json
import sys
import tempfile
import unittest
from unittest.mock import patch


REPO = Path(__file__).resolve().parents[1]
SCRIPT = (
    REPO
    / "skills"
    / "contribute-to-open-source"
    / "scripts"
    / "preflight.py"
)
SPEC = importlib.util.spec_from_file_location("preflight", SCRIPT)
preflight = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = preflight
SPEC.loader.exec_module(preflight)


class FakeRunner:
    def __init__(self, responses):
        self.responses = responses

    def run(self, args, cwd=None):
        key = tuple(args)
        return self.responses.get(
            key, preflight.CommandResult(returncode=1, stdout="", stderr="")
        )


def result(code=0, stdout="", stderr=""):
    return preflight.CommandResult(code, stdout, stderr)


def healthy_responses():
    return {
        ("gh", "auth", "status", "--hostname", "github.com"): result(),
        ("git", "rev-parse", "--show-toplevel"): result(stdout="C:/repo\n"),
        ("git", "status", "--porcelain"): result(),
        ("git", "branch", "--show-current"): result(stdout="fix/issue\n"),
        ("git", "remote", "get-url", "origin"): result(
            stdout="https://github.com/person/project.git\n"
        ),
        ("git", "remote", "get-url", "upstream"): result(
            stdout="https://github.com/org/project.git\n"
        ),
    }


class PreflightTests(unittest.TestCase):
    def statuses(self, report):
        return {item["id"]: item for item in report["checks"]}

    def test_invalid_repo_cli_returns_safe_json_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "token=must-not-appear"
            output = StringIO()
            with redirect_stdout(output):
                exit_code = preflight.main(
                    ["--repo", str(missing), "--json"]
                )

        rendered = output.getvalue()
        report = json.loads(rendered)
        self.assertEqual(exit_code, 1)
        self.assertNotIn("Traceback", rendered)
        self.assertNotIn("FileNotFoundError", rendered)
        self.assertNotIn("must-not-appear", rendered)
        self.assertNotIn(str(missing.resolve()), rendered)
        self.assertEqual(
            self.statuses(report)["repository"]["status"], "fail"
        )

    def test_subprocess_runner_sanitizes_timeout(self):
        timeout = preflight.subprocess.TimeoutExpired(
            ["git", "status", "token=must-not-appear"], 15
        )
        with patch.object(preflight.subprocess, "run", side_effect=timeout):
            command_result = preflight.SubprocessRunner().run(["git", "status"])

        self.assertNotEqual(command_result.returncode, 0)
        self.assertEqual(command_result.stdout, "")
        self.assertEqual(command_result.stderr, "")
        self.assertEqual(command_result.error_type, "TimeoutExpired")
        self.assertNotIn("must-not-appear", str(command_result))

    def test_subprocess_runner_sanitizes_oserror(self):
        failure = FileNotFoundError(
            "token=must-not-appear at C:/private/repository"
        )
        with patch.object(preflight.subprocess, "run", side_effect=failure):
            command_result = preflight.SubprocessRunner().run(["git", "status"])

        self.assertNotEqual(command_result.returncode, 0)
        self.assertEqual(command_result.stdout, "")
        self.assertEqual(command_result.stderr, "")
        self.assertEqual(command_result.error_type, "FileNotFoundError")
        self.assertNotIn("must-not-appear", str(command_result))
        self.assertNotIn("private", str(command_result))

    def test_subprocess_runner_replaces_invalid_utf8(self):
        runner = preflight.SubprocessRunner()
        command = "import sys; sys.stdout.buffer.write(b'\\xff')"
        command_result = runner.run([sys.executable, "-c", command])
        self.assertEqual(command_result.returncode, 0)
        self.assertIsInstance(command_result.stdout, str)
        self.assertIn("\ufffd", command_result.stdout)

    def test_healthy_fork_workspace_passes(self):
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(healthy_responses()),
            which=lambda name: f"C:/{name}.exe",
        )
        self.assertTrue(report["ok"])
        checks = self.statuses(report)
        self.assertEqual(checks["git"]["status"], "pass")
        self.assertEqual(checks["github_auth"]["status"], "pass")
        self.assertEqual(checks["remotes"]["status"], "pass")

    def test_missing_gh_fails_without_attempting_auth(self):
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(healthy_responses()),
            which=lambda name: "C:/git.exe" if name == "git" else None,
        )
        self.assertFalse(report["ok"])
        self.assertEqual(self.statuses(report)["gh"]["status"], "fail")

    def test_unauthenticated_gh_is_a_failure(self):
        responses = healthy_responses()
        responses[("gh", "auth", "status", "--hostname", "github.com")] = result(1)
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        self.assertFalse(report["ok"])
        self.assertEqual(
            self.statuses(report)["github_auth"]["status"], "fail"
        )

    def test_dirty_worktree_warns_and_lists_no_file_contents(self):
        responses = healthy_responses()
        responses[("git", "status", "--porcelain")] = result(
            stdout=" M src/app.py\n?? secret.txt\n"
        )
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        check = self.statuses(report)["worktree"]
        self.assertEqual(check["status"], "warn")
        self.assertEqual(check["details"]["changed_paths"], 2)
        self.assertNotIn("secret", str(report))

    def test_failed_status_is_not_reported_as_clean(self):
        responses = healthy_responses()
        responses[("git", "status", "--porcelain")] = result(1)
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        check = self.statuses(report)["worktree"]
        self.assertEqual(check["status"], "fail")
        self.assertEqual(check["summary"], "Unable to inspect worktree")

    def test_failed_branch_does_not_claim_detached_or_pass(self):
        responses = healthy_responses()
        responses[("git", "branch", "--show-current")] = result(
            1, stdout="secret-branch\n"
        )
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        check = self.statuses(report)["branch"]
        self.assertEqual(check["status"], "fail")
        self.assertEqual(check["summary"], "Unable to inspect current branch")
        self.assertNotIn("secret-branch", str(report))

    def test_failed_origin_lookup_does_not_parse_partial_stdout(self):
        responses = healthy_responses()
        responses[("git", "remote", "get-url", "origin")] = result(
            1, stdout="https://github.com/secret/partial.git\n"
        )
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        check = self.statuses(report)["remotes"]
        self.assertEqual(check["status"], "fail")
        self.assertNotIn("secret", str(report))
        self.assertNotIn("partial", str(report))

    def test_inconsistent_remotes_warn(self):
        responses = healthy_responses()
        responses[("git", "remote", "get-url", "upstream")] = result(
            stdout="https://github.com/person/other.git\n"
        )
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        self.assertEqual(self.statuses(report)["remotes"]["status"], "warn")

    def test_missing_upstream_warns(self):
        responses = healthy_responses()
        responses[("git", "remote", "get-url", "upstream")] = result(2)
        report = preflight.inspect_workspace(
            REPO,
            runner=FakeRunner(responses),
            which=lambda name: f"C:/{name}.exe",
        )
        check = self.statuses(report)["remotes"]
        self.assertEqual(check["status"], "warn")
        self.assertIn("upstream is missing", check["summary"])

    def test_network_failure_reports_only_exception_type(self):
        def failed_probe():
            raise OSError("token=must-not-appear")

        report = preflight.inspect_workspace(
            REPO,
            include_network=True,
            runner=FakeRunner(healthy_responses()),
            which=lambda name: f"C:/{name}.exe",
            network_probe=failed_probe,
        )
        check = self.statuses(report)["network"]
        self.assertEqual(check["status"], "fail")
        self.assertEqual(check["details"]["error_type"], "OSError")
        self.assertNotIn("must-not-appear", str(report))

    def test_github_slug_accepts_safe_forms_and_rejects_lookalikes(self):
        cases = (
            ("https://github.com/org/project.git", "org/project"),
            (
                "https://user:secret@github.com/org/project.git"
                "?token=secret#frag",
                "org/project",
            ),
            (
                "ssh://git@github.com/org/project.git?token=secret",
                "org/project",
            ),
            (
                "git@github.com:org/project.git?token=secret",
                "org/project",
            ),
            ("https://github.com.evil/org/project.git", None),
            (
                "https://github.com/org/project.git.git",
                "org/project.git",
            ),
            ("https://github.com/org/project/extra", None),
        )
        for remote, expected in cases:
            with self.subTest(remote=remote):
                slug = preflight.github_slug(remote)
                self.assertEqual(slug, expected)
                self.assertNotIn("secret", slug or "")

    def test_json_output_is_ascii_safe_and_restores_unicode(self):
        report = {
            "ok": True,
            "checks": [
                {
                    "id": "branch",
                    "status": "pass",
                    "summary": "Current branch detected",
                    "details": {"name": "功能/修复"},
                }
            ],
        }
        output = StringIO()
        with patch.object(
            preflight, "inspect_workspace", return_value=report
        ), redirect_stdout(output):
            exit_code = preflight.main(["--json"])

        rendered = output.getvalue()
        self.assertEqual(exit_code, 0)
        self.assertTrue(rendered.isascii())
        restored = json.loads(rendered)
        self.assertEqual(
            restored["checks"][0]["details"]["name"], "功能/修复"
        )

    def test_explicit_empty_argv_does_not_consume_sys_argv(self):
        report = {"ok": True, "checks": []}
        output = StringIO()
        errors = StringIO()
        with patch.object(
            preflight.sys,
            "argv",
            ["preflight.py", "--definitely-invalid"],
        ), patch.object(
            preflight, "inspect_workspace", return_value=report
        ), redirect_stdout(output), redirect_stderr(errors):
            exit_code = preflight.main([])

        self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()

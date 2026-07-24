#!/usr/bin/env python3
"""Read-only GitHub contribution workspace preflight."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
from typing import Callable
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class CommandResult:
    returncode: int
    stdout: str
    stderr: str
    error_type: str | None = None


class SubprocessRunner:
    def run(self, args: list[str], cwd: Path | None = None) -> CommandResult:
        try:
            completed = subprocess.run(
                args,
                cwd=cwd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=15,
                check=False,
            )
        except (subprocess.TimeoutExpired, OSError) as exc:
            return CommandResult(1, "", "", type(exc).__name__)
        return CommandResult(
            completed.returncode, completed.stdout, completed.stderr
        )


@dataclass(frozen=True)
class Check:
    id: str
    status: str
    summary: str
    details: dict


def check(check_id: str, status: str, summary: str, **details) -> Check:
    return Check(check_id, status, summary, details)


GITHUB_SEGMENT = re.compile(r"^[A-Za-z0-9_.-]+$")


def normalize_github_path(path: str) -> str | None:
    if not path.startswith("/"):
        return None
    segments = path[1:].split("/")
    if len(segments) != 2 or not all(segments):
        return None
    owner, repository = segments
    if repository.lower().endswith(".git"):
        repository = repository[:-4]
    if (
        not owner
        or not repository
        or owner in {".", ".."}
        or repository in {".", ".."}
        or not GITHUB_SEGMENT.fullmatch(owner)
        or not GITHUB_SEGMENT.fullmatch(repository)
    ):
        return None
    return f"{owner}/{repository}"


def github_slug(remote: str) -> str | None:
    value = remote.strip()
    scp_value = value.split("#", 1)[0].split("?", 1)[0]
    scp_match = re.fullmatch(
        r"git@github\.com:([^/]+)/([^/]+)", scp_value, re.IGNORECASE
    )
    if scp_match:
        return normalize_github_path(
            f"/{scp_match.group(1)}/{scp_match.group(2)}"
        )

    try:
        parsed = urlsplit(value)
    except ValueError:
        return None
    if (
        parsed.scheme.lower() not in {"http", "https", "ssh"}
        or parsed.hostname is None
        or parsed.hostname.lower() != "github.com"
    ):
        return None
    return normalize_github_path(parsed.path)


def default_network_probe() -> None:
    socket.getaddrinfo("github.com", 443)
    request = Request("https://github.com", method="HEAD")
    with urlopen(request, timeout=8) as response:
        if response.status >= 400:
            raise OSError("GitHub returned an unsuccessful status")


def inspect_workspace(
    repo: Path,
    include_network: bool = False,
    runner=None,
    which: Callable[[str], str | None] = shutil.which,
    network_probe: Callable[[], None] = default_network_probe,
) -> dict:
    runner = runner or SubprocessRunner()
    checks: list[Check] = []

    try:
        valid_repo = repo.exists() and repo.is_dir()
    except OSError:
        valid_repo = False
    if not valid_repo:
        repository_check = asdict(
            check(
                "repository",
                "fail",
                "Repository directory is not available",
            )
        )
        return {"ok": False, "checks": [repository_check]}

    git_path = which("git")
    gh_path = which("gh")
    checks.append(
        check("git", "pass", "Git is available")
        if git_path
        else check("git", "fail", "Git is not available")
    )
    checks.append(
        check("gh", "pass", "GitHub CLI is available")
        if gh_path
        else check("gh", "fail", "GitHub CLI is not available")
    )

    if gh_path:
        auth = runner.run(
            ["gh", "auth", "status", "--hostname", "github.com"], cwd=None
        )
        checks.append(
            check("github_auth", "pass", "GitHub CLI is authenticated")
            if auth.returncode == 0
            else check(
                "github_auth",
                "fail",
                "GitHub CLI is not authenticated for github.com",
            )
        )

    if git_path:
        root = runner.run(["git", "rev-parse", "--show-toplevel"], cwd=repo)
        if root.returncode != 0:
            checks.append(
                check("repository", "fail", "Directory is not a Git repository")
            )
        else:
            checks.append(
                check("repository", "pass", "Git repository detected")
            )

            status = runner.run(["git", "status", "--porcelain"], cwd=repo)
            if status.returncode != 0:
                checks.append(
                    check(
                        "worktree",
                        "fail",
                        "Unable to inspect worktree",
                    )
                )
            else:
                changed = [
                    line for line in status.stdout.splitlines() if line
                ]
                checks.append(
                    check("worktree", "pass", "Worktree is clean")
                    if not changed
                    else check(
                        "worktree",
                        "warn",
                        "Worktree has user-owned changes",
                        changed_paths=len(changed),
                    )
                )

            branch = runner.run(["git", "branch", "--show-current"], cwd=repo)
            if branch.returncode != 0:
                checks.append(
                    check(
                        "branch",
                        "fail",
                        "Unable to inspect current branch",
                    )
                )
            else:
                branch_name = branch.stdout.strip()
                checks.append(
                    check(
                        "branch",
                        "pass",
                        "Current branch detected",
                        name=branch_name,
                    )
                    if branch_name
                    else check("branch", "warn", "HEAD is detached")
                )

            origin_result = runner.run(
                ["git", "remote", "get-url", "origin"], cwd=repo
            )
            upstream_result = runner.run(
                ["git", "remote", "get-url", "upstream"], cwd=repo
            )
            origin = (
                github_slug(origin_result.stdout)
                if origin_result.returncode == 0
                else None
            )
            upstream = (
                github_slug(upstream_result.stdout)
                if upstream_result.returncode == 0
                else None
            )
            if not origin:
                remote_check = check(
                    "remotes", "fail", "origin is missing or not a GitHub remote"
                )
            elif not upstream:
                remote_check = check(
                    "remotes",
                    "warn",
                    "upstream is missing or not a GitHub remote",
                    origin=origin,
                )
            elif origin.split("/", 1)[1].lower() != upstream.split("/", 1)[1].lower():
                remote_check = check(
                    "remotes",
                    "warn",
                    "origin and upstream use different repository names",
                    origin=origin,
                    upstream=upstream,
                )
            elif origin.lower() == upstream.lower():
                remote_check = check(
                    "remotes",
                    "warn",
                    "origin and upstream point to the same repository",
                    origin=origin,
                    upstream=upstream,
                )
            else:
                remote_check = check(
                    "remotes",
                    "pass",
                    "Fork and upstream remotes are distinct",
                    origin=origin,
                    upstream=upstream,
                )
            checks.append(remote_check)

    if include_network:
        try:
            network_probe()
            checks.append(
                check("network", "pass", "GitHub HTTPS port 443 is reachable")
            )
        except Exception as exc:
            checks.append(
                check(
                    "network",
                    "fail",
                    "GitHub HTTPS connectivity failed",
                    error_type=type(exc).__name__,
                )
            )

    payload = [asdict(item) for item in checks]
    return {
        "ok": not any(item["status"] == "fail" for item in payload),
        "checks": payload,
    }


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Inspect a GitHub contribution workspace without changing it."
    )
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--network", action="store_true")
    parser.add_argument("--json", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    report = inspect_workspace(
        args.repo.resolve(), include_network=args.network
    )
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=True))
    else:
        for item in report["checks"]:
            print(f"[{item['status'].upper()}] {item['id']}: {item['summary']}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

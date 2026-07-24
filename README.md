# Contribute to Open Source

[中文说明](README.zh-CN.md)

An Agent Skill that guides an individual through a safe GitHub contribution:
understand the project, select and claim an issue, prepare a fork and local
branch, implement and test a focused change, open a pull request, follow CI and
review, and confirm merge and cleanup.

## What makes it safe

Read-only inspection and local work can proceed automatically within the
selected issue. Anything published under the user's identity requires an exact
preview and explicit confirmation: comments, public forks, commits for
publication, pushes, pull requests, review replies, state changes, CI reruns,
and branch deletion.

The Skill distinguishes a maintainer, formal assignee, issue reporter, and
contributor. Reporter encouragement is not represented as maintainer approval.

## Supported contributions

- Bug fixes and regression tests
- Documentation corrections
- Small, bounded features
- Routine maintenance

The workflow stops for suspected security vulnerabilities, breaking changes,
major refactors, unclear licensing, competing work, or material scope growth.

## Install in Codex

Run these commands from the directory that should contain the cloned
repository. After cloning, change to the repository root before using relative
paths:

```powershell
git clone https://github.com/LHYintheCode/contribute-to-open-source.git
Set-Location .\contribute-to-open-source

$source = Join-Path (Get-Location) 'skills\contribute-to-open-source'
$destination = Join-Path $env:USERPROFILE '.codex\skills\contribute-to-open-source'

if (-not (Test-Path -LiteralPath $source -PathType Container)) {
  throw "Skill source not found: $source"
}
if (Test-Path -LiteralPath $destination) {
  throw 'Installation already exists; use the update steps below.'
}

try {
  Copy-Item -Recurse -LiteralPath $source -Destination $destination -ErrorAction Stop
} catch {
  if (Test-Path -LiteralPath $destination) {
    Remove-Item -Recurse -Force -LiteralPath $destination -ErrorAction Stop
  }
  throw
}
```

The destination is verified absent before copying, so failure cleanup targets
only the exact partial installation created by that attempt. Restart Codex
after installation.

## Update an existing Codex installation

From the repository root, pull the latest revision and replace the installed
copy through a timestamped backup:

```powershell
git pull

$source = Join-Path (Get-Location) 'skills\contribute-to-open-source'
$destination = Join-Path $env:USERPROFILE '.codex\skills\contribute-to-open-source'

if (-not (Test-Path -LiteralPath $source -PathType Container)) {
  throw "Skill source not found: $source"
}
if (-not (Test-Path -LiteralPath $destination -PathType Container)) {
  throw "Existing installation not found: $destination"
}

$backupRoot = Join-Path $env:USERPROFILE '.codex\skill-backups'
New-Item -ItemType Directory -Force -Path $backupRoot -ErrorAction Stop | Out-Null
$backup = Join-Path $backupRoot "contribute-to-open-source-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
if (Test-Path -LiteralPath $backup) {
  throw "Backup path already exists: $backup"
}

Move-Item -LiteralPath $destination -Destination $backup -ErrorAction Stop
try {
  Copy-Item -Recurse -LiteralPath $source -Destination $destination -ErrorAction Stop
} catch {
  $originalError = $_
  if (Test-Path -LiteralPath $destination) {
    Remove-Item -Recurse -Force -LiteralPath $destination -ErrorAction Stop
  }
  Move-Item -LiteralPath $backup -Destination $destination -ErrorAction Stop
  throw $originalError
}
```

The backup is outside `.codex\skills`, so Codex will not discover it as a
duplicate Skill. Restart Codex and validate the new installation. Keep the backup until
the new installation validates successfully. It is not deleted automatically.

## Install in another Agent Skill environment

Copy `skills/contribute-to-open-source` into that product's Agent Skills directory
while preserving `SKILL.md`, `agents/`, `scripts/`, `references/`,
and `assets/`. Follow the product's own discovery/restart instructions. The
core decision workflow is portable, but the bundled command examples are
PowerShell-specific. On Linux, macOS, or another shell, translate them to equivalent commands
while preserving exact previews, confirmation gates, and secret redaction.
Product-specific metadata in `agents/openai.yaml` is optional outside Codex.

## Use

```text
Use $contribute-to-open-source to help me contribute to
https://github.com/Tencent/WeKnora.
```

You provide the target GitHub repository. The Skill can help evaluate issues,
but version 1 does not search for unrelated projects.

## Workflow

1. Understand and evaluate the project.
2. Select an issue and check for ownership conflicts.
3. Preview and confirm a claim comment.
4. Apply the tiered authorization decision.
5. Prepare fork, remotes, and branch.
6. Reproduce, test, and implement the smallest change.
7. Verify from targeted checks to broader project checks.
8. Preview and confirm publication.
9. Follow CI and review.
10. Confirm merge, issue closure, and optional cleanup.

## Requirements

- Git
- GitHub CLI (`gh`)
- Python 3.11 or newer for the optional read-only preflight
- PowerShell for the shown command examples, or an equivalent translated shell

The Skill uses ordinary `git` and `gh`, so its core guidance is portable to
Agent Skill-capable tools without requiring a proprietary GitHub connector.

## Validate this repository

Run validation from the repository root. The unit tests are the portable baseline:

```powershell
python -m unittest discover -s tests -v
$validator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator\scripts\quick_validate.py'
if (Test-Path -LiteralPath $validator) {
  python $validator skills/contribute-to-open-source
} else {
  Write-Warning 'Codex Skill validator not found; unit tests remain the portable baseline.'
}
```

The official Codex Skill validator is an optional additional check when it is
installed.

See [CONTRIBUTING.md](CONTRIBUTING.md) to improve the Skill.

## License

MIT

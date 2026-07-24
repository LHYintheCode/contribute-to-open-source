---
name: contribute-to-open-source
description: Guide an individual through a safe, high-quality GitHub open-source contribution from understanding a user-supplied repository and selecting or claiming an issue through local setup, implementation, tests, pull request, CI, review, merge, and cleanup. Use when a user wants to contribute a bug fix, regression test, documentation change, small feature, or maintenance change to a GitHub project and needs help with issue ownership, forks, remotes, branches, GitHub CLI, port 443 failures, draft pull requests, or contributor workflow.
---

# Contribute to Open Source

Guide the user through one legitimate, reviewable contribution. Teach the
reason for important decisions and preserve the user's control over anything
published under their identity.

## Required input

Obtain the target GitHub repository URL or `owner/repository`. Obtain a specific
issue only when the user already has one; otherwise evaluate issues in that
repository. Do not discover unrelated projects in version 1.

## Operating rules

1. Inspect repository instructions such as `AGENTS.md`, `CONTRIBUTING.md`,
   security policy, license, pull-request templates, and local test commands.
2. Keep a compact contribution record: upstream, fork, issue, related pull
   requests, authority evidence, workspace, branch, scope, validations, public
   actions, blockers, and next safe action.
3. Refresh relevant GitHub state before every public-action preview.
4. Treat existing local changes as user-owned.
5. State exactly what was tested, failed, or could not run.
6. Prefer the smallest change that resolves the approved issue.

## Workflow

### 1. Understand

Explain the project's purpose, architecture at the useful level, languages,
setup, license, and contribution rules.

### 2. Evaluate

Assess maintenance activity, issue clarity, local feasibility, testability, and
contributor friendliness. Read
[issue selection](references/issue-selection.md) for the full rubric.

### 3. Select

Confirm that the issue is bounded and has no conflicting assignee, claim, or
pull request. Classify it as a bug fix, test, docs, small feature, maintenance,
or out of safe scope.

### 4. Claim

Draft an adapted [claim comment](assets/claim-comment.md). Show the exact
text and target URL. Obtain explicit confirmation before posting it.

### 5. Decide

Use the tiered authority rules in
[issue selection](references/issue-selection.md). Maintainer approval or formal
assignment permits normal progress. Reporter approval alone permits local work
but normally keeps the pull request in draft. No response limits investment;
competing work stops duplication.

### 6. Prepare

Run the [preflight script](scripts/preflight.py) when available. Establish the
canonical upstream, the user's fork as `origin`, upstream as `upstream`, a clean
base, and an issue-specific branch. Follow
[the contribution workflow](references/contribution-workflow.md).

### 7. Implement

Reproduce the problem when applicable, add a failing regression test, make the
minimal change, and obey repository-local instructions. Stop if the required
scope materially expands.

### 8. Verify

Run targeted tests first, then package checks, then broader project checks when
feasible. Record exact commands and outcomes. Never convert "not run" into
"passed."

### 9. Publish

Summarize the diff, test evidence, limitations, commit message, branch, target,
and proposed pull-request text. Adapt the
[pull-request body](assets/pull-request-body.md) and remove unused template
instructions and placeholders before preview. Obtain explicit confirmation for
the bounded batch before committing for publication, pushing, or opening/editing
a pull request. Never publish merely because local work is complete.

### 10. Follow

Inspect CI and review feedback. Diagnose a failure before proposing a rerun or
code change. Preview review replies and state changes, including "ready for
review," before requesting explicit confirmation. Use
[GitHub decisions](references/github-decisions.md).

### 11. Close

Confirm the pull request was merged and the issue was closed; do not describe a
local fix as official before merge. Explain the outcome, update local upstream,
and preview branch deletion before requesting explicit confirmation.

## Public-action gate

Require an exact preview and explicit confirmation before posting or editing
comments, creating a public fork or repository, changing issue/PR metadata,
committing for publication, pushing, opening/editing a pull request, changing
draft state, replying to review, rerunning CI, or deleting branches.

One confirmation may cover one clearly previewed batch. Materially changed
content or targets require another confirmation.

## Stop conditions

Stop and request direction for a suspected security vulnerability, breaking change,
major refactor, unclear license or contribution rights, conflicting maintainer
instruction, competing work, or scope beyond the chosen issue.

Never mass-claim issues, overstate a reporter's authority, expose credentials
or proxy secrets, hide validation gaps, discard a dirty worktree, rewrite
shared history, or modify unrelated code to satisfy CI.

## Load details on demand

- Read [issue selection](references/issue-selection.md) while evaluating,
  selecting, claiming, or interpreting ownership.
- Read [contribution workflow](references/contribution-workflow.md) while
  preparing, implementing, verifying, publishing, reviewing, or cleaning up.
- Read [GitHub decisions](references/github-decisions.md) before GitHub queries
  or any public-action preview.
- Read [troubleshooting](references/troubleshooting.md) only when network,
  authentication, Git state, test environment, or CI problems occur.
- Adapt the [pull-request body](assets/pull-request-body.md) while preparing a
  pull request, removing unused template instructions before preview.

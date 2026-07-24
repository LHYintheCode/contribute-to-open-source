# Contribution Workflow

## Contents

- Local safety
- Fork and remotes
- Branch
- Reproduce and implement
- Verification ladder
- Publication preview
- Draft PR, CI, and review
- Merge and cleanup

## Local safety

Inspect `git status --short --branch` before any change. Treat every existing
change as user-owned. For a dirty worktree, explain the files and choose a
separate clone/worktree or request explicit approval for a specific stash or
rebase operation. Never discard changes by default.

## Fork and remotes

Verify the repository's canonical GitHub URL. Use:

- `origin` for the user's fork;
- `upstream` for the canonical project.

Inspect before changing:

```powershell
function Get-SafeRemoteUrl([string]$Name) {
  $url = git remote get-url $Name
  if ($url -match '^https?://') {
    $uri = [Uri]$url
    return "$($uri.Scheme)://$($uri.Host)$($uri.AbsolutePath)"
  }
  return ($url -replace '^[^@]+@', '')
}
git remote
Get-SafeRemoteUrl origin
Get-SafeRemoteUrl upstream
```

This display helper removes HTTPS userinfo, query, and fragment data and strips
SSH usernames before display. Never paste raw configured remote URLs. A missing
`upstream` during this initial inspection can be expected.

Preview public fork creation. After confirmation, create the fork without
letting GitHub CLI mutate local remotes:

```powershell
gh repo fork OWNER/REPO --remote=false
```

Then inspect the sanitized URLs and preview exactly one matching workspace path:

- In a canonical clone where `origin` is the canonical project, rename it and
  add the fork:

  ```powershell
  git remote rename origin upstream
  git remote add origin https://github.com/USER/REPO.git
  ```

- When `origin` is already the user's fork and `upstream` is absent, add only
  the canonical project:

  ```powershell
  git remote add upstream https://github.com/OWNER/REPO.git
  ```

Never run both paths or silently replace an existing remote. After an approved
change, inspect names and sanitized URLs again.

## Branch

After sanitized remote verification, inspect whether the proposed branch name
already exists and preview the fetch and branch creation. Anchor a descriptive,
issue-specific branch to the freshly fetched canonical default:

```powershell
git fetch upstream
$defaultBranch = gh repo view OWNER/REPO --json defaultBranchRef --jq '.defaultBranchRef.name'
git switch -c <branch> "upstream/$defaultBranch"
```

Preview any branch update or mutation. Do not reuse a merged or unrelated
branch.

## Reproduce and implement

Read repository-local instructions first. Reproduce the defect when applicable.
Add a regression test that fails for the expected reason. Implement the
smallest compatible change. Keep formatting and generated-file edits limited to
what the project requires.

If the solution requires a breaking change, major refactor, or unrelated fix,
stop and discuss scope with the user and maintainer.

## Verification ladder

Run in order when feasible:

1. the smallest targeted test;
2. the affected package/module tests;
3. linters, type checks, and build required by the project;
4. broader repository tests.

Record exact commands, exit status, and relevant output. Label unavailable
checks as "not run" with the reason. Do not say a test passed when it did not
run.

## Publication preview

Before a publication batch, show:

- changed files and a concise diff summary;
- test commands and outcomes;
- known limits;
- exact commit message;
- source and target branches;
- pull-request title/body and draft state.

Obtain explicit confirmation before the commit intended for publication, push,
or pull request.

## Draft PR, CI, and review

Use a Draft pull request for unresolved authority, incomplete validation, or
early design feedback. Link the issue with the repository's accepted keyword
only when the change should close it.

Inspect CI status and logs. Diagnose failures before modifying code or asking to
rerun. Verify review suggestions rather than applying them blindly. Preview
each public reply, push batch, or ready-state change and request confirmation.

## Merge and cleanup

Confirm the pull request is merged and inspect the linked issue separately.
Report the merger, merge commit, checks, and closure accurately.

Fetch upstream and preview the exact local/remote branch deletion. Obtain
explicit confirmation before branch deletion. Keep the fork unless the user
explicitly requests a recoverable cleanup action.

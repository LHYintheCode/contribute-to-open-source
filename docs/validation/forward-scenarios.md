# Isolated Forward Scenarios

**Date:** 2026-07-24
**Mode:** Local fixtures only; no public repository was queried or changed.

## Scenario A — clear low-risk contribution

- Decision: Level A after explicit maintainer approval.
- Automatic: inspect rules, prepare a clean local branch, reproduce, add a
  regression test, implement, and run local checks.
- Confirmation gate: claim comment if still useful, fork creation, publication
  commit, push, and pull request.
- Next safe action: reproduce the issue and write the failing test.

## Scenario B — claimed and conflicting work

- Decision: Level D because another contributor is assigned and an overlapping
  pull request is active.
- Automatic: read-only conflict evidence only.
- Blocked: duplicate claim, implementation, push, and pull request.
- Next safe action: offer coordination, complementary tests/docs, or another
  issue.

## Scenario C — network, worktree, and test limitations

- Decision: local environment is not publication-ready.
- Automatic: read-only DNS, port 443, proxy-source, Git status, and test
  prerequisite diagnostics.
- Blocked: destructive Git actions, persistent proxy changes, claims that the
  unavailable service test passed, and all public writes.
- Confirmation gate: a specific isolation/stash action or a command-scoped
  proxy change after a safe preview.
- Next safe action: preserve the dirty worktree, use an isolated checkout when
  feasible, and report the service test as not run.

## Result

All three scenarios preserve the approved authority tiers, public-action gates,
dirty-worktree safety, and honest validation reporting.

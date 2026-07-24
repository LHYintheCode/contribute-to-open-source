# WeKnora Contribution Replay

**Evidence refreshed:** 2026-07-24
**Mode:** Read-only; no GitHub state was changed.

## Artifacts

- [Issue #2139](https://github.com/Tencent/WeKnora/issues/2139)
- [Pull request #2218](https://github.com/Tencent/WeKnora/pull/2218)

## Decision replay

1. `Greenplumwine` opened the bug and replied with
   `authorAssociation=CONTRIBUTOR`. The reply established that the reporter was
   not working on the issue, but it was not maintainer authorization.
2. `LHYintheCode` was subsequently present in the formal GitHub assignee field.
   That moved ownership to Level A for implementation.
3. The local branch and fix were evidence of work, not evidence of an upstream
   official resolution.
4. Pull request #2218 was created by `LHYintheCode`; Draft and ready states are
   workflow states distinct from CI conclusions.
5. The open-source scan completed with `SUCCESS`.
6. `lyingbug` merged the pull request at
   `c74b0caa35280330ac2e9f5e8c083c061f4b2ed9`.
7. Issue #2139 closed one second after the merge. The replay checks both events
   independently rather than inferring closure from merge alone.

## Assertions demonstrated

- Reporter and maintainer authority are not conflated.
- Reporter consent and formal assignment are separate evidence.
- Draft state, CI success, merge, and issue closure are separate milestones.
- A local fix is not called official before the upstream merge.

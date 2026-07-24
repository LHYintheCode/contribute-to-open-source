# WeKnora Contribution Replay

**Evidence retrieved (UTC):** 2026-07-24T08:52:09.9934762Z
**Mode:** Read-only; no GitHub state was changed.
**Client:** `gh version 2.92.0 (2026-04-28)`

## Evidence and method

- [Issue #2139](https://github.com/Tencent/WeKnora/issues/2139)
- [Pull request #2218](https://github.com/Tencent/WeKnora/pull/2218)
- [Bounded public evidence snapshot](weknora-evidence.json)

The replay used REST API `GET` requests only. The bounded snapshot records the
selected response fields and these exact retrieval commands:

```powershell
gh api --method GET 'repos/Tencent/WeKnora/issues/2139'
gh api --method GET 'repos/Tencent/WeKnora/issues/2139/comments?per_page=100'
gh api --method GET -H 'Accept: application/vnd.github+json' 'repos/Tencent/WeKnora/issues/2139/timeline?per_page=100'
gh api --method GET 'repos/Tencent/WeKnora/pulls/2218'
gh api --method GET -H 'Accept: application/vnd.github+json' 'repos/Tencent/WeKnora/issues/2218/timeline?per_page=100'
gh api --method GET 'repos/Tencent/WeKnora/commits/5f16daad6197269dfb3338c1330022fe875116b1/check-runs?per_page=100'
```

## Evidence table

Current-state observations describe the responses at retrieval time. Historical
events are timeline, comment, check, or merge records selected from those
responses.

| Observation | Evidence kind | UTC time | Public ID and URL | Selected result |
| --- | --- | --- | --- | --- |
| Issue state | Current state | 2026-07-24T08:52:09.9934762Z | [Issue 2139](https://github.com/Tencent/WeKnora/issues/2139) | `state=closed`; author `Greenplumwine`; current assignee `LHYintheCode` |
| Claim comment | Historical comment | 2026-07-20T08:24:38Z | [Comment 5020196718](https://github.com/Tencent/WeKnora/issues/2139#issuecomment-5020196718) | Author `LHYintheCode`; `authorAssociation=CONTRIBUTOR` |
| Reporter reply | Historical comment | 2026-07-21T03:12:51Z | [Comment 5029756203](https://github.com/Tencent/WeKnora/issues/2139#issuecomment-5029756203) | Author `Greenplumwine`; `authorAssociation=CONTRIBUTOR` |
| Formal assignment | Historical issue event | 2026-07-21T09:52:51Z | Event `28261038869`; [issue timeline](https://github.com/Tencent/WeKnora/issues/2139) | `lyingbug` assigned `LHYintheCode` |
| Open-source scan | Historical check run | 2026-07-23T05:08:19Z–2026-07-23T05:10:55Z | [Check 89123582486](https://codecc.woa.com/codecc/GITHUB_1024118326/task/2472854/detail?pipelineId=p-565eb99c822d4bc29b5d816020a0f5b0&buildId=b-c5009e7ce3f74fe896267776552e751c&from=check_run) | `GITHUB_OPENSOURCE_SCAN_PIPELINE@PULL_REQUEST`; raw REST `success`, normalized uppercase `SUCCESS` |
| Ready transition | Historical PR event | 2026-07-23T06:24:04Z | Event `28365887412`; [PR timeline](https://github.com/Tencent/WeKnora/pull/2218) | `ready_for_review` by `lyingbug`; this event proves the PR was Draft immediately before it |
| Merge | Historical PR event | 2026-07-23T06:24:22Z | Event `28365897367`; [commit c74b0caa](https://github.com/Tencent/WeKnora/commit/c74b0caa35280330ac2e9f5e8c083c061f4b2ed9) | Merged by `lyingbug` at `c74b0caa35280330ac2e9f5e8c083c061f4b2ed9` |
| Issue closure | Historical issue event | 2026-07-23T06:24:23Z | Event `28365898128`; [Issue 2139](https://github.com/Tencent/WeKnora/issues/2139) | Closed by `lyingbug`, one second after merge |
| Pull request state | Current state | 2026-07-24T08:52:09.9934762Z | [PR 2218](https://github.com/Tencent/WeKnora/pull/2218) | REST `state=closed`, `is_draft=false`, with non-null merge time and merge commit |

## Decision replay

1. `Greenplumwine` opened the bug. Their reply established that the reporter
   was not working on the issue, but `authorAssociation=CONTRIBUTOR` was not
   maintainer authorization.
2. Event `28261038869` records that `lyingbug` formally assigned
   `LHYintheCode`. That historical event, corroborated by the current assignee
   field, moved ownership to Level A for implementation.
3. The local branch and fix were evidence of work, not evidence of an upstream
   official resolution.
4. Pull request #2218 was created by `LHYintheCode`. The
   `ready_for_review` event proves an earlier Draft state; the current response
   is `is_draft=false`. Draft/ready transitions and CI conclusions are distinct
   records.
5. Check `89123582486` completed successfully. Its raw REST conclusion is
   `success`; uppercase normalization produces the recorded `SUCCESS`.
6. Merge event `28365897367` records that `lyingbug` merged the pull request at
   `c74b0caa35280330ac2e9f5e8c083c061f4b2ed9`.
7. Issue event `28365898128` records closure at `2026-07-23T06:24:23Z`,
   exactly one second after the merge at `2026-07-23T06:24:22Z`. The replay
   checks both events independently rather than inferring closure from merge
   alone.

## Assertions demonstrated

- Reporter and maintainer authority are not conflated.
- Reporter consent and formal assignment are separate evidence.
- Draft state, CI success, merge, and issue closure are separate milestones.
- A local fix is not called official before the upstream merge.

## Validation boundary

`quick_validate.py` validates the Skill package shape; it does not establish
the truth of historical GitHub facts. Historical conclusions above are tied to
the bounded GET snapshot, public IDs, timestamps, and URLs instead.

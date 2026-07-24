# GitHub Decisions

## Contents

- Read-only evidence
- Identity interpretation
- Refresh before publishing
- Preview format
- Draft and ready rules
- CI, review, merge, and issue closure

## Read-only evidence

Prefer structured queries:

```powershell
gh repo view OWNER/REPO --json nameWithOwner,url,defaultBranchRef,licenseInfo
gh issue view NUMBER --repo OWNER/REPO --json number,title,state,author,assignees,labels,comments,closedByPullRequestsReferences,url
gh pr list --repo OWNER/REPO --state all --limit 100 --search '"https://github.com/OWNER/REPO/issues/NUMBER" in:body' --json number,title,state,isDraft,author,url
gh pr view NUMBER --repo OWNER/REPO --json state,isDraft,author,mergedAt,mergedBy,statusCheckRollup,closingIssuesReferences,url
gh api --paginate repos/OWNER/REPO/issues/NUMBER/timeline -H "Accept: application/vnd.github+json" --jq '.[] | select(.source.issue.pull_request != null) | {url: .source.issue.html_url, state: .source.issue.state, title: .source.issue.title}'
gh api --paginate repos/OWNER/REPO/issues/NUMBER/comments --jq '.[] | {login: .user.login, authorAssociation: .author_association, url: .html_url}'
```

Use `gh api` when GraphQL output omits `authorAssociation`. Never print
authentication tokens or complete environment dumps.

`closedByPullRequestsReferences` and timeline cross-references are authoritative
evidence of actual linkage. The full-URL search is only supplementary candidate
discovery and may miss shorthand references. These search results are
candidates requiring inspection: open each pull request and confirm its linkage
and scope before treating it as competing or closing work.

## Identity interpretation

Separate these facts:

- who opened the issue;
- who is formally assigned and whether the assignee is the current user;
- each commenter's `authorAssociation`;
- who can merge or actually merged the pull request.

A Reporter with `CONTRIBUTOR` association is not a maintainer merely because
they found the bug. Assignment of the current user authorizes that user to work
but does not grant merge authority. Assignment to someone else is a conflict.

## Refresh before publishing

Immediately before a comment, push, pull request, ready-state change, review
reply, CI rerun, or branch deletion, refresh the target's issue/PR state,
assignees, competing pull requests, and current branch diff.

## Preview format

Show:

```text
Action: <one bounded public action or batch>
Account/repository: <owner/repository>
Target: <issue, branch, or pull request>
Exact content: <comment, title/body, commit message, or command effect>
Evidence: <fresh state and validations>
Risk/reversibility: <concise statement>
```

Ask for explicit confirmation. Approval applies only to that shown target and
content.

## Draft and ready rules

Open a draft when ownership is Level B/C, tests are incomplete, scope is under
discussion, or the user requests early feedback. Mark ready only when the
ownership path is acceptable, validation is honestly documented, and the user
confirms the exact state change.

## CI, review, merge, and issue closure

Read failing job logs before suggesting rerun or code changes. Classify failures
as change-related, infrastructure-related, flaky, or uncertain.

Treat review comments as proposals to verify against code and project rules.
Preview replies and pushes. Do not claim success merely because CI passed.

Confirm `state=MERGED` and `mergedAt` before calling a change upstream. Confirm
the linked issue state independently; merge and issue closure are distinct
events even when timestamps are adjacent.

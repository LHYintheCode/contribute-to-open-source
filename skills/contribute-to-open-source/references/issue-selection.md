# Issue Selection and Ownership

## Contents

- Project readiness
- Personal-contribution scope
- Conflict checks
- Authority identities
- Tiered decision
- Claim timing

## Project readiness

Inspect the license, contribution guide, security policy, recent commits,
maintainer responses, open pull requests, issue templates, local setup, and
available tests. Report evidence and uncertainty separately.

Prefer a project when its license permits contribution, setup is documented,
recent maintenance exists, and the chosen area has a runnable validation path.
Pause when rights are unclear or the repository instructs contributors to use a
different process.

## Personal-contribution scope

Good candidates are reproducible bug fixes, regression tests, documentation
corrections, small features with explicit acceptance criteria, and routine
maintenance. Estimate affected files, dependencies, test cost, and review risk.

Stop for security vulnerabilities, breaking changes, migrations, major
refactors, architectural rewrites, or work that cannot be bounded by the issue.
Use the project's private security channel for vulnerabilities.

## Conflict checks

Before claiming and again before publishing, inspect:

- GitHub assignees;
- maintainer and contributor comments;
- linked and search-matched pull requests;
- branches referenced in the issue;
- issue state, labels, and project-specific claim rules.

Conflict checks take precedence over Levels A-C. Assignment to another
contributor or overlapping active work normally leads to Level D.

Do not duplicate active work. Offer coordination, a complementary test/docs
change, or another issue.

## Authority identities

- **Maintainer:** owner, member, collaborator, or a person clearly exercising
  project authority.
- **Formal assignee:** account named in the GitHub assignee field. Only
  assignment of the current user authorizes that user; assignment to another
  contributor is a conflict.
- **Reporter:** issue author; reporting a bug does not by itself grant project
  authority.
- **Contributor:** participant without demonstrated project authority.

GitHub's `authorAssociation` is evidence, not the only authority signal.
`OWNER`, `MEMBER`, and `COLLABORATOR` are strong signals. `CONTRIBUTOR` and
`FIRST_TIME_CONTRIBUTOR` are not maintainer roles.

## Tiered decision

### Level A — maintainer approval for the user or current user formally assigned

Proceed with the normal implementation and pull-request flow after confirming
scope. Maintainer approval must apply to the user's proposed work, or the
current user must be the Formal assignee.

### Level B — Reporter approval only

Proceed with bounded local investigation and implementation. Keep the pull
request in draft unless project norms clearly accept unassigned submissions or
a maintainer confirms the direction. Say precisely that the reporter agreed;
do not call it maintainer approval.

### Level C — no response

Check repository norms and wait a reasonable period before substantial work. A
small local reproduction or regression test is acceptable when disclosed.
Require maintainer confirmation for higher-risk work.

### Level D — conflict or competing work

Assignment to someone else, overlapping active work, or another ownership
conflict requires stopping duplicate implementation. Coordinate, narrow the
contribution, or select another issue.

## Claim timing

Draft a comment that states the intended scope and verification plan. Adapt the
claim asset to the issue and repository language. Preview the exact URL and
text, then obtain explicit confirmation before posting.

Re-check ownership after the response. A thumbs-up or reporter reply can be
encouraging without changing the authority level.

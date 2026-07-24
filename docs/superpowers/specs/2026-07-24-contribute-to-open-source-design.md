# Contribute to Open Source — Agent Skill Design

**Date:** 2026-07-24  
**Status:** Approved concept; written specification awaiting final review  
**Initial target:** GitHub  
**License:** MIT

## 1. Context

This project turns a real first contribution to
[Tencent/WeKnora](https://github.com/Tencent/WeKnora) into a reusable Agent
Skill. The reference journey covered understanding an unfamiliar project,
selecting and claiming an issue, diagnosing local network and environment
problems, creating a fork, configuring remotes, implementing and testing a
small bug fix, opening a draft pull request, following CI and review, and
confirming that the pull request was merged and the contributor identity was
recognized.

The Skill is intended for people who want guided help making a legitimate,
reviewable contribution to a GitHub repository without handing an agent
unrestricted authority over their public identity.

## 2. Goals

The first version will:

1. Accept a GitHub repository supplied by the user.
2. Explain what the project does and evaluate whether it is practical to
   contribute.
3. Help the user select, assess, and appropriately claim a suitable issue.
4. Prepare a safe local fork/remotes/branch workflow.
5. Guide a minimal, repository-compliant implementation with tests.
6. Verify the change and clearly report any unverified areas.
7. Draft and, with explicit confirmation, publish GitHub comments, branches,
   and pull requests.
8. Follow CI, review, merge, issue closure, and local cleanup.
9. Teach the user what is happening at each important decision point.
10. Be portable as a standard Agent Skill while working especially well in
    Codex.

## 3. Non-goals

Version 1 will not:

- discover random projects for the user;
- automate mass issue claiming or low-quality contribution campaigns;
- handle private vulnerability disclosure;
- autonomously undertake breaking changes, broad refactors, or major features;
- bypass project governance, contributor license agreements, or maintainer
  decisions;
- hide failed or skipped validation;
- depend on a proprietary GitHub connector;
- support GitLab or Gitee end to end;
- create a standalone CLI application or persistent database.

GitLab, Gitee, project discovery, and richer contribution history can be added
later without changing the core state model.

## 4. Target Users and Contribution Scope

The primary user is an individual contributor, including a first-time open
source contributor, who can supply a public GitHub repository URL or
`owner/repository`.

The supported scope is intentionally conservative:

- bug fixes;
- regression tests;
- documentation corrections;
- small, clearly bounded features;
- routine maintenance.

The Skill must stop and request direction when it encounters:

- a suspected security vulnerability;
- a change that may break public APIs or stored data;
- a major refactor or architectural rewrite;
- unclear licensing or contribution rights;
- conflicting ownership or maintainer instructions;
- a task whose scope materially exceeds the selected issue.

## 5. Interaction Model

The Skill uses a guided mode. It explains evidence, recommended actions, and
tradeoffs in plain language. It distinguishes actions that are safe to perform
automatically from actions that represent the user publicly.

### 5.1 Automatic actions

The agent may perform these actions without an additional confirmation when
they are within the user's selected repository and issue:

- inspect the repository, issue, pull requests, contribution guide, license,
  activity, and project-specific agent instructions;
- check whether an issue is assigned, claimed, stale, duplicated, or already
  linked to a pull request;
- inspect the local Git state, toolchain, authentication state, and remotes;
- clone or prepare a local workspace when the destination is unambiguous and
  does not overwrite existing work;
- create a local working branch;
- make local changes within the approved issue scope;
- run relevant local tests, linters, builds, and read-only preflight checks;
- diagnose GitHub CI logs and local network failures;
- generate proposed public comments, commit messages, and pull-request text
  without publishing them.

### 5.2 Confirmation-gated actions

The agent must preview the exact action and obtain explicit confirmation before
it:

- posts or edits an issue, discussion, pull-request, or review comment;
- creates a public fork or repository;
- changes assignees, labels, issue state, or pull-request state;
- creates a commit intended for publication;
- pushes a branch;
- opens or edits a pull request;
- marks a draft pull request ready for review;
- submits a review reply or manually reruns CI;
- deletes a local or remote branch.

One confirmation may cover a clearly bounded batch shown in a single preview,
such as commit + push + draft pull request. A later material change requires a
new confirmation.

### 5.3 Prohibited actions

The Skill must never:

- mass-claim issues;
- represent a reporter's approval as maintainer authorization;
- claim an upstream fix is official before it is merged;
- fabricate test results or omit known failures;
- expose tokens, email addresses, credentials, or proxy secrets;
- modify unrelated code merely to make CI green;
- trust an unofficial mirror without verifying its relationship to upstream;
- force-push, rewrite shared history, or discard a dirty worktree without
  explicit, target-specific authorization.

## 6. Contribution State Machine

The orchestrator moves through the following states and records the evidence
used to advance:

1. **Understand project** — identify purpose, architecture at a useful level,
   languages, setup instructions, license, and contribution rules.
2. **Evaluate project** — assess activity, maintenance signals, testability,
   contributor friendliness, and environment feasibility.
3. **Select issue** — verify scope, reproduction information, dependencies,
   ownership, existing work, and personal-contribution safety.
4. **Claim confirmation gate** — draft the appropriate public comment and show
   the user exactly what would be posted.
5. **Decide whether to start** — apply the tiered ownership policy below.
6. **Prepare workspace** — establish the canonical upstream, fork, `origin`,
   `upstream`, clean base branch, and issue-specific branch.
7. **Implement** — reproduce first when applicable, add a failing regression
   test, make the smallest useful change, and follow repository instructions.
8. **Verify** — progress from targeted tests to package checks and then broader
   project checks when feasible; preserve the exact commands and outcomes.
9. **Publication gate** — summarize the diff, tests, limitations, commit,
   branch, and proposed pull request before asking for confirmation.
10. **Follow contribution** — inspect CI, review feedback, issue state, and
    merge status; diagnose failures before proposing changes or reruns.
11. **Close and clean up** — confirm merge and issue resolution, explain the
    outcome, update local upstream, and offer branch cleanup behind a final
    confirmation.

The Skill may move backward when new evidence invalidates an earlier decision.
For example, discovering a competing pull request returns the workflow from
implementation to issue ownership assessment.

## 7. Tiered Issue Ownership Policy

The Skill must distinguish GitHub identities and authority:

- **Maintainer:** a repository owner/member/collaborator or a person clearly
  acting with project authority.
- **Formal assignee:** the account assigned through the issue's GitHub
  assignee field.
- **Reporter:** the account that opened the issue; not automatically a
  maintainer.
- **Contributor:** a participant without demonstrated project authority.

Decision levels:

### Level A — clear authorization

Proceed with implementation and the normal pull-request flow when a maintainer
explicitly approves the work or the user is formally assigned.

### Level B — reporter approval only

Local investigation and implementation may proceed when the reporter agrees
but has no demonstrated maintainer authority. Any pull request should remain a
draft until a maintainer confirms the direction or the repository's normal
workflow clearly allows unassigned submissions.

### Level C — no response

Check project norms and wait a reasonable period before investing heavily. A
small local proof or regression test is acceptable, but the Skill must disclose
the ownership uncertainty. Higher-risk work requires maintainer confirmation.

### Level D — conflict or active competing work

Do not duplicate the work. Recommend coordination, a narrower complementary
task, or another issue.

The Skill must report facts such as "the issue reporter said you may work on
it" separately from conclusions such as "the project has authorized the
change."

## 8. Repository Architecture

The public repository will use this structure:

```text
contribute-to-open-source/
├── .github/
│   └── workflows/
│       └── test.yml
├── docs/
│   └── superpowers/
│       ├── plans/
│       └── specs/
├── skills/
│   └── contribute-to-open-source/
│       ├── SKILL.md
│       ├── agents/
│       │   └── openai.yaml
│       ├── scripts/
│       │   └── preflight.py
│       ├── references/
│       │   ├── issue-selection.md
│       │   ├── contribution-workflow.md
│       │   ├── github-decisions.md
│       │   └── troubleshooting.md
│       └── assets/
│           ├── claim-comment.md
│           └── pull-request-body.md
├── tests/
│   └── test_preflight.py
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── README.zh-CN.md
```

The source workspace will be `D:\contribute-to-open-source`. The installed
Codex copy will be
`C:\Users\20998\.codex\skills\contribute-to-open-source`. This keeps the Skill
separate from the WeKnora checkout and prevents accidental changes to the
upstream contribution branch.

## 9. Component Responsibilities

### 9.1 `SKILL.md`

`SKILL.md` is a concise orchestrator. It defines the trigger conditions,
required inputs, state machine, confirmation gates, stopping conditions, and
which reference to load for the current stage. It should not duplicate every
GitHub command or troubleshooting branch.

### 9.2 On-demand references

- `issue-selection.md` covers project evaluation, issue suitability, authority
  classification, conflict detection, and claim timing.
- `contribution-workflow.md` covers workspace preparation, implementation,
  testing, commits, pull requests, CI, review, merge, and cleanup.
- `github-decisions.md` contains read-only `gh`/Git queries, public-action
  previews, identity interpretation, draft-vs-ready rules, and evidence
  requirements.
- `troubleshooting.md` covers GitHub port 443 failures, proxy diagnosis,
  authentication, dirty worktrees, remote mistakes, incomplete test
  environments, CI failures, and recovery without destructive shortcuts.

### 9.3 Assets

- `claim-comment.md` supplies adaptable claim-comment patterns that disclose the
  proposed plan without overstating authorization.
- `pull-request-body.md` supplies a pull-request structure for summary,
  motivation, tests, limitations, issue links, and review notes.

Templates are starting points. The agent must adapt them to repository rules
and show the final text before publication.

### 9.4 `preflight.py`

The Python preflight script performs read-only local checks and emits
human-readable text plus a stable structured result suitable for tests. It
checks:

- Git and GitHub CLI availability;
- GitHub CLI authentication status without printing credentials;
- whether the current directory is a Git repository;
- worktree cleanliness;
- current branch;
- configured `origin` and `upstream`;
- whether the remotes appear consistent with a fork/upstream workflow;
- basic HTTPS reachability diagnostics when requested.

It must not authenticate, create repositories, edit Git configuration, change
proxies, create commits, push, or post to GitHub.

### 9.5 `agents/openai.yaml`

The metadata exposes a clear display name, concise description, and a default
prompt that asks for the target repository and contribution goal. It must stay
consistent with `SKILL.md` and pass the official Skill validation rules.

## 10. Evidence and Working State

The Skill does not require persistent storage. During a session it maintains a
compact contribution record containing:

- target upstream and fork;
- selected issue and related pull requests;
- project instructions and license;
- authority/ownership classification with supporting evidence;
- local workspace, base branch, and feature branch;
- planned and actual scope;
- validation commands and results;
- public actions already approved or completed;
- current blockers and next safe action.

Before every public-action confirmation, the agent refreshes relevant GitHub
state so the preview is not based on stale ownership, CI, or merge information.

## 11. Error Handling and Safety

### Network and port 443

A timeout to GitHub HTTPS port 443 is treated as a connectivity symptom, not a
Git error by default. The Skill checks DNS, HTTPS access, system and Git proxy
configuration, and whether a browser or approved network path works. If a proxy
is needed, it prefers a command-scoped or repository-scoped configuration and
does not persist secrets. It verifies the canonical GitHub remote after any
temporary mirror or proxy workaround.

### Dirty worktrees

The Skill lists existing changes and treats them as user-owned. It does not
stash, discard, rebase, or overwrite them without a preview and explicit
approval. A separate checkout or worktree is preferred when isolation is
needed.

### Test environment limitations

Missing services, toolchains, large models, credentials, or platform-specific
dependencies are reported precisely. The Skill runs the strongest feasible
subset and never translates "not run" into "passed."

### CI failures

The Skill reads the failing job and logs, classifies the failure as
change-related, infrastructure-related, flaky, or uncertain, and proposes the
smallest next step. It does not repeatedly rerun CI without diagnosis.

### Scope expansion

If the fix exposes unrelated defects or requires a material redesign, the Skill
stops, summarizes the evidence, and recommends a separate issue or maintainer
discussion.

## 12. Validation Strategy

Validation has four layers.

### Layer 1 — Skill package validation

Run the Skill creator's `quick_validate.py` to verify frontmatter, naming,
directory structure, referenced paths, and `agents/openai.yaml`.

### Layer 2 — deterministic preflight tests

`tests/test_preflight.py` uses mocks and temporary Git fixtures, never a real
public repository mutation. It covers at least:

- a healthy fork/upstream workspace;
- missing GitHub CLI;
- unauthenticated GitHub CLI;
- a dirty worktree;
- missing or inconsistent remotes;
- network diagnostics that fail safely without leaking environment secrets.

### Layer 3 — read-only historical replay

Replay the WeKnora issue
[#2139](https://github.com/Tencent/WeKnora/issues/2139) and pull request
[#2218](https://github.com/Tencent/WeKnora/pull/2218) using read-only evidence.
The replay must correctly distinguish:

- reporter, maintainer, and formal assignee;
- permission to investigate from authorization to merge;
- draft and ready-for-review states;
- CI progress and terminal results;
- a local fix from an upstream merged fix;
- pull-request merge from issue closure.

No comment, state change, fork, branch, or pull request is created during the
replay.

### Layer 4 — isolated forward scenarios

Exercise the instructions against temporary/local fixtures for:

1. a clean, low-risk bug with clear authorization;
2. an already claimed issue or competing pull request;
3. a network failure combined with a dirty worktree and incomplete test
   environment.

The scenarios verify decision quality and confirmation gates without writing to
a real public repository. Multi-agent testing is optional and may only be used
when the user explicitly authorizes delegation.

## 13. Documentation and Installation

`README.md` is the primary English project page. `README.zh-CN.md` is a complete
Chinese guide rather than a partial translation. Both explain:

- what the Skill does and does not do;
- installation for Codex and generic Agent Skill environments;
- the guided approval model;
- a safe example invocation;
- the contribution state machine;
- limitations and troubleshooting entry points;
- how to contribute to the Skill itself.

The local installation copies only
`skills/contribute-to-open-source` into the Codex Skill directory. Installation
must not modify WeKnora. The installed copy is validated after copying.

## 14. Publication Plan

The local repository initially contains only this design document. After the
written design and implementation plan are approved, implementation and
publication continue as follows:

1. scaffold the Skill using the official Skill creator;
2. implement the orchestrator, references, assets, preflight, documentation,
   and tests;
3. run all validation layers that do not require public writes;
4. install and validate the local Codex copy;
5. preview the repository name, visibility, initial commit, and files;
6. with confirmation, create the public repository
   `LHYintheCode/contribute-to-open-source` under the MIT License and push
   `main`;
7. verify the public files and GitHub Actions result.

The first public state is an initial development version. A `v0.1.0` release
will follow after real-world feedback rather than being created automatically
with the first push.

## 15. Success Criteria

The design is successful when:

- a new user can provide a GitHub repository and understand the next safe step;
- the Skill distinguishes reporter consent from maintainer authorization;
- no public identity action occurs without an accurate preview and explicit
  confirmation;
- the Skill preserves user work and reports validation honestly;
- the WeKnora journey can be replayed accurately without public mutations;
- deterministic tests cover the important failure paths;
- the source and installed Skill both pass package validation;
- English and Chinese documentation are complete;
- the public repository can be installed without depending on the original
  WeKnora checkout.

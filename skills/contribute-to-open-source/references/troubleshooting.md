# Troubleshooting

## Contents

- GitHub HTTPS port 443
- Proxy handling
- GitHub CLI authentication
- Dirty worktree
- Remote mistakes
- Test environment limits
- CI failures

## GitHub HTTPS port 443

Port 443 is the standard HTTPS port. A timeout means the client could not
complete a secure connection in time; it does not by itself identify Git,
GitHub, DNS, firewall, proxy, VPN, or routing as the cause.

Check without changing configuration:

```powershell
Resolve-DnsName github.com
Test-NetConnection github.com -Port 443
git config --show-origin --name-only --get-regexp '^(http|https)(\..+)?\.proxy$'
gh auth status --hostname github.com
```

Compare browser access only as an extra signal because browsers and command-line
tools may use different proxies.

## Proxy handling

Inspect system, environment, Git, and application proxy sources without
printing proxy secrets. Prefer command-scoped or repository-scoped settings.
The name-only command identifies configuration sources and keys without values.
Retrieve and redact a specific value only if diagnosis requires it. Never paste
raw proxy or remote configuration, and do not persist credentials in a remote
URL or public log.

After a workaround, use the
[sanitized remote helper](contribution-workflow.md#fork-and-remotes) to verify
the canonical GitHub project and the user's intended fork. It removes HTTPS
userinfo, query, and fragment data and SSH usernames before display. Treat
unofficial mirrors as transport aids, not the source of project identity.

## GitHub CLI authentication

Use `gh auth status --hostname github.com`. If unauthenticated, explain
`gh auth login` and let the user complete the interactive flow. Never echo,
store, or request a personal access token in chat.

## Dirty worktree

For a dirty worktree, list the changed paths and ownership uncertainty. Do not
stash, reset, clean, checkout-overwrite, or rebase without a target-specific
preview and explicit approval. Prefer an isolated checkout when practical.

## Remote mistakes

Read current URLs before proposing `git remote set-url`. State which remote
must be the fork and which must be canonical upstream. Use the sanitized remote
helper before and after an approved change; never paste raw configured URLs.

## Test environment limits

Identify the missing service, compiler, model, credential, platform feature, or
dependency. Run the strongest safe subset and record the rest as not run.
Never add secrets or broad unrelated changes merely to execute a test.

## CI failures

Diagnose before rerunning. Read the failing job and relevant log, then classify
the failure as change-related, infrastructure-related, flaky, or uncertain.
Propose the smallest evidence-producing next step. Repeated reruns and public
replies require a fresh preview and explicit confirmation.

# Contributing

Thanks for improving this Skill.

## Good changes

- Safer or clearer contribution decisions
- Reproducible fixes to `preflight.py`
- New deterministic failure-path tests
- English and Chinese documentation kept in sync
- General GitHub guidance that does not depend on one repository

Open an issue before broad workflow changes. Never add real credentials,
private repository data, or personal contact details to fixtures.

## Test

Run these commands from the repository root. The unit tests are the portable
baseline:

```powershell
python -m unittest discover -s tests -v
$validator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator\scripts\quick_validate.py'
if (Test-Path -LiteralPath $validator) {
  python $validator skills/contribute-to-open-source
} else {
  Write-Warning 'Codex Skill validator not found; unit tests remain the portable baseline.'
}
```

The official Codex Skill validator is optional and runs only when installed.

Keep public-action gates and honest validation reporting covered by tests.

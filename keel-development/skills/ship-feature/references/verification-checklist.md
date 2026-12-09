# Verification checklist

Run after the last code change. Every ticked item needs evidence pasted in the hand-over (final lines of command output, screenshot file names, or request/response excerpts). If anything changes after a check, re-run that check.

## Automated checks
- [ ] Full test suite passes; record the pass/fail/skip counts and compare skips with the baseline
- [ ] Typecheck passes with no new suppressions
- [ ] Lint and format pass on the whole repo (or the CI-equivalent scope)
- [ ] Production build succeeds
- [ ] New tests fail when the feature code is reverted (spot-check at least one: comment out the core line, confirm red, restore)
- [ ] End-to-end tests pass, if the project has them

## Behaviour
- [ ] Each acceptance criterion demonstrated: test name or manual run with output
- [ ] Happy path run for real: CLI command, API request with response, or browser flow
- [ ] Error paths: invalid input, missing permissions, network or dependency failure, empty data
- [ ] Edge cases: zero, one, many; very long input; unicode; time zones and dates if relevant
- [ ] Backwards compatibility: existing callers, stored data, public API consumers

## UI changes (if any)
- [ ] Screenshots at mobile and desktop widths in the states the feature touches (default, empty, loading, error)
- [ ] Matches the design brief or mockup; tokens used, no hard-coded colours or spacing
- [ ] Keyboard path works; focus visible; controls labelled
- [ ] No console errors or failed network requests during the flow
- [ ] For a fuller pass, run the `design-review` skill from the keel-design plugin

## Data and operations
- [ ] Migrations run forward cleanly on a fresh database and on a copy with data; rollback path tested or documented
- [ ] New config or environment variables documented and added to example env files (without real values)
- [ ] Logging is useful and contains no secrets or personal data
- [ ] Feature flag default is safe, if a flag is used

## Security quick pass
- [ ] Inputs validated and outputs encoded at trust boundaries
- [ ] Authorisation checked on every new endpoint or action, not only authentication
- [ ] No secrets in code, tests, fixtures or commit history (`git diff <default>... | grep -iE "key|secret|token|password"` as a spot check)
- [ ] New dependencies are needed, maintained, pinned by the lockfile, and licence-compatible

## Hand-over
- [ ] Commits are small and messages explain why
- [ ] Diff contains no debug code, commented-out blocks, stray files or unrelated changes
- [ ] Unverified items listed explicitly with the reason

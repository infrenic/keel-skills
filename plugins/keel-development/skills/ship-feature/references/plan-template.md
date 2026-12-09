# Feature plan template

Keep it to one screen for small features and two for large ones. The plan is a working document: update it when reality changes and say what changed.

```markdown
# Plan: <feature name>

Source: <ticket / issue / spec link>
Branch / worktree: <branch name, path>

## Goal
<One or two sentences of user-visible behaviour.>

## Acceptance criteria
1. <Given ... when ... then ...>
2. <...>

## Project commands (discovered)
| Purpose | Command |
|---|---|
| Install | <...> |
| Typecheck | <...> |
| Lint | <...> |
| Test (all) | <...> |
| Test (single) | <...> |
| E2E | <... or none> |
| Build | <...> |
| Run locally | <...> |

Baseline: tests <pass/fail count>, typecheck <pass/fail> at commit <sha>

## Approach
<A short paragraph: where the change lives, which existing patterns it follows, alternatives rejected and why.>

## Changes
| Area | Files | Change |
|---|---|---|
| Data / schema | <...> | <...> |
| API / server | <...> | <...> |
| UI | <...> | <...> |
| Config / env | <...> | <...> |

## Risks
- <auth, payments, migrations, public API, performance, concurrency> - mitigation: <...>

## Migration and rollback
- Migration: <none | steps; reversible?>
- Rollback: <revert commit | feature flag off | down-migration>

## Steps (each = failing test -> code -> green -> commit)
1. <step> - test: <test name / file> - check: <command>
2. <...>
3. Verify whole change (verification checklist)
4. Review and fix

## Out of scope
- <...>

## Open questions
- <...>
```

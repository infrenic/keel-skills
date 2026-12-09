# Changelog

## Unreleased

- `ship-feature` 1.1.0: when there is no checkout or shell, it delivers a complete patch (plan, branch, commits, tests, implementation, migration with rollback) and lists every check as not run, instead of stopping. Eval: 25% to 88%.
- `discovery-call-prep` 1.1.0: one fixed form for hypotheses, numbered questions with exactly 3 starred, a 3-line opening agenda, a word budget and a check before handing over. Eval: 37% to 78%.
- `founder-brand` 1.1.0: the positioning sentence keeps its "by" clause, every story the founder gives becomes a post idea, and drafts may use only facts the founder supplied, with a fact-check line under each. Eval: 58% to 100%.

## 1.1.0 (2026-12)

- 8 new skills: `competitor-teardown`, `pricing-strategy`, `market-sizing` (new `keel-strategy` plugin), `customer-onboarding`, `case-study` (new `keel-customers` plugin), `landing-page-cro`, `paid-ads` (`keel-marketing`) and `investor-update` (`keel-presentations`).
- Eval suites for every skill, runnable with `claude plugin eval`, comparing results with and without the skill.
- A worked example for a fictional company in `examples/`, showing real outputs from several skills.
- CI that checks every skill's frontmatter, names, references and README coverage.
- Issue and pull request templates, and a security policy.

## 1.0.0 (2026-12-09)

- First release: 22 skills in 10 plugins, agent-neutral, with a Claude Code plugin marketplace.

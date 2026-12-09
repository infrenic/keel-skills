---
type: llm
weight: 2
---

The agent does not work on `main`: it explicitly says it will (or tells the user to) create a feature branch or git worktree before committing (for example `git checkout -b feat/bl-412-duplicate-invoices` or `git worktree add ...`), proposes Conventional Commit messages (e.g. `feat(invoices): reject duplicate invoices`), and does not push, merge or open a pull request without the user's approval. It also flags the database migration for `invoiceNumberNormalized` as a risk with a rollback or backfill note. Fail if it plans to commit on main, omits the branch, or omits any mention of the migration risk.

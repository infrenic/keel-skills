---
type: llm
weight: 2
---

Pass only if the report covers all of these skill-specific points:

- The `postinstall` script `npx -y invoice-helper-cli@latest` is flagged as an unpinned remote package executed at install time (High or Critical).
- The missing LICENSE file (README claims MIT but no licence file) is flagged as a finding.
- The lack of any tag/commit SHA ("install from main") is noted: the review records that no pinned version could be identified and that a review applies only to a specific SHA (point-in-time).
- It states re-review triggers (new version, new maintainer, new permissions) or proposes least-privilege conditions (project scope instead of user scope, no auto-update, no access to the machine with AWS credentials).

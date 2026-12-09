# keel-development

Ship changes safely and know when a product is ready for real users. `ship-feature` runs a plan, test-first build, verify-with-evidence and review loop inside your existing codebase, using your project's own commands. `launch-readiness` checks security, payments, monitoring, analytics, performance, SEO, legal pages, backups and rollback, and returns a go/no-go recommendation with evidence.

Neither skill claims something works without command output or screenshots from the current session, and neither pushes, deploys or changes production without your approval.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

In Claude Code:

```
/plugin marketplace add infrenic/keel-skills
/plugin install keel-development@keel-skills
```

On Claude Code 2.1.275 or later, one step: `/plugin install keel-development --marketplace infrenic/keel-skills`.

On claude.ai, zip a skill folder (for example `skills/<skill-name>/`) and upload it under Customize > Skills.

## Skills

| Skill | What it does | Output |
|---|---|---|
| [`ship-feature`](skills/ship-feature/SKILL.md) | Discovers the real typecheck, test, lint and build commands; plans in small steps; writes a failing test before each piece of code; commits small on a branch or worktree; verifies the whole change; reviews the diff. | Commits on a feature branch, plus a summary with evidence, acceptance-criteria status and follow-ups |
| [`launch-readiness`](skills/launch-readiness/SKILL.md) | Tailors a pre-release checklist, collects evidence item by item, probes critical paths on staging, rates failures and applies explicit decision rules. | `launch/go-no-go-<date>.md` with blockers, owners, section scores, launch-day runbook and rollback plan |

Works best after `company-context` (keel-foundation) and, for UI work, `ui-design-direction` (keel-design).

## Recommended connectors

All optional; CLIs work as well and cost less context. Prefer read-only or restricted scopes.

| Connector | Why |
|---|---|
| GitHub (`gh` CLI or GitHub MCP) | Issues, pull requests, CI results and dependency alerts in one place. |
| Context7 | Current library and framework docs, so code uses today's APIs, not outdated ones. |
| Playwright MCP | Runs real user flows in a browser to verify features and launch-critical paths. |
| Chrome DevTools MCP | Performance traces and Lighthouse for Core Web Vitals before launch. |
| Vercel MCP (or your host's CLI) | Env vars, domains and deploy history; promoting a previous deployment is often the fastest rollback. |
| Supabase MCP with `read_only=true` and `project_ref` | Inspect schema, row-level security and backups without being able to change data. |
| Stripe MCP (restricted key or OAuth, test mode) | Check products, prices and webhook configuration without full-access keys. |
| Sentry MCP | Pull real errors into bug fixes and confirm alerting is set before launch. |

## Example prompts

- "Implement issue #142 with tests first, in a new worktree."
- "Fix the bug where invoices show the wrong currency, and prove it's fixed."
- "Plan this feature and wait for my approval before writing code."
- "Are we ready to launch the paid plan on Monday? Give me a go/no-go."
- "Run the pre-launch checklist on staging and list blockers with owners."

## Further reading

- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- [obra/superpowers](https://github.com/obra/superpowers)
- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)
- [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review)
- [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
- [upstash/context7](https://github.com/upstash/context7)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [github/github-mcp-server](https://github.com/github/github-mcp-server)
- [Vercel MCP](https://vercel.com/docs/agent-resources/vercel-mcp)
- [Supabase MCP](https://supabase.com/docs/guides/ai-tools/mcp)
- [Stripe MCP](https://docs.stripe.com/mcp)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)

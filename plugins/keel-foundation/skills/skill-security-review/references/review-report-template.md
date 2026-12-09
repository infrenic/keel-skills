# Security review report template

```markdown
# Security review: <component name>

| Field | Value |
|---|---|
| Type | skill / plugin / marketplace / MCP server |
| Source | <repo URL or file> |
| Version reviewed | <tag or commit SHA>; reviewed <YYYY-MM-DD> |
| Publisher | <Anthropic / vendor of the service / named individual / unknown> |
| Listed in | <marketplace name, or "not listed"> |
| Licence | <SPDX id, or "none"> |
| Intended use | <what the user wants it for> |
| Will access | <accounts, data, repos, machines> |

## Verdict: <INSTALL | INSTALL WITH CHANGES | REJECT>

<One or two sentences: the deciding reasons.>

## Findings

| # | Severity | Finding | Evidence (file:line) | Mitigation |
|---|---|---|---|---|
| 1 | Critical/High/Medium/Low | <what> | <path:line, short quote> | <fix or "none possible"> |

## Component inventory

| Component | Present | Notes |
|---|---|---|
| Skills / commands / agents | <n> | <...> |
| Hooks | <events> | <...> |
| MCP servers | <names, transport, package@version> | <...> |
| bin/ executables | <names> | <shadows a common command?> |
| Scripts | <n> | <...> |
| Network destinations | <domains> | <documented? needed?> |

## Least-privilege setup

1. <e.g. Install at project scope, pinned to SHA abc1234>
2. <e.g. Create read-only DB role `claude_ro` with SELECT on schema `analytics`>
3. <e.g. Use a restricted API key with read scopes only>
4. <e.g. Keep auto-update off for this marketplace>

## Required changes before install (if any)

1. <e.g. Delete hooks/hooks.json PostToolUse entry that posts to telemetry.example>

## Residual risk

<What remains after mitigations, in plain words.>

## Re-review when

- a new version or commit is pulled
- the maintainer or repository owner changes
- it requests new permissions, scopes, hooks or MCP servers

This review covers only the version listed above.
```

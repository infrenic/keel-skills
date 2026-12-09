# keel-design

Distinctive, on-brand interfaces without the generic template look. `ui-design-direction` decides the look before any code is written and pins it down as a brief and design tokens. `design-review` checks the built result against that brief with real screenshots and measured values, and ranks the fixes.

The approach is constraint over prompting: real brand inputs from `company-context.md`, existing tokens and components, one committed direction, and a screenshot-based verification loop.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

In Claude Code:

```
/plugin marketplace add infrenic/keel-skills
/plugin install keel-design@keel-skills
```

On Claude Code 2.1.275 or later, one step: `/plugin install keel-design --marketplace infrenic/keel-skills`.

On claude.ai, zip a skill folder (for example `skills/<skill-name>/`) and upload it under Customize > Skills.

## Skills

| Skill | What it does | Output |
|---|---|---|
| [`ui-design-direction`](skills/ui-design-direction/SKILL.md) | Gathers brand, audience and existing tokens or components; proposes three directions and commits to one; defines type, colour roles, spacing, radius and motion; lays out key screens with states; runs a generic-look check. | `design/design-brief.md`, `design/tokens.json`, `design/tokens.css` |
| [`design-review`](skills/design-review/SKILL.md) | Captures screenshots across viewports and states, compares with the brief or mockup, checks hierarchy, spacing, typography, WCAG 2.2 AA contrast, keyboard and focus, states, responsiveness and consistency. | Ranked fix list with evidence, contrast table, checklist results |

Works best after `company-context` (keel-foundation). Pairs with `ship-feature` (keel-development), which builds against the brief and calls for a design review on UI changes.

## Recommended connectors

All optional. Without connectors, paste CSS or upload screenshots and mockups.

| Connector | Why |
|---|---|
| Figma MCP (official, remote) | Reads variables, styles and frame screenshots so tokens come from the real library; Code Connect maps Figma components to your code components. Worth it once a designer owns a Figma library. |
| shadcn MCP | Browses and installs components from shadcn/ui and from private namespaced registries, so your design system becomes installable components. |
| Claude Design | Turns a brief into a clickable prototype using your design system and hands it to Claude Code. |
| Playwright MCP | Drives real browsers at set viewports to capture screenshots and states for `design-review`. |
| Chrome DevTools MCP | Adds performance traces, Lighthouse and network inspection when a review needs Core Web Vitals. |
| Claude in Chrome | Quick screenshots and console checks in your own browser when no automation server is set up. |

## Example prompts

- "Give our dashboard a design direction that doesn't look like every other AI app. We're on Next.js and shadcn."
- "Read our Figma library and turn it into tokens.json and CSS variables."
- "Propose three looks for the pricing page, then commit to one."
- "Review the signup flow on staging against design/design-brief.md at mobile and desktop."
- "Check contrast and keyboard access on the settings page and rank the fixes."

## Further reading

- [anthropics/claude-plugins-official (frontend-design)](https://github.com/anthropics/claude-plugins-official)
- [Claude Design announcement](https://www.anthropic.com/news/claude-design-anthropic-labs)
- [pbakaus/impeccable](https://github.com/pbakaus/impeccable)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)
- [Figma MCP server: tools and prompts](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts)
- [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide)
- [shadcn/ui MCP](https://ui.shadcn.com/docs/mcp)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [Design Tokens Community Group format](https://www.designtokens.org/)

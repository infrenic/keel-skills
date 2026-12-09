# keel-brand

Brand skills for founder-led companies: build the founder's presence on LinkedIn (then X and YouTube), and check every draft against the company's voice and claims before it ships. Both skills read your `company-context.md` (from `keel-foundation`) for audience, positioning, proof and voice. The agent drafts and reviews; people post.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

In Claude Code:

```
/plugin marketplace add infrenic/keel-skills
/plugin install keel-brand@keel-skills
```

On Claude Code 2.1.275 or later, one step also works: `/plugin install keel-brand --marketplace infrenic/keel-skills`. For claude.ai, zip a skill folder (for example `skills/<skill-name>/`) and upload it under Customize > Skills.

## Skills

| Skill | What it does | Main output |
|---|---|---|
| [`founder-brand`](skills/founder-brand/SKILL.md) | Positioning statement, 3 to 4 content pillars, weekly cadence, post formats and hooks, comment strategy, LinkedIn profile rewrite and a 90-day plan with leading metrics; then weekly drafts from the founder's notes | `founder-brand/` folder: strategy, profile, weekly drafts |
| [`brand-voice-check`](skills/brand-voice-check/SKILL.md) | Reviews any draft for off-voice words, unsupported claims, jargon, a missing call to action and legal flags; ranks by severity with before/after rewrites | Verdict, findings table and a revised draft |

`brand-voice-check` is the quality gate for `keel-marketing` (`content-engine`, `product-launch`) and for `founder-brand` drafts.

## Why LinkedIn first

For B2B buyers, LinkedIn is where the audience already reads. Several 2026 studies of AI-assistant citations (Profound, Semrush, Peec AI) also put LinkedIn among the most-cited sources for professional and B2B questions, so steady founder posting helps both reputation and visibility in AI answers. Results vary by industry; measure your own.

## Recommended connectors

All optional.

| Connector | Why |
|---|---|
| Notion or Google Drive | Voice memos, talk transcripts, past posts and the style guide the voice check reads. |
| Meeting notetaker or transcripts | Mine real stories and phrasing for posts (with consent of the people recorded). |
| Typefully or Buffer | Queue posts the founder has approved, through official APIs; never used to post unapproved drafts. |
| Canva or Figma | Banner images, carousels and post visuals in the brand kit. |

No LinkedIn automation or scraping tools: LinkedIn prohibits them and restricts accounts that use them.

## Example prompts

- "Help me build my LinkedIn presence. I'm the CEO; we sell <product> to <audience>. Here are three posts I wrote last year."
- "Rewrite my LinkedIn headline and About section. Here's the current text."
- "Here's my voice memo from this week. Draft my three posts with hook options."
- "Give me two comment options for this post I want to reply to."
- "Check this landing page copy against our voice before it goes live."
- "Can we say 'the fastest way to close your books' in this ad?"
- "Review this launch email: just the findings and a fixed version."

## Further reading

Links only; the skills here are original Infrenic work.

- [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins): Anthropic's business plugins, including `brand-voice` and the `marketing` plugin's brand review.
- [anthropics/skills](https://github.com/anthropics/skills): includes `brand-guidelines` for visual brand rules.
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills): a community marketing skills library with social and copy-editing skills.
- [LinkedIn: prohibited software and extensions](https://www.linkedin.com/help/linkedin/answer/a1341387)
- [Social Media Today: LinkedIn as a leading source for AI answers (Profound data)](https://www.socialmediatoday.com/news/linkedin-is-a-leading-source-for-ai-answers/814388/)
- [Semrush: most-cited domains in AI search](https://www.semrush.com/blog/most-cited-domains-ai/)
- [FTC: endorsements, influencers and reviews](https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews)
- [FTC CAN-SPAM compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- [ICO: business-to-business marketing](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/)

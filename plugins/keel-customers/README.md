# keel-customers

Turn a signed deal into a customer who gets value fast, and a successful customer into a case study prospects believe: a clean handoff from sales, a shared success plan with dated milestones, onboarding emails and checklists, and customer stories built from real numbers and approved quotes.

The agent drafts; you approve. Nothing is emailed, scheduled, shared with the customer, written to the CRM or published without your explicit yes, and case studies need the customer's written approval too.

Pairs with `keel-sales` (deal notes and mutual action plans feed the handoff) and `keel-foundation` (approved proof points go back into company context).

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-customers@keel-skills
```

Inside Claude Code, run the same commands with a leading slash (`/plugin marketplace add infrenic/keel-skills`, then `/plugin install keel-customers@keel-skills`). On claude.ai, zip a skill folder (for example `plugins/keel-customers/skills/customer-onboarding`) and upload it under **Customize → Skills**.

## Skills

| Skill | What it does | Typical prompt |
|---|---|---|
| [`customer-onboarding`](skills/customer-onboarding/SKILL.md) | Sales-to-CS handoff, kickoff agenda, success plan with goals and time-to-value milestones, onboarding email sequence, in-product checklist, risk signals and plays | "We just closed Northwind. Plan the onboarding from the deal notes" |
| [`case-study`](skills/case-study/SKILL.md) | Interview request and guide, fact table, full case study (challenge, solution, results), LinkedIn post, sales deck slide, website snippet, and a customer approval pack | "Turn this interview transcript with Contoso into a case study and a deck slide" |

References: [onboarding templates](skills/customer-onboarding/references/onboarding-templates.md) (handoff, milestones, kickoff agenda, risk signals) and [case study templates](skills/case-study/references/case-study-templates.md) (interview guide, structure, short versions, approval record).

## Recommended connectors

All optional. Without connectors, paste deal notes, transcripts and usage figures and the skills still work.

| Connector | Why |
|---|---|
| **HubSpot**, **Pipedrive** or **Salesforce** | Deal history, contacts and promises for the handoff; onboarding tasks after approval |
| **Granola**, **Fathom**, **Gong**, **Fireflies** or **Otter** | Sales call transcripts for the handoff, and recording the case study interview with consent |
| **PostHog**, **Amplitude**, **Mixpanel** or **Pendo** | Activation and adoption data for milestones, risk signals and case study evidence |
| **Gmail** or **Microsoft 365** | Draft onboarding, interview request and approval emails for you to send |
| **Google Calendar** or **Microsoft 365** | Kickoff and interview scheduling, on approval |
| **Notion**, **Google Docs** or **Asana** | A shared success plan and a case study draft the customer can comment on |
| **Slack** | Shared customer channels and internal handoff notes |

Check each vendor's site for current plans and connector availability before you buy.

## Example prompts

- "Here's the Gong transcript and the order form for Northwind. Write the handoff and flag anything sales promised that isn't standard."
- "Draft the kickoff agenda and a success plan working back from their 1 April go-live."
- "Write the onboarding emails, triggered by milestones, in our voice."
- "Which onboarding accounts are at risk this week, and what should we do about each?"
- "Prepare an interview guide for Contoso's head of finance for a case study."
- "Turn this transcript into a case study. Only use numbers she actually gave, and list what needs her confirmation."
- "Make a LinkedIn post and a sales slide from the approved Contoso case study."

## Further reading

- Agent Skills specification: <https://agentskills.io>
- FTC guides concerning endorsements and testimonials (US): <https://www.ftc.gov/legal-library/browse/rules/guides-concerning-use-endorsements-testimonials-advertising>
- ICO guidance on direct marketing and privacy (UK): <https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/>
- Granola MCP docs: <https://docs.granola.ai/help-center/sharing/integrations/mcp>
- HubSpot remote MCP server: <https://developers.hubspot.com/docs/build-with-ai/remote-mcp-server>

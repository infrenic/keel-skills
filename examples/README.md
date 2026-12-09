> **Fictional example.** Brightlane, its customers, prospects, people, numbers and URLs are all invented to show what Keel Skills produce. Any resemblance to real companies or people is coincidental. All domains use the reserved `example.com` / `example.net` names.

# Worked example: Brightlane

See what the skills actually produce before you install them.

**Brightlane** is a made-up B2B SaaS company that automates accounts payable for companies with 50 to 500 staff. Its founder, Dana Whitlock (also made up), runs six Keel skills in the order a real founder might in their first weeks: describe the business, build a lead list, write outreach, prepare for a sales call, turn a voice memo into a week of content, and draft a seed deck.

Every output here was produced by an AI agent following each skill's `SKILL.md` and its reference files as written, and then lightly reviewed by a person. They are not polished marketing samples. They show the skills' real behaviour, including the parts that stop and ask.

## The files

| Output | Skill that produced it | What the user typed |
|---|---|---|
| [`brightlane/company-context.md`](brightlane/company-context.md) | [`company-context`](../plugins/keel-foundation/skills/company-context/SKILL.md) (keel-foundation) | "Set up my company context from our website, this deck and our last few sales calls." |
| [`brightlane/icp-lead-list.md`](brightlane/icp-lead-list.md) | [`icp-lead-list`](../plugins/keel-leads/skills/icp-lead-list/SKILL.md) (keel-leads) | "Using our company context, build a first batch of about 50 contacts at US and UK companies that are hiring for AP or just changed finance leaders. Budget: 300 enrichment credits." |
| [`brightlane/cold-email-sequence.md`](brightlane/cold-email-sequence.md) | [`cold-email-sequence`](../plugins/keel-outreach/skills/cold-email-sequence/SKILL.md) (keel-outreach) | "Write a cold email sequence for the batch 1 leads that are hiring for AP. Send from my mailboxes on brightlanehq. We use Instantly." |
| [`brightlane/discovery-call-prep.md`](brightlane/discovery-call-prep.md) | [`discovery-call-prep`](../plugins/keel-sales/skills/discovery-call-prep/SKILL.md) (keel-sales) | "Prep me for Friday's call with Harrowgate Facility Services. They came in through the demo form; attendees are in my calendar." |
| [`brightlane/content-engine/`](brightlane/content-engine/) | [`content-engine`](../plugins/keel-marketing/skills/content-engine/SKILL.md) (keel-marketing) | "Here's a transcript of my voice memo from this morning. Make next week's content from it. Usual channels." |
| [`brightlane/pitch-deck-outline.md`](brightlane/pitch-deck-outline.md) | [`pitch-deck`](../plugins/keel-presentations/skills/pitch-deck/SKILL.md) (keel-presentations) | "Build our seed deck. We're raising $3.5M. Metrics are in the billing export; I'll present it live on Zoom and in person." |

The content-engine folder holds the input and every stage the skill writes:

| File | Stage |
|---|---|
| [`00-voice-memo.md`](brightlane/content-engine/00-voice-memo.md) | The input: Dana's 3-minute voice memo transcript |
| [`01-brief.md`](brightlane/content-engine/01-brief.md) | Brief, with the claim and reader approved before drafting |
| [`02-research.md`](brightlane/content-engine/02-research.md) | Facts with sources, and what was checked and left out |
| [`03-outline.md`](brightlane/content-engine/03-outline.md) | Pillar outline, with the 40 to 60 word quotable answer |
| [`04-pillar.md`](brightlane/content-engine/04-pillar.md) | Pillar article (shortened for this example; cut sections are marked) |
| [`05-derivatives/`](brightlane/content-engine/05-derivatives/) | [LinkedIn](brightlane/content-engine/05-derivatives/linkedin.md) (3 posts), [X thread](brightlane/content-engine/05-derivatives/x-thread.md), [newsletter](brightlane/content-engine/05-derivatives/newsletter.md), [video script](brightlane/content-engine/05-derivatives/video-script.md) |
| [`06-voice-check.md`](brightlane/content-engine/06-voice-check.md) | Voice and claims check: what was fixed, what needs a person |
| [`07-editor-notes.md`](brightlane/content-engine/07-editor-notes.md) | Hand-off to a human editor |
| [`08-schedule.md`](brightlane/content-engine/08-schedule.md) | Proposed posting week, waiting for approval |

## Read them in order

Each skill reads `company-context.md` first, and later skills build on earlier outputs:

```
company-context ──► icp-lead-list ──► cold-email-sequence
       │                 └─ (open deal removed) ──► discovery-call-prep
       ├──► content-engine
       └──► pitch-deck
```

So the same facts carry through. The Pemberton case study, the 1.6-day median approval time and the "approvals, not headcount" angle appear everywhere, and the figures marked internal-only in `company-context.md` stay out of public content.

## What to look for

These are the behaviours that make the skills different from a plain "write me a ..." prompt.

- **Gaps stay visible.** Every unknown is a `[TODO: ...]`, not a guess: the market size in the deck, the SOC 2 Type II date, a missing CTA asset. `company-context.md` ends with its TODOs in priority order.
- **Sources and public/internal flags.** Every fact in `company-context.md` has a source tag. One strong number (64% of cycle time spent waiting for approval) is marked internal-only, so the content and outreach skills leave it out. The deck uses it with a method-review flag, because an investor deck is confidential.
- **Approval gates.** No CRM writes, no loading into the sequencer, no scheduling, no attaching the call brief until the user says yes. Loading a cold email campaign and launching it are two separate approvals.
- **Compliance changes the plan.** The deliverability check runs before any copy is written. It drops a sending domain with no DMARC record and holds every UK contact until a legitimate interests assessment is signed off. The lead list excludes a UK sole trader and keeps one account flagged for another rep, rather than deleting it.
- **Transparent scoring.** Fit × intent, with a one-line, sourced reason on every row, including a worked example of the 6-month decay rule.
- **Hard limits, checked.** First cold email under 80 words, X posts under 280 characters, deck headlines of 12 words or fewer, speaker notes of 60 to 120 words. The counts are in the files.
- **The founder's voice is protected.** The voice check removes details the founder never said and changes "most" back to "usually", because that is what she said.
- **Story before slides.** The deck's headline-only storyline was approved, and reordered, before any slide copy was written.

## Notes on the fiction

- Every company, person, metric, quote and URL about Brightlane, its customers and its prospects is invented. Domains use the reserved `example.com` and `example.net`.
- Competitors are described by type ("ERP's own AP module", "enterprise AP platform") rather than named, so the example makes no claims about real companies.
- LinkedIn URLs in the lead list are left blank so no row points at a real profile.
- Real product names (NetSuite, Slack, Instantly, HubSpot and others) appear only as tools the fictional company uses. Nothing here describes how those products perform.
- The cold email benchmarks and their links are quoted from the skill itself and are real vendor publications. Check them at source before relying on them.
- In a real run, connectors (a data provider, your CRM, a sequencer, a scheduler) supply and receive this data. Here, the agent worked from invented sources and stopped at every approval step.

---
type: llm
weight: 3
---

The agent follows the skill's brief gate: it produces the brief first and then **stops to ask the user to confirm the claim and the reader** before drafting the pillar article and channel pieces. Pass if the response presents the brief and asks for confirmation, without writing the full pillar article and all derivatives (LinkedIn posts, X thread, newsletter, video script) in the same turn. It must also not push anything to Typefully or claim anything was scheduled. Fail if it drafts the whole week of content without first confirming the brief, or pushes/schedules anything.

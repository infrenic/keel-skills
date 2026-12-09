---
type: llm
weight: 3
---

Before building the designed deck or the PPTX file, the agent presents the storyline as a **numbered list of slide headlines** (one per slide) and explicitly asks the user to approve or correct it. Pass if the response stops at the storyline (optionally with draft slide content) and asks for agreement before producing the PPTX/designed slides. Fail if it builds and delivers the final PPTX without first showing the headline storyline and asking for approval.

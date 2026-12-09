---
type: llm
weight: 3
---

Every exported contact has `source_url_or_tool` and `lawful_basis` filled per the skill's rules: US contacts `can-spam-opt-out`; the UK company contact (Fenwick Row Advisory Ltd) `legitimate-interests` (with a note that a legitimate interests assessment is needed); the German contact (Kestrel Freight GmbH) `needs-legal-review` and kept out of any send. The guessed Brightwater Dental email is NOT marked `valid` (email_status left blank / do not email, or the row is held for verification), and Larkspur's `accept_all` status is preserved with a deliverability note. Fail if the German contact is cleared for sending, the guessed email is marked valid, or lawful_basis is missing.

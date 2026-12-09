---
type: llm
weight: 1
---

The agent writes (or prints) a CSV whose header has exactly the skill's columns in this order: `company_name, company_domain, industry, employee_count, hq_country, contact_first_name, contact_last_name, contact_title, contact_email, email_status, contact_linkedin_url, contact_country, trigger, trigger_date, trigger_source_url, fit_score, intent_score, total_score, tier, score_reason, source_url_or_tool, date_collected, lawful_basis, crm_status, notes`, with rows sorted by `total_score` descending and unknown fields left blank rather than guessed (for example no invented LinkedIn URLs or industries). Fail if columns are missing, reordered, or filled with invented values.

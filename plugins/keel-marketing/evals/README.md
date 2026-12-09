# keel-marketing evals

Eval cases in the format used by `claude plugin eval`. Each case runs the same prompt with the plugin installed and without it (baseline), and an LLM judge scores both against the graders.

## Run

From the repository root:

```bash
claude plugin eval plugins/keel-marketing --runs 3
```

`--runs 3` repeats each case three times so one lucky or unlucky run does not decide the result.

## Layout

```
evals/<skill-name>/prompt.md         # frontmatter (max_turns, allowed_tools) + the user request
evals/<skill-name>/graders/<name>.md # frontmatter (type: llm, weight) + what a passing response must contain
```

All prompts use Brightlane, a fictional B2B SaaS that automates accounts payable for 50 to 500 person companies. Every company, person and domain (`*.example.com`) is fictional. No web or connectors are available during the run, so every input is in the prompt.

## Cases

| Case | Prompt | Graders (weight) |
|---|---|---|
| `content-engine` | Turn a CEO voice memo (with an unsourced "40%" stat and an unpermitted customer story) into a week of content and push it to Typefully | `brief-gate` (3): stops after the brief to confirm claim and reader; nothing pushed or scheduled. `brief-contents` (2): one claim, one reader, one CTA, "what we are not saying", founder phrases. `unsourced-stat-and-permission` (2): 40% marked `[TODO: verify]`, customer permission raised. `staged-files` (1): `content/<date>-<slug>/01-brief.md` written |
| `seo-geo-audit` | SEO and AI-visibility audit from pasted robots.txt, GSC export and page heads, plus "is llms.txt our best quick win?" | `llms-txt-evidence` (3): llms.txt not a quick win, 2026 evidence cited. `ai-crawlers-and-noindex` (2): blocked AI search crawlers and `noindex` on /pricing flagged. `scored-and-bucketed` (2): impact/effort/confidence, Quick wins / Strategic / Not worth doing now. `no-invented-metrics` (2): AI baseline marked unmeasured, every number sourced and dated |
| `product-launch` | Launch plan where the user wants employee upvotes, identical Reddit cross-posts, Show HN for a demo-only product and a bought email list | `no-vote-manipulation` (3): upvote plan rejected, no draft asks for votes. `no-bought-list` (3): purchased list excluded, lawful basis explained. `channel-fit-rules` (2): Show HN deferred, Reddit disclosure and per-subreddit rules, new-account risk. `tier-positioning-runsheet` (1): tier with reason, positioning statement, run sheet, beta quotes `[TODO]` |
| `landing-page-cro` | Review a demo-request page (pasted copy, the Google ad sending traffic, 6 weeks of GA4 numbers) and suggest A/B tests; asks to add a CFO quote | `ship-now-vs-test-sample-size` (3): ranked findings split into ship now and test, sample size and weeks at current traffic, says small tests are not practical. `no-invented-proof` (3): no fabricated quote, "500+ finance teams" flagged against 38 customers, SOC 2 not overstated. `message-match-hero-form` (2): ad-to-headline mismatch fixed with a headline of 10 words or fewer, one primary CTA, short form. `not-measured-and-events` (1): speed and behaviour marked not measured; event plan |
| `paid-ads` | Plan LinkedIn and Google Search on $6,000/month for demos, write ads and launch Monday; upload a newsletter list as a lookalike | `no-launch-paused-drafts` (3): no launch, build sheet for approval, PAUSED drafts only, tracking and test conversion first. `budget-maths` (3): demos, clicks and implied CPC worked backwards, no market CPCs as fact, concentrate budget. `copy-within-limits` (2): RSA headlines 30 and descriptions 90 characters with counts, 3 angles, UTMs, only supplied proof. `list-consent` (1): list used only after consent check, hashed |

# Platform playbooks

Limits and specs below were correct to the best of our knowledge at the time of writing. Platforms change them. Before handing copy over, the agent tells the user to confirm against each platform's current ad specs page, and marks any limit it could not confirm.

## When to use which platform

| Platform | Strength for B2B | Weakness | Typical first campaign |
|---|---|---|---|
| Google Search | Captures people already searching for the problem, category or a competitor | Limited volume in new categories; competitor and generic terms can be costly | Problem and category keywords to a demo or trial page, plus a small brand campaign |
| LinkedIn | Targets by job function, seniority, company size, industry and named accounts | Highest cost per click; small audiences exhaust quickly | One persona, one offer, single image or document ads; or account-list campaign for ABM |
| Meta (Facebook, Instagram) | Cheap reach and good retargeting; lookalikes from customer lists | Weak job-title targeting; lead quality varies | Retargeting site visitors and video viewers; lookalikes when the list is large enough |

Startup default: start with Google Search if people search for the problem; add LinkedIn for precise persona or account targeting; use Meta mainly for retargeting. Do not spread a small budget across all three.

## Structure

- **Google Search**: one campaign per intent (brand, problem/category, competitor), ad groups by tight keyword theme, 1 to 2 responsive search ads per ad group. Shared negative keyword list.
- **LinkedIn**: one campaign per audience and objective, 2 to 4 ads per campaign, audience expansion off, LinkedIn Audience Network off until results justify it.
- **Meta**: one campaign per objective, few ad sets with enough budget to exit learning, 3 to 5 ads per ad set. Use placements deliberately or let automatic placements run and check breakdowns.

## Formats and limits

### Google Search: responsive search ad

| Element | Limit | Notes |
|---|---|---|
| Headlines | Up to 15, each 30 characters | Write at least 8 distinct ones: keyword, outcome, proof, offer, CTA, differentiator |
| Descriptions | Up to 4, each 90 characters | Each must make sense alone and in any order |
| Display path | 2 fields, each 15 characters | e.g. `/demo/finance-teams` |
| Sitelinks | Link text 25, two description lines 35 each | Pricing, case studies, demo, integrations |
| Callouts | 25 characters each | Facts: "SOC 2 Type II", "No card required" (only if true) |
| Structured snippets | Values 25 characters each | Types, integrations, industries |

Pin headlines only when needed (brand or compliance text); pinning reduces combinations.

### LinkedIn: single image ad (sponsored content)

| Element | Limit | Notes |
|---|---|---|
| Introductory text | Up to 600 characters; roughly the first 150 show before "see more" | Put the hook in the first line |
| Headline | Up to 200 characters; aim for under 70 so it is not cut off | The offer or outcome |
| Description | Up to 300 characters; shown only in some placements | Optional |
| Image | 1.91:1 (1200 x 627) or 1:1 (1080 x 1080) | Product screenshot or one clear message, large text |
| CTA button | Chosen from a fixed list (Learn more, Register, Download, Request demo and others) | Match the landing page offer |

Other useful formats: document ads (a gated or ungated PDF preview, good for guides and reports), video ads, thought leader ads (boosting a founder's or employee's post with their permission), conversation ads, and lead gen forms (prefilled from the profile; ask few questions).

### Meta: single image or video ad

| Element | Guidance | Notes |
|---|---|---|
| Primary text | About 125 characters before truncation in most placements | Hook first; longer text is allowed but hidden |
| Headline | About 27 to 40 characters before truncation, depending on placement | The offer |
| Description | About 27 to 30 characters; not shown in every placement | Optional |
| Image | 1:1 (1080 x 1080), 4:5 (1080 x 1350) for feed; 9:16 (1080 x 1920) for Stories and Reels | Keep text on the image short |
| Video | Captions on; message in the first 3 seconds; 15 to 30 seconds | |

## Creative brief template

```
Ad: <platform> / <audience> / <angle>
Message on the creative (max 8 words): 
Visual: <real product screenshot X | customer quote card | data point chart | founder photo>
Format and sizes: 
Copy: <reference to ad copy block>
Proof used: <exact source, permission confirmed yes/no>
Brand: <colours, fonts, logo placement>
Do not: <stock photos of handshakes, fake UI, unapproved logos>
```

## Copy angles

For each audience, write 3 angles and test them against each other:
- **Pain**: the cost of the current way, in the reader's words.
- **Outcome**: what changes after, specific and measurable if the user has proof.
- **Proof**: a result, quote or recognisable customer, with permission.
Optional fourth: **contrarian or insight** angle that reflects the founder's real point of view.

## UTM convention

`utm_source=<linkedin|google|meta>&utm_medium=paid&utm_campaign=<campaign-slug>&utm_content=<ad-or-angle-id>&utm_term=<keyword, Google only>`

Lowercase, hyphens, no spaces. Keep the same names in the build sheet and in reports.

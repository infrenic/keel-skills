# Shot list template

One row per recorded clip. The shot list doubles as the click-path for a browser
automation connector and the checklist for a manual recording.

## Recording setup

| Setting | Value |
|---|---|
| Environment URL | [staging or demo URL, never production with real customer data] |
| Demo account | [account name; log in before recording starts] |
| Viewport / window | 1920x1080 (or 1280x720), browser zoom 100% |
| Theme | [light / dark, match brand] |
| Clean-up | Notifications off, extensions hidden, bookmarks bar hidden, demo data loaded |
| Output folder | [path]; file naming `S01_hook.webm`, `S02_problem.webm`, ... |

## Shots

| ID | Beat | Start screen / URL | Actions (exact) | Wait for | End state that must be visible | Target length | Zoom / callout |
|---|---|---|---|---|---|---|---|
| S01 | Hook | [/reports/monthly] | Hold 3 s on finished report | Page fully loaded | [Finished report with totals] | 5 s | Zoom 1.5x on total; label "[5 words max]" |
| S02 | Problem | [/import] | Scroll slowly through raw rows | - | [Unmatched rows visible] | 8 s | None |
| S03 | Moment 1 | [/import] | Click "[button label]" | "[success text]" visible | [Matched rows highlighted] | 15 s | Zoom on button, then on result count |
| S04 | Moment 2 | [...] | Type "[demo text]" in [field]; press Enter | [...] | [...] | 15 s | Callout "[label]" |
| S05 | Moment 3 | [...] | [...] | [...] | [...] | 18 s | Zoom on the payoff number |
| S06 | CTA | End card (composed, not recorded) | - | - | Logo, CTA, URL | 5 s | - |

Rules for each row:

- One action and one visible result per shot. Split anything longer.
- Write actions with exact button labels and exact text to type, so a browser connector can
  follow them and a human can repeat them.
- "Wait for" names a visible signal (text, element, spinner gone), not a fixed delay.
- Leave about 1 s of stillness before and after each action as editing handles.
- Record a still screenshot at each end state for thumbnails and callout placement.

## Reframe notes for 9:16 and 1:1

| ID | Active area to keep in vertical / square crop | Caption position |
|---|---|---|
| S01 | [e.g. right panel with totals] | Lower third, above bottom 20% |
| S03 | [button and result list] | Upper third, below top 15% |

## Recording log (fill during recording)

| ID | File | Duration | Take OK? | Issue / retake note |
|---|---|---|---|---|
| S01 | | | | |

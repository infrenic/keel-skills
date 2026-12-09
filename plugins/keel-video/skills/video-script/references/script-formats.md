# Script formats, template and platform specs

## Beat timing per format

Word counts are spoken words at about 2.5 words per second, leaving room for pauses.

### 15 seconds (about 32 words)

| Time | Beat | Words |
|---|---|---|
| 0 to 3 s | Hook | 8 |
| 3 to 11 s | One point, shown | 18 |
| 11 to 15 s | CTA | 6 |

### 30 seconds (about 70 words)

| Time | Beat | Words |
|---|---|---|
| 0 to 3 s | Hook | 8 |
| 3 to 10 s | Problem | 17 |
| 10 to 24 s | Answer: what it is and the result | 33 |
| 24 to 30 s | CTA | 12 |

### 60 seconds (about 140 words)

| Time | Beat | Words |
|---|---|---|
| 0 to 3 s | Hook | 8 |
| 3 to 12 s | Problem and its cost | 22 |
| 12 to 22 s | The answer in one sentence | 25 |
| 22 to 46 s | Three points or three steps, 8 s each | 55 |
| 46 to 54 s | Proof (a sourced number or permitted customer result) | 18 |
| 54 to 60 s | CTA | 12 |

### 90 seconds (about 210 words)

| Time | Beat | Words |
|---|---|---|
| 0 to 4 s | Hook | 10 |
| 4 to 16 s | Problem and its cost | 30 |
| 16 to 26 s | Why now / what changed | 25 |
| 26 to 36 s | The answer in one sentence | 25 |
| 36 to 66 s | Three points, 10 s each | 70 |
| 66 to 80 s | Proof | 30 |
| 80 to 90 s | CTA | 20 |

## Two-column script template

| # | Time | Voiceover | On-screen text | Visual / b-roll (source) | Notes |
|---|---|---|---|---|---|
| 1 | 0:00 to 0:03 | [Hook line] | [Max 6 words] | [Concrete shot] ([provided / capture / stock: "terms" / generated: "prompt" / motion]) | [Music in, SFX] |
| 2 | 0:03 to 0:10 | | | | |
| 3 | | | | | |
| n | | [CTA line] | [CTA + URL or "link in bio"] | End card: logo, CTA | [Music out] |

Avatar scenes add two columns: **Layout** (avatar full / avatar corner + screen / screen
only) and **Pronunciation** (for numbers, names, acronyms).

## Hook worksheet

Write one per pattern, then pick.

| Pattern | Draft hook (spoken) | On-screen text (6 words max) |
|---|---|---|
| Outcome first | | |
| Specific number | | |
| Direct callout | | |
| Contrarian | | |
| Visual pattern break | (describe the frame) | |
| Viewer's question | | |

Score each 1 to 3 on: clear in 3 s, specific, true and sourced, relevant to the viewer.
Pick the highest; break ties toward the more specific hook.

## Platform specs

Shapes and safe areas are stable; length and file-size limits change often. Confirm
current limits in each platform's help pages before final render.

| Platform | Aspect | Resolution | Recommended length | Captions | CTA style | Text safe area |
|---|---|---|---|---|---|---|
| Website / landing page | 16:9 | 1920x1080 | 60 to 90 s | SRT/VTT track; burn in for autoplay loops | Spoken + end card with URL | Central 90% |
| YouTube (long form) | 16:9 | 1920x1080 or 3840x2160 | 60 to 120 s for explainers | Upload SRT | Spoken + end screen | Central 90% |
| YouTube Shorts | 9:16 | 1080x1920 | 15 to 45 s | Burned in | "Link in description" / pinned comment | Avoid top 15%, bottom 20%, right edge |
| Instagram Reels | 9:16 | 1080x1920 | 15 to 45 s | Burned in | "Link in bio" | Avoid top 15%, bottom 20%, right edge |
| TikTok | 9:16 | 1080x1920 | 15 to 45 s | Burned in | "Link in bio" | Avoid top 15%, bottom 20%, right edge |
| LinkedIn feed | 1:1 or 4:5 (16:9 accepted) | 1080x1080 / 1080x1350 | 30 to 60 s | Burned in (mostly watched muted) | "Link in comments" or post text | Central 85% |
| Paid social ads | Per placement: 9:16, 1:1, 4:5 | As above | 6, 15 or 30 s | Burned in | On-screen CTA from frame 1 | As platform |
| Sales email | 16:9 | 1920x1080 | 45 to 90 s | Burned in | Reply or booking link in the email | Central 90% |

Encoding defaults: H.264 MP4, 30 fps, AAC audio, loudness around -14 LUFS.

## Caption rules

- Max 2 lines; about 32 to 42 characters per line.
- Break lines at natural phrase boundaries; never split a name or number.
- Each caption on screen 1 to 6 s, synced to speech.
- High contrast (light text on a dark box or outline); same position throughout,
  moved only to avoid covering key UI.

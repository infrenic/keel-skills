# keel-video

Product demo and explainer videos: script, record a real click-path, voiceover, captions
and render.

These skills treat video as a production pipeline with checkpoints: a timed script the
user approves, a shot list that doubles as a click-path, recording from the real product
(never faked), voiceover, composition with captions, zooms and callouts, then renders per
channel. Each paid step (voice, avatar, hosted render) waits for the user's go-ahead.

## Skills

| Skill | What it does | Output |
|---|---|---|
| [`product-demo-video`](skills/product-demo-video/SKILL.md) | Script (hook, problem, 3 key moments, CTA) with timing, shot list, recording via a browser automation connector or manual capture, voiceover, captions/zooms/callouts, renders for 16:9, 9:16 and 1:1 | Script, shot list, raw clips, audio, SRT/VTT, MP4s per channel, editable composition |
| [`video-script`](skills/video-script/SKILL.md) | Scripts for 15/30/60/90 s explainer, social and AI-avatar videos: hook options, two-column timed script, on-screen text, b-roll notes, platform versions | Hooks, master script, platform versions, asset list |

Both skills read `company-context.md` from the `keel-foundation` plugin when it is
present.

## Install

Works with Claude, Codex, OpenCode, Cursor and any agent that reads `SKILL.md`: see [Install for any agent](../../README.md#install-for-any-agent). Claude Code users can also install it as a plugin:

```bash
claude plugin marketplace add infrenic/keel-skills
claude plugin install keel-video@keel-skills
```

On claude.ai, zip a skill folder (for example `plugins/keel-video/skills/video-script`) and upload it under
**Customize → Skills**.

## Recommended connectors and tools

None is required. Without connectors, the skills produce scripts, shot lists and an edit
decision list, and the user records and edits manually.

| Tool | Why | Cost notes |
|---|---|---|
| Playwright MCP | Drives the real app and records each shot as WebM, plus screenshots (video needs `--caps=devtools`) | Free, open source |
| ElevenLabs MCP | Voiceover from the approved script, one file per beat | Entry paid plan about $6/month; Creator about $22/month for professional voice cloning (third-party figures) |
| Remotion (agent skills or Claude Code plugin) | Code-first composition in React: captions, zooms, callouts, one composition per aspect ratio, local MP4 render | Free for individuals and companies of up to 3 people; company licence from $25/seat/month (Remotion pricing page) |
| Descript connector | Final edit, AI clean-up and share links for teams that edit in Descript | Prices not verified here |
| HeyGen HyperFrames connector | HTML-to-video compositions rendered on HeyGen (beta; hosted render uses default MP4 settings) | Uses HeyGen credits; plans roughly $0 to $149/month, sources disagree on the Pro price (third-party figures) |
| Synthesia connector | AI-avatar videos from an approved script | Prices not verified here |
| Arcade connector | Interactive click-through demos and product videos as an alternative to linear video | Prices not verified here |

No Claude integration was found for Supademo, Storylane or Screen Studio at the time of
writing; record manually and continue with the same skills.

## Example prompts

- "Make a 60-second demo video of our invoice matching flow for the landing page, plus a vertical cut for Reels."
- "Record the onboarding flow on staging with Playwright and add captions and zooms in Remotion."
- "Here are my screen recordings. Write the voiceover, then compose a 1:1 version for LinkedIn."
- "Write a 30-second explainer script for our launch, with five hook options."
- "Script a 90-second HeyGen avatar video explaining our security model to IT buyers."
- "Turn this blog post into a 45-second Shorts script with on-screen text and b-roll notes."

## Further reading

- Playwright MCP: https://github.com/microsoft/playwright-mcp
- ElevenLabs MCP: https://github.com/elevenlabs/elevenlabs-mcp
- Remotion agent skills: https://www.remotion.dev/docs/ai/skills
- Remotion skills source: https://github.com/remotion-dev/remotion/tree/main/packages/skills
- Remotion licence and pricing: https://www.remotion.dev/docs/license/pricing
- HyperFrames MCP guide: https://hyperframes.heygen.com/guides/mcp
- Synthesia MCP: https://www.synthesia.io/mcp
- Descript MCP connectors: https://www.descript.com/blog/article/mcp-connectors
- Arcade MCP: https://www.arcade.software/post/meet-the-arcade-mcp

# Stickman Survival Thriller

> High-contrast eerie stickman stories: survival rules, urban legends, 3-second shot discipline.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Stickman and character styles). Version 1.3.1.

Produces tense second-person survival stories with stick figures ("You are locked in a mall at night. Here are the rules."): stark light and shadow, a cold eerie palette with one warning colour, hard cuts with a 3-second maximum shot dwell, a setup/payoff opening inside the first 3 seconds, condensed ominous poster typography, numbered rule cards, flashlight cones, flicker and seeded film grain. Ships a runnable deterministic Canvas2D scene in 16:9 and 9:16, a shot-dwell checker, an audio plan (first-frame sound, low drones, one event per SFX) and variations (red emergency, green night vision, sepia found-footage, white hospital). Use when the user asks for a "survival thriller stickman", "rules horror video", "you wake up in... scenario", "creepy stick figure story", "analog horror style stickman", "survival rules animation", or "suspense short with stick figures".

## Demo film

[![Lost in the woods at night](examples/demo/preview.gif)](examples/demo/demo-16x9.mp4)

**Lost in the woods at night**: You left the trail and the light is gone. Three real rules (stay put, three whistle blasts, get off the cold ground) told as a second-person survival thriller in hard cuts.
42 s · 16:9 · no narration, the script is shown as captions (CC) · [watch the full film](examples/demo/demo-16x9.mp4) · [captions file](examples/demo/cc.srt) · [poster](examples/demo/poster.jpg)

The film is rendered entirely from code by this skill ([`demo.html`](examples/demo/demo.html)). Rebuild it from the
central repository with `python3 tools/make_demo.py stickman-survival-thriller-style`.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/stickman-survival-thriller-style.git ~/.claude/skills/stickman-survival-thriller-style
```

Project-only install: clone into `<your-project>/.claude/skills/stickman-survival-thriller-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `stickman-survival-thriller-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the stickman-survival-thriller-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  lighthouse-rules-outline.md
  demo/
    cc.srt
    demo-16x9.mp4
    demo.html
    demo.json
    poster.jpg
    preview.gif
    readcheck.json
references/
  stick-rig.md
  tension-grammar.md
scripts/
  check_shot_dwell.py
templates/
  scene.html
  shots.json
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).

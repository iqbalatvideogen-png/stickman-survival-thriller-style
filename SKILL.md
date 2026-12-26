---
name: stickman-survival-thriller-style
description: "Produces tense second-person survival stories with stick figures (\"You are locked in a mall at night. Here are the rules.\"): stark light and shadow, a cold eerie palette with one warning colour, hard cuts with a 3-second maximum shot dwell, a setup/payoff opening inside the first 3 seconds, condensed ominous poster typography, numbered rule cards, flashlight cones, flicker and seeded film grain. Ships a runnable deterministic Canvas2D scene in 16:9 and 9:16, a shot-dwell checker, an audio plan (first-frame sound, low drones, one event per SFX) and variations (red emergency, green night vision, sepia found-footage, white hospital). Use when the user asks for a \"survival thriller stickman\", \"rules horror video\", \"you wake up in... scenario\", \"creepy stick figure story\", \"analog horror style stickman\", \"survival rules animation\", or \"suspense short with stick figures\"."
---

# Stickman survival thriller

Second-person survival stories told under pressure: the viewer is "you", the stick figure is their body, and the rules are the only way out. The style lives on three disciplines: something changes on screen at least every 3 seconds, light is a resource (most of the frame is dark), and typography speaks like a warning sign.

## When to use

- "Rules" stories, survival scenarios, urban-legend style fiction, escape puzzles.
- Shorts (30–60 s) and long-form (8–20 min) fiction series with recurring locations.
- Suspense-first storytelling where gore is not needed.

## When not to use

- True crime or real investigations: `lemmino-noir-style` (real people need sourcing and care).
- Light comedy: `stickman-meme-shorts-style`.
- Calm educational content: `stickman-minimal-style`.

## Inputs

| Input | Default |
|---|---|
| Premise (place, time, threat, the twist) | required |
| Number of rules | 5–7 for long-form, 2–3 for a Short |
| Format | 9:16 Short 45 s and 16:9 long-form |
| Voice | ElevenLabs via `voiceover-direction`, preset "Cinematic documentary" adjusted: 135–145 WPM, `[softly]`, `[serious]`, `[whispers]` for rule text, one `[urgent]` near the climax; or own voice recorded close-mic |
| Intensity | PG-13: implied threats, no gore, no real places named as dangerous |
| Variation | Cold mall |

## Workflow

1. **Gates**: premise → outline → script → voice sample → style + animated sample → first full scene → full production. Log in `brief.md` `## Decisions`. Fiction needs no source ledger, but any real-world safety claim (for example "carbon monoxide is odourless") goes to `research/ledger.md` via `source-verification`.
2. **The first 3 seconds.** Setup line (situation, ≤ 6 words) on screen by 0.3 s, picture change at 1.0–1.5 s, payoff line ("you're still inside") revealed whole by 2.0 s and held 0.5 s. Sound starts on frame 1 (no silent intro).
3. **Rules outline.** Each rule = card (number + rule) → demonstration shot(s) → consequence hint → next rule. Rules escalate; one rule contradicts or reframes another for the twist.
4. **Script** in `retention-scriptwriting` with short declarative sentences; every 2–3 sentences, a picture change is noted `[CUT: …]`.
5. **Shot list** in `storyboard/shots.json`; run `python3 scripts/check_shot_dwell.py storyboard/shots.json --max 3.0 --first 3`. A shot may last up to 3 s only if its picture state changes inside it; otherwise cut sooner.
6. **Scene build** from `templates/scene.html`; style sample both aspects → approval → full production. Mix with `sound-design-mix` using the audio plan below; review with `video-quality-review` (include the visibility check: every key action must read on a phone at 50 % brightness).

## Style bible

**Palette (Cold mall)**

| Role | Hex |
|---|---|
| Void / deepest shadow | `#06080C` |
| Night navy (walls far) | `#0D1320` |
| Wall | `#151C2B` |
| Floor | `#111723` |
| Cold light (fixtures, cones) | `#A9C1D1` |
| Bone (text, figure ink in light) | `#ECE4D2` |
| Warning (rule numbers, payoff line, danger) | `#E05A47` |
| Amber (rare warm light: exit sign, lighter) | `#E2A33B` |

Rule: 70–85 % of the frame is under 15 % brightness. Only one warm source at a time.

**Light.** One-point perspective corridors and rooms. Lights go out in sequence (0.15–0.3 s apart) with a 2-frame flicker before each. Flashlight cone composited with `'lighter'`, soft edge, 0.6–0.8 rad wide, swept by `E.sine`. Vignette 35–55 %. Seeded per-frame grain α 0.04–0.07 and a 1–3 % brightness flicker (seeded per frame, deterministic).

**Figures.** Small in frame (8–15 % of height) to make spaces feel large; bone ink on dark. The protagonist has no face detail beyond eyes. Threats are shapes: mannequins, silhouettes, eyes in the dark. A threat moves only when the camera is not on it, or by one slow motion (a head turn over 0.8 s) — stillness is scarier than motion.

**Typography.** Poster lettering from the template's stroke font: condensed (`sx` 0.78), tracking 0.2, heavy line, offset dark shadow (6 px). Setup lines in bone, payoff/danger lines in warning red, revealed whole (not typed) and settling 4 px downward over 0.3 s. Rule cards: dim the scene to 25 %, a small `RULE` label in cold light beside a large red number (cap ≈ 90 px), rule lines in bone (cap 44–56 px) revealed whole, one line every 0.35 s, the operative line (the action to take) in red; hold 1.6–2.4 s. Max 8 words per rule line, 2 lines.

**Shot discipline.** Hard cuts only; 1.5–3.0 s per shot; never 3 s of an unchanged picture. Vary scale: wide corridor → mid figure → extreme close-up (eyes) → insert (object) → wide.

**Camera.** Mostly locked. Allowed: slow push 2–4 % over a shot for dread; a 2-frame jolt (6 px) on scares; no zooms over 1.1×.

**Audio plan.**
- Frame 1: room tone + low drone (40–80 Hz) at −24 dB.
- Ambience layer per location (HVAC hum, distant escalator), ducked under narration.
- Foley: one coherent event per SFX (a light switching off = one clunk per light, slightly delayed per distance).
- Emotional punctuation: sub hit on rule cards (−16 dB), reversed swell 1 s before a reveal, then silence 0.3 s.
- Music: sparse pads or none; narration sits about 20 dB above the bed.
- Mix to −14 LUFS; keep dynamic range (no heavy limiting of the drones).

## Variations

1. **Cold mall** (default palette).
2. **Red emergency**: void `#0A0405`, walls `#1E0B0D`, light `#FF4D3A` (emergency strip), text bone `#F1E3DA`, warning becomes white `#FFFFFF` for contrast.
3. **Night vision**: everything in greens `#031008`, `#0E3B1E`, light `#8CFF9E`, scanlines every 4 px α 0.08, grain α 0.09, warning `#FFE45E`.
4. **Found-footage sepia**: `#100C08`, `#2B2117`, light `#D9C3A0`, timestamp in the corner (`REC 02:14:09` style, monospace), heavier vignette 60 %.
5. **White hospital**: inverted dread — paper `#E9ECEC`, shadows `#9AA3A6`, ink `#1A1E20`, warning `#C3262E`; lights flicker to black instead of off.

## The template

`templates/scene.html`: 17.4 s sample "Night shift rules". Seven shots, each ≤ 2.6 s: lights going out over a lone guard with setup/payoff text inside 2.4 s, a flashlight sweep, rule card 1, mannequins (the third turns its head), an eyes-in-the-dark close-up, rule card 2, music from a speaker with the guard hiding behind a planter, fade to black. Exports `window.__scene.shots` for the dwell checker. See `references/stick-rig.md` and `references/tension-grammar.md`.

## Demo

`examples/demo/` holds a 41.6 s silent film with burned-in CC, "Lost in the woods at night": 17 hard cuts (all ≤ 3.0 s) through a dusk-to-dark hook, three rule cards with their demonstrations (stay put and hug a tree, with a top-down footprint loop; three whistle blasts with sound rings; the cold ground stealing heat in a cross-section, then sitting on a pack and leaves), searchers' lights, the answered whistle and the end card. The rules are standard wilderness-safety advice; the second-person narration lives in the CC track. Rebuild: `python3 tools/make_demo.py stickman-survival-thriller-style`.

## Quality checklist

- [ ] `check_shot_dwell.py --max 3.0 --first 3` passes.
- [ ] Setup text visible by 0.3 s; payoff complete by ≤ 2.5 s; sound on frame 1.
- [ ] Every rule card readable for ≥ 1.6 s; ≤ 8 words per line.
- [ ] Key actions visible at 50 % screen brightness (check a frame with levels: subject ≥ 35 % luminance).
- [ ] Only one warm light at a time; red used only for danger/rules/payoff.
- [ ] Grain and flicker are deterministic (same frame twice gives identical PNGs).
- [ ] No real brand, mall or venue named; no gore.

## Common mistakes

- Too dark to read on phones: keep the subject in a pool of light.
- Typing rule text letter by letter: it slows tension. Reveal whole, then underline.
- Constant music: silence before a reveal is the strongest tool.
- Long establishing holds: split into two shots with a picture change.
- Over-showing the threat: suggest with shapes and sound; reveal once, late.
- Ground line in the caption band: feet and props below y 900 (16:9) get covered by burned-in captions. Keep the ground at y ≤ 850 and the darkest, emptiest part of the frame below it.
- A lit tree trunk drawn as a flat light-coloured wedge reads as a beam of light. Draw trunks dark with a thin cold rim on one side.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Letters merge in condensed type | Increase tracking (0.2 → 0.28) or lower line weight; the template already widens `I`. |
| Banding in gradients | Add grain (α ≥ 0.04) and render at CRF ≤ 18. |
| Flicker looks random between renders | Seed flicker by frame index (`mulberry32(frame)`), never `Math.random()`. |
| Shots feel monotonous | Alternate shot scales; insert an object close-up every 3–4 shots. |
| Rule cards too long | Split into two rules or move detail to narration. |

## Works with

- `story-architecture` (the twist), `retention-scriptwriting`, `voiceover-direction`, `storyboard-shot-planning`, `camera-direction-cinematics`.
- `walk-cycle-character-motion` for sneaking walks (slow gait: stride 0.5, lift 0.12, crouch drop 0.25).
- `sound-design-mix` (drones, Foley, punctuation), `deterministic-canvas-engine`, `video-assembly-render`, `video-quality-review`.
- Family: `stickman-minimal-style`, `whiteboard-sketch-style`, `stickman-talking-host-style`, `stickman-meme-shorts-style`, `stickman-desktop-action-style`.

Example: `examples/lighthouse-rules-outline.md`.

# Tension grammar

## The 3-second rule, precisely

A shot may not show an unchanged picture state for more than 3 s. "Picture state" changes when any of these happen: a cut, a light turning on/off, a figure entering/leaving, a text reveal, a threat moving, a camera jolt. A slow push alone does not count. `check_shot_dwell.py` enforces the cut-level limit; review the in-shot changes by watching each shot once with the sound off.

## Opening template (first 3 s)

| Time | Picture | Text | Sound |
|---|---|---|---|
| 0.00 | location, lit | — | room tone + drone from frame 1 |
| 0.30 | — | setup line appears whole (bone) | soft click |
| 0.35–1.25 | lights go out one by one toward the camera | — | clunk per light, each 2 dB quieter |
| 1.30–2.00 | the figure is alone in the last pool of light | payoff line (red) appears whole, settles 4 px | sub hit at reveal |
| 2.00–2.40 | hold | both lines | drone swells |
| 2.40 | CUT | — | — |

## Rule card structure

```
RULE  2           ("RULE" small in cold light; "2" large in red, cap ≈ 90 px, settles 4 px)
IF THE MUSIC      (bone, cap 50 px, revealed whole)
STARTS, HIDE.     (red: the operative line, revealed 0.35 s later)
```

Before the card: 0.2 s dim of the scene to 25 %. During: drone drops 3 dB, narration reads the rule `[whispers]` or `[serious]`. After: cut directly to the rule's demonstration.

## Escalation ladder for 5–7 rules

1. A harmless-seeming rule (establish the world).
2. A rule with a visible reason (show the threat once, briefly).
3. A rule about sound or light (use the audio plan).
4. A rule that costs the protagonist something.
5. A rule that conflicts with an earlier one (choice).
6. The rule that was missing (twist), revealed by an object, not by the narrator.
7. Optional epilogue rule as the end card.

## Shot vocabulary

| Shot | Scale | Duration | Use |
|---|---|---|---|
| corridor wide | figure 8–12 % height | 2.0–3.0 s | isolation |
| mid | figure 30–40 % | 1.5–2.5 s | action |
| eyes ECU | eyes fill width | 1.5–2.2 s | realisation |
| insert | object | 1.0–2.0 s | clue |
| threat | silhouette in shadow | 1.5–2.5 s | dread |
| black | nothing | 0.3–0.8 s | breath before a reveal |

## Light recipes (Canvas2D)

- Cone: radial gradient from the lamp, `globalCompositeOperation = 'lighter'`, colour `rgba(169,193,209,.28)` → 0 over the cone length; clip to a triangle of the cone angle.
- Pools: ellipse gradient on the floor under each fixture, alpha 0.18.
- Off sequence: fixture alpha → 0.15 over 2 frames with one 1-frame relight blink.
- Vignette: full-frame radial gradient, inner radius 35 % of the diagonal.
- Grain: pre-baked `grainCanvas(512, 512, seed)`, drawn tiled with an offset from `mulberry32(frame)`.

## Visibility gate

Before full production, take 5 frames from the sample, convert to greyscale, and check the subject region's mean luminance ≥ 35 % and the text ≥ 70 %. If not, raise the pool of light, not the global brightness.

# Worked example: "Lighthouse keeper rules" (45 s Short, 9:16)

Fiction. The location is generic (no real lighthouse named). No real-world safety claims.

## Premise

You take a one-night job keeping a lighthouse lamp turning. The previous keeper left three rules. The twist: the third rule was written in a different hand.

## Script and shots

| Shot | t | Picture | Text on screen | Narration (tagged) | SFX |
|---|---|---|---|---|---|
| H1 | 0.0–2.4 | stairwell lit; lamps below go dark one by one, figure on the top step | THE LAST KEEPER LEFT. / YOU ARRIVED TONIGHT. (red) | [softly] The last keeper left in a hurry. | wind from frame 1, three clunks |
| H2 | 2.4–4.8 | lamp room, beam sweeping over black sea | — | [serious] He left you three rules. | lamp motor hum |
| R1 | 4.8–7.2 | card | RULE 1 / NEVER LET THE LAMP STOP. | [whispers] Never let the lamp stop. | sub hit |
| D1 | 7.2–9.6 | figure winds a crank, beam keeps turning | — | Keep it turning. All night. | crank clicks |
| D2 | 9.6–12.0 | beam passes a small boat... next pass, the boat is closer | — | Some nights, boats come in. | water slap |
| R2 | 12.0–14.4 | card | RULE 2 / DO NOT SIGNAL BACK. | [whispers] Do not signal back. | sub hit |
| D3 | 14.4–16.8 | ECU eyes: a light blinks from the boat | — | Whatever blinks at you. | high tone |
| R3 | 16.8–19.2 | card, different lettering (wobblier, amber) | RULE 3 / OPEN THE DOOR AT 3. | [hesitant] Open the door at three. | no sub hit; silence |
| T1 | 19.2–21.6 | insert: the two handwritings side by side | — | [whispers] That is not his handwriting. | paper rustle |
| ... | | escalate to the end card | | | |

`check_shot_dwell.py --max 3.0 --first 3` → all shots 2.4 s, first shot ends at 2.4 s: OK.

## Palette

Variation "Cold mall" retuned: void `#05070B`, sea `#0B1622`, beam `#C9DCE6` (lighter composite), warning `#E05A47`, the forged rule card in amber `#E2A33B` — the one warm element signals the wrong rule.

## Audio plan notes

- Wind bed −26 dB from frame 1; lamp motor −22 dB in lamp-room shots only.
- Silence of 0.4 s before RULE 3, then no sub hit (the missing hit tells the ear something is wrong).
- Narration ≈ 20 dB above the bed; final mix −14 LUFS, −1.5 dBTP.

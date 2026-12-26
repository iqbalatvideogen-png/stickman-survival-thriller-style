#!/usr/bin/env python3
"""Enforce shot-dwell limits on a shot list.

Reads storyboard/shots.json ([{id, start, end, ...}]) or the scene's exported
window.__scene.shots ([{id|name, t0|start, t1|end}]).

Checks
  - every shot lasts <= --max seconds (default 3.0, the thriller hard limit)
  - shots are contiguous: no gaps or overlaps larger than --tol (default 1 frame at 30 fps)
  - optional --min: flash cuts shorter than this are flagged (default 0.4 s)
  - optional --first: the first shot must change picture (end) by this time (default off)

Exit codes: 0 ok, 1 violation, 2 unreadable input.

Examples
  python3 check_shot_dwell.py storyboard/shots.json
  python3 check_shot_dwell.py storyboard/shots.json --max 2.0 --min 0.3     # meme shorts
"""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser(description="Shot dwell checker (exit 0 ok, 1 violation, 2 bad input).")
    ap.add_argument("shots", help="shots.json")
    ap.add_argument("--max", type=float, default=3.0, help="maximum seconds per shot (default 3.0)")
    ap.add_argument("--min", type=float, default=0.4, help="flag shots shorter than this (default 0.4)")
    ap.add_argument("--tol", type=float, default=1 / 30, help="allowed gap/overlap between shots (default one 30 fps frame)")
    ap.add_argument("--first", type=float, help="first shot must end by this time (e.g. 3.0 for the opening rule)")
    a = ap.parse_args()
    try:
        data = json.load(open(a.shots))
    except (OSError, ValueError) as e:
        print(f"cannot read {a.shots}: {e}", file=sys.stderr)
        sys.exit(2)
    if isinstance(data, dict):
        data = data.get("shots", [])
    rows = []
    for i, s in enumerate(data):
        try:
            st = float(s.get("start", s.get("t0")))
            en = float(s.get("end", s.get("t1")))
        except (TypeError, ValueError):
            print(f"shot #{i} has no start/end", file=sys.stderr)
            sys.exit(2)
        rows.append((st, en, str(s.get("id", s.get("name", f"#{i}")))))
    rows.sort()
    errors, warns = [], []
    for k, (st, en, sid) in enumerate(rows):
        d = en - st
        flag = ""
        if d > a.max + 1e-9:
            errors.append(f"{sid} dwells {d:.2f}s > {a.max}s: cut, change the picture state, or split the beat")
            flag = "  <- too long"
        elif d < a.min:
            warns.append(f"{sid} is {d:.2f}s: a flash cut; keep only if it is intentional")
            flag = "  <- flash"
        if k:
            gap = st - rows[k - 1][1]
            if abs(gap) > a.tol:
                errors.append(f"{'gap' if gap > 0 else 'overlap'} of {abs(gap):.3f}s before {sid}")
        print(f"{sid:<14} {st:6.2f} -> {en:6.2f}  {d:5.2f}s{flag}")
    if a.first is not None and rows and rows[0][1] > a.first + 1e-9:
        errors.append(f"first shot ends at {rows[0][1]:.2f}s, needs a picture change by {a.first}s")
    for w in warns:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    print("FAIL" if errors else f"OK: {len(rows)} shots, all <= {a.max}s")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

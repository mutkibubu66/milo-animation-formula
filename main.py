#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Pure-stdlib program for the make.fun bounty
"Scene-Locked: The Milo Animation Formula".
Writes the formula text to /output/entry.txt (and to entry.txt
next to this file for local testing). No network, no dependencies.
"""

import os

ENTRY = """MILO ANIMATION FORMULA
CHARACTER LOCK (paste verbatim in every prompt): "Milo, a small orange tabby cat, round head, big amber eyes, short legs, striped fluffy tail, cream chest, red scarf." Never reword it.
TEMPLATE: "[LOCK] + [action] + [camera] + [lighting] + [sound]. Soft 3D Pixar-like, teal-orange, 24fps, 16:9, 6s."
SOUND LOCK: piano+strings 80bpm; rain -18dB always; lantern hum 220Hz sine -24dB; no dialogue; narrator only S1/S6.
WORKFLOW: 1 lock sheet (turnaround+palette) 2 storyboard 6 shots 3 refs, seed 42 4 img2vid motion 0.3 cfg 7 5 upscale 1080p 6 mix -16 LUFS 7 QC vs lock sheet, reject drift.
TOOLS: Midjourney v6 --ar 16:9 --s 250; Runway Gen-4 img2vid seed 42; Topaz 1080p; DaVinci Resolve.
SCENES: S1 rainy street, Milo under awning, wide, piano enters. S2 close-up amber eyes, rain on whiskers. S3 Milo finds paper lantern, glow grows. S4 lantern lights street, tracking, hum swells. S5 Milo carries lantern home, gold light, strings swell. S6 lantern in window, hum fades.
"""


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise SystemExit(f"entry must be 1-1000 non-blank chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the file the grader reads must be the
    # exact text, still inside the 1-1000 character gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: /output/entry.txt differs")
    print(f"wrote /output/entry.txt ({len(text)} chars, verified)")


if __name__ == "__main__":
    main()

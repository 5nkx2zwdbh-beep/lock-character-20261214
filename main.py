#!/usr/bin/env python3
"""Lock the character, lock the look: formula under 1000 chars.

Dense numbered steps: reference sheet, identity anchors,
shot template, continuity, sound, QC, troubleshooting.
Standard library only, deterministic, no network.
Revised after gate check: six steps, under 1000 chars.
"""

import os
from pathlib import Path

LINE = (
    "1) Ref sheet: front/side/back + 6 expressions of Pip (round face, "
    "teal bob, mustard hoodie, red sneakers, 3-head proportions); save "
    "as REF. 2) Every shot prompt: 'Pip [same face/hair/outfit/palette], "
    "[action], [camera: wide/mid/close, lens], [lighting], flat 2D style, "
    "negative: extra fingers, outfit change, new character' + REF image, "
    "fixed seed 42, character LoRA 0.8 if supported. 3) Continuity: same "
    "wardrobe/props/background plate per scene; end frame of shot N = "
    "start frame of N+1. 4) Sound: one cloned voice profile, dialogue "
    "timed to mouth shapes, room ambience under, music -18dB. 5) QC: "
    "upscale 2x, interpolate 24fps, fix flicker/extra limbs, export "
    "1080x1920 H.264. 6) If face drifts: raise REF weight; if outfit "
    "shifts: restate anchors first in prompt; if lip-sync slips: "
    "re-time dialogue in 0.5s blocks."
)
MAX_CHARS = 1000
ANCHORS = ("ref sheet", "seed 42", "lora", "lip-sync", "negative:")


def validate(line):
    """Gate: single line, 1000 cap held, all six steps present."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    for step in ("1)", "2)", "3)", "4)", "5)", "6)"):
        if step not in line:
            raise ValueError(f"step {step} missing")
    # Identity anchors must be checkable defaults, not advice:
    # teal bob, mustard hoodie, red sneakers, seed 42, LoRA 0.8.
    for anchor in ("teal bob", "mustard hoodie", "red sneakers",
                   "0.8", "1080x1920", "-18db"):
        assert anchor in lowered, f"anchor {anchor} drifted"
    assert len(line) <= 1000, "the cap is the contest rule"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"character locked, {len(line)} chars, Pip recognisable")


if __name__ == "__main__":
    main()

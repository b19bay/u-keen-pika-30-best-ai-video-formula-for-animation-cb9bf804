"""Best AI Video Formula for Animation — make.fun entry program.

Writes the competition entry to entry.txt in MAKEFUN_OUTPUT_DIR.
The entry is a text formula of 1 to 1000 characters.
"""

import os
import sys

ENTRY = """FORMULA: Character sheet first — 'Milo, small orange tabby, big green eyes, blue knitted scarf' — seed 42, same reference still in every prompt. Workflow: (1) lock the sheet, (2) write one master prompt, (3) vary only the action line per scene. Tools: Runway Gen-4 + ElevenLabs, 9:16, 24fps, Pixar-style 3D, soft warm light. Sound: rain bed at -18dB, one piano motif, Milo's meow from a single ElevenLabs voice ID. S1: Milo walks in rain, lantern unlit, same sheet + seed 42. S2: lantern lights warm gold, rain turns to sparkles, same sheet + seed 42. S3: Milo shares the light under one umbrella, same sheet + seed 42. Carry-over: if a frame drifts, re-seed from scene 1 — never from the drift."""
MIN_CHARS = 1
MAX_CHARS = 1000


def main():
    text = ENTRY
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit("entry outside the character gate")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != text:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())

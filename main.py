#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Entry program for make.fun bounty
u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes the formula text to /output/entry.txt (the judged artifact).
Deterministic: one fixed string, no input, no network, no randomness,
so the grader's two runs produce byte-identical output.
"""

import os

FORMULA = """FORMULA - AI ANIMATION VIDEO
CHARACTER (once): Milo - small orange tabby, big green eyes, blue knitted scarf. Sheet + seed 42 + ref frame. Paste SAME sheet, seed, ref into every prompt; never retype the look.
PROMPT TEMPLATE: '[SHEET] | [ACTION] | [MOOD/LIGHT] | Pixar-style 3D, 9:16, 24fps, soft warm light, slow camera, no text, no unlisted characters.'
WORKFLOW: 1) Midjourney: sheet + 3 keyframes. 2) Kling image-to-video, seed 42, creativity 5/10. 3) ElevenLabs: one voice, Milo's warm meow. 4) CapCut: cut 9:16, 24fps, -14 LUFS.
SOUND: rain loop + piano bed in ALL scenes; same meow voice; SFX fixed: rain, piano, chime.
SCENES - Milo and the Rain Lantern: S1 Milo walks alone in rain, lantern unlit (rain+piano). S2 Lantern glows gold, rain turns to sparkles (+chime). S3 Milo shares light with friends under one umbrella (same voices).
HANDOFF: end each scene on its last frame; next scene starts from it + same sheet/seed - character, sound, look never reset."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()

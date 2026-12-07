#!/usr/bin/env python3
"""Entry generator for make.fun bounty
u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes one deterministic formula text (1-1000 UTF-8 chars) to
/output/entry.txt. No network, no randomness, no external input.
"""
import os

ENTRY = (
    "AI ANIMATION FORMULA: LOCK CHARACTER, SOUND & QUALITY\n"
    "\n"
    "CHARACTER SHEET (every prompt): Milo, small orange tabby, big "
    "green eyes, blue knitted scarf. Seed 42, ref milo_ref.png, "
    "img2video 0.75.\n"
    "\n"
    "TEMPLATE: \"[STYLE] [SHEET], [ACTION], [SETTING], [LIGHT], "
    "[CAMERA], seed 42\" Pixar-style 3D, soft warm light. "
    "Motion: 24fps, 5s clips, slow push-in.\n"
    "\n"
    "TOOLS: Midjourney stills > Runway Gen-4/Kling video > ElevenLabs "
    "voice > CapCut edit > Topaz upscale.\n"
    "\n"
    "WORKFLOW: 1 Lock sheet+seed+ref. 2 Stills. 3 Animate. "
    "4 Voice+SFX+music. 5 Check vs ref first.\n"
    "\n"
    "SOUND: Milo = one warm ElevenLabs voice (stability 0.6). "
    "SFX: soft rain loop -18dB. Music: gentle piano 70BPM, "
    "same track all scenes.\n"
    "\n"
    "SCENES (Milo & the Rain Lantern): S1 Milo walks alone in gentle "
    "rain, lantern unlit. S2 Lantern glows warm gold, rain turns to "
    "sparkles. S3 Milo shares the light with friends under one big "
    "umbrella.\n"
    "\n"
    "CARRY-OVER: next scene starts from last frame + same sheet, seed, "
    "voice, music; reject frames where scarf or eyes change.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()


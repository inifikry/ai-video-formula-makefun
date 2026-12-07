[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/inifikry/ai-video-formula-makefun/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/inifikry/ai-video-formula-makefun/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
# Best AI Video Formula for Animation — Lock Character, Sound & Quality

Entry for make.fun bounty `u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`
(entries close 7 Dec 2026 23:30 WIB).

## Run

```sh
python3 main.py
```

Writes the formula text to `/output/entry.txt` (999 UTF-8 characters,
deterministic: two runs produce identical output).

## What the entry is

A compact, repeatable formula for AI animation video: a prompt template,
a 5-step workflow, a tool chain (Midjourney > Runway Gen-4/Kling >
ElevenLabs > CapCut > Topaz) and exact settings, locking three things
across every scene:

- **Character:** one character sheet (Milo the orange tabby), fixed
  seed 42, reference image `milo_ref.png` carried into every scene.
- **Sound:** one warm ElevenLabs voice for Milo, soft rain SFX loop,
  one gentle piano track at 70 BPM for all scenes.
- **Quality:** Pixar-style 3D, soft warm light, 9:16, 24fps, 5s clips,
  slow push-in.

The formula is applied scene by scene to the example story "Milo the
Orange Cat and the Rain Lantern", and ends with a carry-over rule:
each next scene starts from the previous scene's last frame with the
same sheet, seed, voice and music.

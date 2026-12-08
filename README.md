# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/khaliefk/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/khaliefk/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty [Scene-Locked: The Milo Animation Formula](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

`main.py` writes one production formula (995 characters) for AI animation
video of Milo the Orange Cat and the Rain Lantern. The formula holds the
cat, the sound and the look steady across six scenes, from the first rainy
street to the lantern's glow:

- A verbatim character lock for Milo (3 forehead stripes, nicked left ear,
  teal collar, brass bell, fixed proportions) pasted first in every prompt.
- A prompt template with action and shot slots, plus a negative prompt.
- A concrete tool chain: a Midjourney v6.1 four-view sheet at seed 4217,
  FLUX.1 keyframes conditioned with IP-Adapter (weight 0.85, CFG 3.5,
  28 steps, seed 4217 + scene x 10), Kling 1.6 image-to-video at 5 s per
  scene, then RIFE interpolation to 48 fps and a Topaz 1080p upscale.
- A sound lock: one rain loop at -18 dB, a repeating piano motif, bell
  sync, a 120 Hz lantern hum entering at scene 4, one narrator throughout.
- A scene-by-scene application (S1 rainy street to S6 lantern glow) and a
  per-scene QC check against the character sheet.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (falls back to `./entry.txt` when `/output` is
not writable) and prints the character count. Standard library only.

## License

MIT. See [LICENSE](LICENSE).

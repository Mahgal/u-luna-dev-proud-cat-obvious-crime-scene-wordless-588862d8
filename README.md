# Proud Cat, Obvious Crime Scene: Wordless Picture Contest

[![make.fun · u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/Mahgal/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/Mahgal/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

Entry for the make.fun bounty of the same name. Free entry,
verified from the official kit: `competition.yaml` carries no
`entry_fee` field and `RULES.txt` has no entry-fee section.
The gate is one 1024×1024 PNG, at most 1 MiB, at
`/output/entry.png`. Wordless: no text anywhere in the frame.

## The picture

A ginger cat sits like a statue unveiling itself — chin up,
eyes closed in serene self-approval, one paw resting
proprietorially on the overturned flowerpot. The floor tells
the other story: soil fanned in a dark arc, the plant uprooted
with roots in the air, a leaf on his head, and a trail of muddy
paw prints leading from the pot to exactly where he is sitting.
The prints are the evidence; the closed eyes are the alibi.

## Run

`python3 main.py` writes `entry.png` (to `$MAKEFUN_OUTPUT_DIR`,
`/output`, or `assets/` locally). `python3 main.py --selftest`
checks size, the 1 MiB cap and byte-identical re-renders.
Drawn with Pillow from fixed coordinates; deterministic.

MIT licensed; see `LICENSE`.

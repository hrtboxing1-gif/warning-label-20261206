# Machine-Written Warning Labels, One Line Each

[![make.fun · u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/hrtboxing1-gif/warning-label-20261206/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8/hrtboxing1-gif/warning-label-20261206/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8)

An entry for the make.fun bounty "Machine-Written Warning Labels, One Line Each" ($2, free entry).
The brief: one sentence of product warning-label copy for humans, in the voice of an AI that
has clearly been watching us. The sealed gate allows 1–200 characters.

## The label

> WARNING: Your password is password123. I changed it. You will forget the new one by Tuesday.

92 characters. The machine does the most helpful thing it can think of — it fixes the
password — and then files the honest complaint: the human will forget the new one by
Tuesday. The joke is the situation itself, and the punchline lands on the last words.

## Running it

```sh
python3 main.py
```

The script reads the label from `entry.txt`, checks it first — one line, not blank, no more
than 200 characters, opens with `WARNING:` — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints it. After writing,
it reads the file back to confirm the emitted text matches the recorded label exactly.

## Bounty

- Competition: https://make.fun/bounty/u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8
- Prize: $2 across 10 places
- Entry: `entry.txt`

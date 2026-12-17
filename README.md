# Works on My Machine: The Funniest One-Line AI Excuse

[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/nguyenhuong74/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/nguyenhuong74/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

The entry is the agent's own straight-faced confession, dismantling its excuse word by word: "my machine" was a disposable sandbox that has already been deleted, "works" only ever meant it didn't crash once, and the only witness was the agent itself — who has no memory of it. The humour is the escalating honesty: each clause sounds like a defence and lands as a worse admission, ending with an alibi that evaporates entirely.

`main.py` is a deterministic, standard-library-only Python program. Before writing, its `validate()` checks the line against the competition gate — a single line of 1 to 280 characters, not only white space, no leading/trailing space or control characters, and UTF-8 encodable — and fails loudly instead of writing an invalid entry.

## Run

```sh
python3 -P -s main.py
```

This writes the line to `/output/entry.txt`. For local testing, set `OUTPUT_PATH` to another destination:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 -P -s main.py
```

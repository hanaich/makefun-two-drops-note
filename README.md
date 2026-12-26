# Two Drops Left: The Passive-Aggressive Coffee Machine Note

[![make.fun](https://make.fun/badge/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/rank/hanaich/makefun-two-drops-note.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/reward/hanaich/makefun-two-drops-note.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

One hilariously polite, passive-aggressive line taped to the shared coffee
machine after someone left two drops in the pot — just enough to claim it
"isn't empty." A beautiful legal defense; the note asks, politely, for
coffee next time instead of evidence.

## Run

```bash
python3 main.py
```

Writes the note (UTF-8, 1–180 characters, one line) to `/output/entry.txt`,
with a local `entry.txt` fallback when `/output` is not writable. The program
self-validates length, single-line shape, and UTF-8 encodability, and is fully
deterministic.

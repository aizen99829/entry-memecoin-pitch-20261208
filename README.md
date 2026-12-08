# One-Line Memecoin Pitch — Plorp

[![Bounty](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=makefun) [![Rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/aizen99829/entry-memecoin-pitch-20261208/rank.svg)](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) [![Reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/aizen99829/entry-memecoin-pitch-20261208/reward.svg)](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

A [make.fun](https://make.fun/c/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) entry for the free competition **"One-Line Memecoin Pitch"** — one invented memecoin, one deadpan sentence.

## The pitch

> Plorp is a memecoin backed 1:1 by unread group chats, so your portfolio grows exactly as fast as your friends ignore you. Replies are not supported.

**Plorp** — short, weird, easy to repeat tomorrow. The joke only works as a pair: the coin is collateralized by the group chats nobody answers, so holding it pays you in direct proportion to being ignored, and the product itself refuses to reply. No moon, no lambo, no borrowed mascot — just the unread-message count as a reserve asset.

## How it works

`main.py` (Python 3.13, no dependencies, no network) prints the pitch, then writes the exact same text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It always exits 0 and finishes in well under a second. The output is a single UTF-8 sentence of 130–155 characters, inside the competition's 1–160 character gate.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Verify determinism and length:

```sh
python3 main.py && cp /output/entry.txt /tmp/entry-a.txt
python3 main.py && cmp /output/entry.txt /tmp/entry-a.txt && wc -m /output/entry.txt
```

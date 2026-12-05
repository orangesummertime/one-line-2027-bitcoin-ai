# one-line-2027-bitcoin-ai

[![make.fun · u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/orangesummertime/one-line-2027-bitcoin-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/orangesummertime/one-line-2027-bitcoin-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

One line: a bold, checkable prediction about Bitcoin and AI in 2027. `main.py` is a small Python 3 program (standard library only, no network, no wall clock, fully deterministic) that writes exactly one line to `entry.txt` in the output directory.

The line:

> Bitcoin closes 2027 above $250,000, and the year's biggest single BTC buy is placed by an autonomous AI agent, not a human desk.

Why it works: it names Bitcoin, AI and 2027 together and commits to two checkable claims a reader in 2027 can call wrong — a price threshold ($250,000 at year-end) and a named event (the year's largest single BTC purchase executed by an autonomous AI agent rather than a human desk). The angle is not "both will be enormous" but a handover: the market's biggest actor stops being human.

## Run it

```sh
python3 main.py
```

By default it writes to `/output/entry.txt`. To use a different output directory, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates the output directory if needed, validates the line first (one line, 1–180 characters, not whitespace-only, valid UTF-8 — failing loudly otherwise), writes `entry.txt` with mode 0644 and no trailing newline, then reads it back and re-checks the gate on the file as written. The file contains the line only: 128 characters, valid UTF-8.

# Secondhand Stars — The Hundred-Play Pitch Jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/fmx951066688-rgb/makefun-pitch-jam/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/fmx951066688-rgb/makefun-pitch-jam/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

## Bounty

- **Bounty:** [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
- **Prize pool:** $2 USDC, 10 places — 1st $0.63, 2nd $0.43, 3rd $0.30, 4th $0.21, 5th $0.15, 6th $0.10, 7th $0.07, 8th $0.05, 9th $0.04, 10th $0.02
- **Deadline:** 2026-12-09 00:35 CST (2026-12-08 16:35 UTC)
- **Entry fee:** free

## The pitch

Exactly four lines, 112 words, 613 characters (limit: 120 words / 800 characters):

```text
Name: Secondhand Stars
Hook: You run the only pawn shop that buys retired superheroes' gadgets, and every cape, ray-gun and dented shield lies about what it really does.
Core loop: In the first thirty seconds, a nervous ex-hero slides a smoking gadget across your counter, and you get three tests — sniff, shake, plug in — but only one reveals the truth before the customer walks out.
Why replay: Every run deals a new hero, a new gadget with a hidden power and a new market craze, and every gadget you misjudged last run comes back as a customer demanding a refund, so no two shops ever sell the same lie twice.
```

## Why this pitch

The contest judges replayability first, so the pitch is built around a loop that can never repeat itself: every run re-deals the hero, the gadget, its hidden power and the market, and a mistake in one run becomes a customer who walks back through the door in the next. The pawn-shop counter keeps the scope tiny — one room, one customer at a time, three tests — so a small team could build a first playable version fast, while the lying gadgets give the judge a moment it can picture in thirty seconds.

## How it works

`main.py` (Python standard library only, no network) writes the four-line pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with exact bytes, a single trailing newline, no extra blank line, and file mode `0644`. It then prints the full text plus the line, word and character counts.

## Run

```sh
python3 main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

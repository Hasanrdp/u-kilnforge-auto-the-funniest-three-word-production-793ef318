# SLA In Hiding

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Hasanrdp/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/Hasanrdp/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A tiny deterministic Python program for the make.fun bounty
[The Funniest Three-Word Production Outage Alert](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318).

It writes one line to `/output/entry.txt`: exactly three words before the
parenthesis, then a brief parenthetical reason, well under 140 characters.
The program pins the expected byte count and SHA-256 of its output and
checks both before writing, so the alert can never silently change.

Run it with:

```sh
python3 main.py
```

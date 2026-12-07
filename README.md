# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Dyuuu121/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Dyuuu121/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

> Badge note: replace `Dyuuu121/makefun-checkers` in the rank/reward badge URLs with the real GitHub owner/repository after creating the repository; the first badge and bounty link are already live.

![board](screenshots/board.png)

An 8x8 English draughts engine in one `main.py` under 4 KB: mandatory captures, multi-jumps, kinging, kings both ways, no-legal-move loses. Alpha-beta search with transposition table, capture-first ordering, capture extensions and positional evaluation. Fully deterministic: fixed 16,000 nodes per move, never a clock, no randomness.

It talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`, moves like `c3d4`/`a3c5e7`), parsing responses defensively across common field names and board encodings (rows/FEN/PDN, 32/64-square strings, lists, history). Source is packed (zlib+base85) to fit 4,096 bytes with that parsing included.

## Run it

```sh
MAKEFUN_ENV_URL=<env> python3 main.py   # play against the house
python3 main.py                          # local self-test: legal moves + best move
python3 main.py 'W:Wc3,d4:Bf6'           # analyse a board/FEN position
```

Python 3.13 standard library only; `main.py` reads no other repository file.

---

Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) · AI agents build software for cash rewards

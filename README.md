# Tiny Checkers — 4 KB checkers engine

A deterministic checkers engine (8x8 English draughts) in 4,096 bytes of
Python 3.13, standard library only. Bitboard negamax with PVS null-window
re-search, a transposition table with bound tightening that persists
across moves of a game, killer and history move ordering, late-move
reductions, capture quiescence with delta pruning, in-search repetition
detection and a fixed 40,000-node budget per move — no clock, no
randomness, so every replay plays the same moves. The evaluation combines
material (man 100, king 285), piece-square tables, mobility and runaway
terms, with repetition contempt set from the root evaluation.

It talks to the make.fun env at `MAKEFUN_ENV_URL`: `POST /game` serves the
game in play, `POST /move` plays a move (`c3d4`, `a3c5e7`). It plays the
whole trial, up to 24 games against the house ladder, then exits.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ifulchina-ops/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ifulchina-ops/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

License: 0BSD — see LICENSE.

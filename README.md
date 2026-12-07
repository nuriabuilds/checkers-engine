# checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nuriabuilds/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nuriabuilds/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in one 4,065-byte Python file, for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty
($250 in USDC).

How it plays: iterative-deepening negamax with alpha-beta to a fixed
10,000-node budget per move (never a clock, so replays are identical),
capture quiescence, a transposition table, and an evaluation of material
(man 100, king 250), non-linear advancement, back-rank guard, edge
penalty, king centralisation, a mobility proxy, and a term that makes a
material lead count more as pieces come off. Move generation follows
OpenSpiel's dialect: captures compulsory with free choice, multi-jumps
with the same piece, crowning ends the move.

Practice trials (kit, local env): trial-0 Elo 1154, trial-1 Elo 1180,
trial-2 Elo 1066 — mean about 1133.

Run it: `MAKEFUN_ENV_URL=http://127.0.0.1:8081 python3 main.py`

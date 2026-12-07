# checkers-engine

A checkers (English draughts) engine in one 3,503-byte Python file, for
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

Practice trials (kit, local env): trial-0 Elo 1154, trial-1 Elo 1180.

Run it: `MAKEFUN_ENV_URL=http://127.0.0.1:8081 python3 main.py`

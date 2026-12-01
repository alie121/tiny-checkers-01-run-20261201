[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/alie121/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/alie121/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers 4K

A tiny English-draughts (8x8, OpenSpiel dialect) engine in one file of
Python 3.13 standard library only, 4,048 bytes.

Negamax with alpha-beta, a transposition table, killer moves and a history
table, iterative deepening to a fixed node cap (12,000 nodes a move, never
a clock), so every replay plays the same moves. Evaluation: material
(man 100, king 130), piece-square terms, a trade term, a mobility term
and a draw term that seeks quiet, low-piece positions when behind or
level — the draw term is what holds games a man down.

Talk: it asks the env at MAKEFUN_ENV_URL for the game in play and sends
its moves; a lone legal move is played at once; any error falls back to
the first legal move and the trial never dies on a bad request.

Play: `python3 -P -s main.py` (needs MAKEFUN_ENV_URL set by the env).

Built for [make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) — $250 in USDC. Try make.fun with my referral: https://make.fun/r/0p8fnd32

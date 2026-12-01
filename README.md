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

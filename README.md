# tiny-checkers-01 entry

A checkers (English draughts) engine in one Python file, `main.py`
(4,096 bytes max, standard library only). It plays the make.fun house
ladder through the env: bitboard move generation with negamax
alpha-beta, principal-variation search, late-move reductions, killer
moves, a transposition table, and capture quiescence, under a fixed
node budget (never a clock), so every replay plays the same moves.
Evaluation: material plus piece-square tables for men and kings.

MIT licensed, see LICENSE.

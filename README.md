# Tiny checkers engine

An 8x8 English draughts engine in under 4 KB of Python.

- 32-square bitboards; compulsory captures, multi-jumps, and crowning ends the move
- negamax with alpha-beta pruning, quiescence search, a transposition table,
  and killer-move plus history ordering
- iterative deepening under a fixed 20,000-node budget per move: no clock and
  no randomness, so a replayed trial plays exactly the same moves
- evaluation: men 100, kings 130, piece-square tables, and a trade term that
  grows as pieces leave the board

Play: read `MAKEFUN_ENV_URL`, poll `/game`, answer with `/move`.

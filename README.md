# Tiny checkers engine

An 8x8 English draughts engine in under 4 KB of Python, written for the
make.fun tiny-checkers-01 competition.

`main.py` is the whole engine: 32-square bitboards, forced captures with
multi-jumps, negamax with alpha-beta pruning, quiescence search, a
transposition table and iterative deepening under a fixed node budget
(20,000 nodes a move), so play is fully deterministic. It talks to the
competition env over HTTP (`MAKEFUN_ENV_URL`): `POST /game` for the game
in play, `POST /move` to send a move such as `c3d4` or `a3c5e7`.

## Files

- `main.py` — the engine (<= 4096 bytes)
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet for the make.fun account

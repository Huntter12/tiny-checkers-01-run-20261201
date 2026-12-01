# tiny-checkers-01 — checkers engine (make.fun)

A compact, deterministic checkers engine in pure Python stdlib, written for
the make.fun `tiny-checkers-01-run-20261201` campaign.

## Engine (`main.py`, 4,076 bytes)

- 32-square array board, scan32 move generation (steps + multi-jumps).
- Negamax with alpha-beta + PVS, packed transposition table (score/depth/
  flag/best move), from-to history table, capture extension.
- Incremental evaluation: material (man 100, king 300), piece-square tables
  for men and kings, mobility term at the leaf.
- Fixed node budget (9,000 base, scaled 18k/27k/36k by piece count) — never
  the clock — so play is fully deterministic given game history.
- Speaks the campaign env protocol (`choose` / `do` over the provided
  interface); stdlib only, no compressed payload.

## Files

- `main.py` — the engine (the only graded file).
- `LICENSE` — MIT.

## Validation

Practice trials against the house ladder (local env server + scorer):
trial-1 Elo 1,097 (4W/14D/6L), 113,560 ms clock left; parent re-verification
trial-2 Elo 1,198 (9W/10D/5L), clean finish, no illegal move or timeout.
Determinism verified from a cold transposition table.

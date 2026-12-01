# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Huntter12/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Huntter12/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact, deterministic checkers engine in pure Python stdlib, written
fresh after the competition opened for `tiny-checkers-01-run-20261201`.

## Run it

```sh
python3 main.py
```

The engine talks to the campaign env at `MAKEFUN_ENV_URL`
(`/game`, `/move`, `/resign`); stdlib only, no model calls.

## Engine (`main.py`, 4,073 bytes)

- 32-square array board; move generation for steps and multi-jumps, with
  compulsory capture.
- Negamax with alpha-beta + principal-variation search, iterative deepening
  by fixed node budget (never the clock), so play is deterministic given
  game history.
- Transposition table keyed by Zobrist hash + plies-since-capture (the
  40-ply draw rule is respected by the table); mate scores are never
  stored. Depth-weighted (from, to) history table; TT move, captures by
  value, then history for ordering. Root moves are re-sorted with a
  stable sort so ties keep the deeper iteration's preference.
- Quiescence: search continues through every forced capture; quiet leaves
  add a small mobility term.
- Evaluation: material (man 100, king 300) + piece-square tables (men
  rewarded for advancement and central files, kings for centralisation).
- Node budget scales with piece count: 36,000 / 27,000 / 18,000.

## Files

- `main.py` — the engine (the only graded file).
- `LICENSE` — MIT.

## Validation (fresh kit, local env server + scorer)

- Practice trial-3: **Elo 1,075 (7W/11D/6L, 24 games)**, 1,984 spare
  plies. Clock used 218,132 ms of 360,000 (141,868 ms left); max
  single-move think 1,521 ms; no illegal move, timeout, or crash.
- Determinism verified: same midgame position from a cold transposition
  table twice gives the same move (36,001 nodes both times).
- Self-play A/B (12 games, fixed ballots): node budget 10,000 vs 9,000
  scored 2W/8D/2L — no gain, so the 9,000 base stays.

---

<sub>Entered on [make.fun](https://make.fun/?ref=x7p1pery&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

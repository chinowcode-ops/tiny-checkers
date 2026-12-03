# Tiny checkers engine (4 KB of Python)

An 8x8 English draughts engine in one file, `main.py` (at most 4,096 bytes),
standard library only, for the make.fun bounty
`tiny-checkers-01-run-20261201`. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and exits when the trial is
over.

## How it plays

- **Board:** 32 dark squares as bitboards (black pieces, white pieces, kings).
- **Rules:** OpenSpiel English draughts — compulsory capture (free choice,
  no most-captures rule), multi-jumps with the same piece, crowning ends the
  move, no legal move loses. Verified move-for-move against the env's
  `legal_moves` over a full practice trial.
- **Search:** negamax alpha-beta with a transposition table, killer moves and
  capture-first ordering (victim value), plus quiescence through forced
  captures, so a leaf is never a position with a capture to make.
- **Evaluation:** material (man 100, king 130) plus piece-square terms for
  men and kings and a trade term that grows as pieces come off.
- **Budget:** a fixed **40,000 nodes per move**, reached by iterative
  deepening; the last completed depth's move stands. No wall clock, no
  unseeded randomness — the same positions always get the same moves, so a
  replay plays the same games.
- **Clock:** the env keeps 360 s for the trial and 10 s a move; at about
  90,000 nodes/s in CPython this budget uses roughly half the trial clock
  on a full 24-game trial, with the slowest single move far inside 10 s.

## Files

- `main.py` — the whole engine.
- `LICENSE` — MIT.
- `.gitignore` — excludes `out/`.

## Local grade

From the competition kit (needs the `makefun` CLI and Docker):

    makefun grade-local --kit . --bot <this repository> --driver docker

Or run the kit's env server and scorer directly against a practice trial.

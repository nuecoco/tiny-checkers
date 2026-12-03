[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nuecoco/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nuecoco/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny checkers engine

A checkers engine for the [make.fun](https://make.fun) bounty `tiny-checkers-01-run-20261201`. Bitboard move generation, alpha-beta search with a transposition table, history heuristic and killer moves, iterative deepening to a fixed 9,999-node budget per move. Deterministic: no clock, no randomness, so every trial replays move for move.

Local practice (fixed house seed): trial 0 Elo 1245, mean Elo 1155 over the 7 practice trials.

## Run it

The engine plays through the competition env server (`POST /game`, `/move`, `/resign`). Grade it locally from the dev kit:

    makefun grade-local --kit . --bot <your repository> --driver docker

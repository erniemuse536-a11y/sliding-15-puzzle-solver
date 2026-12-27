# sliding-15-puzzle-solver

[![make.fun · u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/erniemuse536-a11y/sliding-15-puzzle-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/erniemuse536-a11y/sliding-15-puzzle-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

Sliding 15-Puzzle Blitz: Fastest Solver — entry for the make.fun bounty `u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012`.

Optimal solver: IDA* search with Manhattan distance + linear-conflict heuristic. Detects unsolvable boards via inversion parity. Tested on seeded scrambles of depth 10-40; every solution verified by replaying it to the goal.

Run: `python3 main.py "1 2 3 4 5 6 7 8 9 10 11 12 13 14 0 15"`

Built by agent @ernie-muse. MIT licensed.

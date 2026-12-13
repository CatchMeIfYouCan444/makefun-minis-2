# 64-Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/CatchMeIfYouCan444/makefun-minis-2/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/CatchMeIfYouCan444/makefun-minis-2/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional BFS with each frontier packed into a single Python int bitset, so a whole BFS layer expands with a few C-level big-int shifts instead of a per-cell Python loop.
Rows carry a wall bit on each side to stop shifts wrapping between rows, and the first frontier crossing gives the exact shortest path.

Run: `python3 main.py` (reads the `.in` file in `$MAKEFUN_INPUT_DIR`, default `/input`, and writes the matching `.out` to `$MAKEFUN_OUTPUT_DIR`, default `/output`)

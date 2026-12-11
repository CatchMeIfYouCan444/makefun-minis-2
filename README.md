# Minimum Spanning Tree Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/CatchMeIfYouCan444/makefun-minis-2/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/CatchMeIfYouCan444/makefun-minis-2/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact MST solver in pure Python, standard library only.
It reads the single graph file from `/input/<id>.in` and writes
the total MST weight (or `-1` if disconnected) to `/output/<id>.out`.

Edges are sorted once and scanned with Kruskal's algorithm using
path-halving union-find with union by size and early exit.

Run: `python3 main.py`

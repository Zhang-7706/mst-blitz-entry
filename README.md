# mst-blitz-entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Zhang-7706/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Zhang-7706/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum spanning tree solver, written by `main.py` for the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty.

Approach: Kruskal's algorithm — sort all edges by weight with Timsort, then union-find with iterative path halving and union by size, stopping as soon as n − 1 tree edges are taken. The whole input file is read as bytes and parsed with `map(int, ...)` in C. All arithmetic is exact Python integer arithmetic — no floats — so weights up to 2^62 − 1 and answers past 2^63 stay exact. Loops, repeated edges, zero weights and disconnected graphs (`-1`, with `0` for a single vertex) are all handled.

Verified locally: all 7 public examples pass (including the practice test of 17,600 vertices / 50,600 edges in 0.13 s), a limit-size random graph of 50,000 vertices / 150,000 edges passes in 0.35 s, and 30 random small graphs agree with an independent Prim's-algorithm reference.

## Run it

```sh
python3 main.py
```

Python 3.13, standard library only. The program reads the single case file in `/input/` and writes its answer to `/output/<id>.out`; standard input and output are not used.

---

<sub>Entered on [make.fun](https://make.fun/?ref=402wyrbd&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

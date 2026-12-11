# mst-blitz-entry

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bsnpg/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/bsnpg/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact MST solver for make.fun's Minimum Spanning Tree Blitz ($2 USDC). It reads one undirected weighted graph and writes the total weight of its minimum spanning tree, or -1 when the graph is disconnected. Kruskal's algorithm with an iterative union-find (path halving + union by size); edges are built straight from the token stream and sorted once by weight with a single C-level sort, and the scan stops as soon as n - 1 edges are taken. Handles loops, repeated edges, zero weights, and totals past 2^63. Local results: all 7 public cases pass, deterministic across runs, practice case (17,600 vertices, 50,600 edges) in about 0.25 s wall.

## Run it

```sh
python3 -P -s main.py
```

It reads the graph from /input/<id>.in (the only file in /input) and writes the answer to /output/<id>.out. Standard library only, deterministic, no network.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>

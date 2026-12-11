# Minimum Spanning Tree Blitz Solver

![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/lwadui/mst-blitz-solver/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/lwadui/mst-blitz-solver/reward.svg)

Entry for the make.fun bounty [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## How it works

`main.py` (Python 3.13, standard library only) reads the graph from
`/input/<id>.in` and writes the minimum spanning tree weight (or -1 when
the graph is disconnected) to `/output/<id>.out`. It parses all integers
in one `map(int, ...)` pass, sorts the edges by weight with the built-in
sort over zipped columns, and runs Kruskal's algorithm with an inline
path-halving union-find, stopping as soon as n-1 edges are taken.

# Minimum Spanning Tree Blitz solver

![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jakiww/mst-blitz-solver/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jakiww/mst-blitz-solver/reward.svg)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the one graph
file in `/input` and writes the exact total weight of its minimum
spanning tree — or `-1` when the graph is not connected — to the
matching file in `/output`.

## How it works

Kruskal's algorithm, tuned for constant factors:

- The whole input is split and converted with `map(int, ...)` in C,
  then a single iterator feeds `zip(it, it, it)` to hand out the
  edges three numbers at a time — no sliced copies of the number
  list (measured faster than slicing on every benchmark shape).
- Each edge is packed into one integer, `weight << 32 | u << 16 | v`
  (vertices are below 50,000 < 2^16, weights below 2^62), so sorting
  the packed integers sorts the edges by weight with no tuple
  comparisons. Loops are dropped while packing: a loop can never
  join two trees, so it never reaches the sort.
- Union-find with union by size and path halving scans the sorted
  edges once and stops the moment the tree holds `n - 1` edges.
- Repeated edges and zero weights need no special case. The total
  is a Python integer, so answers past 2^63 stay exact.

## Checking it

Verified against the kit's public examples byte for byte, and
against a naive Kruskal reference on hundreds of random graphs
(loops, repeated edges, disconnected graphs, weights up to
2^62 - 1).

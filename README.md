# Minimum Spanning Tree Blitz: Fastest Solver Wins

![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)
![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shubings/makefun-mst-blitz-20261215/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shubings/makefun-mst-blitz-20261215/reward.svg)

Competition: [Minimum Spanning Tree Blitz on make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact Kruskal solver in pure Python. The hot path is kept
deliberately boring: bulk integer parsing of the whole input at
once, edges sorted with an `itemgetter` key so tuples never compare
past the weight, and an inline union-find with path halving and an
early exit the moment the tree has n-1 edges.

Correctness was checked against a reference implementation on
random graphs, including disconnected inputs, before any speed
work was trusted. Least CPU time wins, but only exact answers
count, so nothing here trades correctness for microseconds.

## Run

```bash
python3 main.py
```

Reads the competition input and writes the minimum spanning tree
weight per the contract in the bounty rules. Standard library only.

## Files

- `main.py` — the solver.
- `LICENSE` — MIT.
- `.makefun/owner.json` — entry wallet claim file.

Revised after local timing runs against the reference solver.

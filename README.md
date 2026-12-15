# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/arayautis/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/arayautis/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty **"Minimum Spanning Tree Blitz: Fastest
Solver Wins"** ($2 in USDC): exact minimum-spanning-tree total weight
(or -1 when disconnected) for graphs up to 50,000 vertices and 100,000
edges with weights below 2^62, ranked by least CPU time among entries
that pass every hidden test.

## Approach

Kruskal, tuned so the hot paths run in C and edges are never tuples:

- **C integer scan** — for a large input the space/LF separators are
  rewritten to commas and the stdlib JSON C scanner parses the whole
  integer list exactly (plain decimal format, weights past 2^53 stay
  exact); small inputs use `map(int, data.split())`.
- **Index-sorted Kruskal** — the u/v/w columns are sliced out of the
  flat integer list and only an index list is sorted, keyed by the
  weight column, so the sort compares plain ints.
- **Inline path-halving union-find** with union by size, and the scan
  stops as soon as the tree has n-1 edges.

Locally (Python 3.12, in-process) the 17,600-vertex / 50,600-edge
practice case solves in a median of ~88 ms, versus ~146 ms for a plain
tuple Kruskal baseline measured beside it; all 7 public examples pass,
including loops, repeated edges, zero weights and an answer past 2^63.

## Run

```sh
python3 main.py   # reads the only file in /input, writes /output/<id>.out
```

`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the directories
(the local grade driver hands the entry those instead of mounts).

## License

MIT

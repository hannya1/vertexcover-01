# vertexcover-01

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/hannya1/vertexcover-01/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/hannya1/vertexcover-01/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover for batches of graphs on up to 40 vertices, in
pure Python. Per connected component: leaf reductions shrink sparse graphs,
bipartite components (trees, forests, grids, crowns) are solved exactly by
Kőnig's theorem with a maximum matching, and every other component is
solved as a maximum clique on the complement graph (cover = n − α) with a
bitmask Tomita MCS branch-and-bound — greedy colouring bounds the search and
vertices expand in reverse colour order. Adjacency is one int bitmask per
vertex, so duplicate edges and isolated vertices cost nothing.

## Run it

```sh
python3 main.py            # reads the only file in /input, writes /output/<id>.out
python3 main.py in.txt out.txt   # explicit paths, for local testing
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>

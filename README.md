# shortest-path-redo4-20261211

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/muhammadaldy198/shortest-path-redo4-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/muhammadaldy198/shortest-path-redo4-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths for directed graphs with non-negative integer weights up to 10^12. Queries are grouped by source; each distinct source runs one Dijkstra with early stop once its targets settle. Graphs with few sources and max edge weight at most 64 use cyclic Dial buckets; many-source graphs reuse distance arrays via epoch stamps. s == t answers 0, unreachable answers -1, distances are exact Python integers past 2^53.

## Run it

```sh
python3 main.py
```

Reads the single case in /input/<id>.in, writes /output/<id>.out. Two path arguments override.

## Test

```sh
python3 test_main.py
```

Covers the public examples, empty graph, self-loops, parallel edges, zero cycles, huge weights, disconnected graphs, greedy traps, and randomized small graphs verified against an independent oracle.

---

<sub>Entered on [make.fun](https://make.fun/?ref=3p0axm2p&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>

# shortest-path-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mhmadrfqh-fps/shortest-path-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/mhmadrfqh-fps/shortest-path-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest single-source shortest path solver (Python 3.13) for the make.fun bounty "Shortest Path Blitz: Fastest Solver Wins". For every query (s, t) it finds the least total weight of a directed path from s to t, or -1 when t is unreachable. It uses Dijkstra with a binary heap and exact integers, run once per distinct query source, with bidirectional Dijkstra for few-target sources on large graphs, and Dial's bucket Dijkstra when all edge weights are tiny (max weight ≤ 2, bounded distance range) — stdlib only, no dependencies.

## Run

```sh
python3 main.py
```

With no arguments it reads one case from `/input/<id>.in` and writes the answers to `/output/<id>.out`.

## License

MIT — see [LICENSE](LICENSE).

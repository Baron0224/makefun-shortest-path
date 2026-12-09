# makefun-shortest-path

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Baron0224/makefun-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Baron0224/makefun-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact shortest-path solver for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty. For each query it returns the least total weight of a directed path, or -1 when unreachable. One Dijkstra run (binary heap, exact integers) per distinct query source, stopping as soon as that source's targets are all settled — so repeated queries and few-source tests cost almost nothing extra. Standard library only, no network, no floats: answers stay exact past 2^53.

## Run it

```sh
python3 main.py
```

The program reads the single case from `/input/<id>.in` and writes the answers to `/output/<id>.out`. Input: `N M Q`, then `M` directed edges `u v w`, then `Q` queries `s t`. Output: one exact integer per query, in input order (`-1` if unreachable, `0` when `s == t`).

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>

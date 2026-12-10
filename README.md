# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/1220110974/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/1220110974/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

My entry for the [Shortest Path Blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun — a $2 prize for the fastest solver.

## What it does

A single `main.py` in pure Python 3.13, standard library only. It reads one case from `/input/<id>.in` — a directed graph with up to 25,000 nodes and 60,000 edges, plus up to 50,000 queries — and writes, for each query `(s, t)`, the least total weight of a directed path from `s` to `t` (or `-1` when `t` cannot be reached) to `/output/<id>.out`. Edge weights are non-negative and may be zero.

The work is grouped by source: all queries sharing one source are answered by a single Dijkstra run from that source, and each run stops as soon as every target of that source is settled. Parallel edges are merged to the lightest one first. The brief bounds the total reach of a test at 160,000, so this stays well inside the 1.65-second caps.

## Run it locally

```bash
python3 main.py < case.in
```

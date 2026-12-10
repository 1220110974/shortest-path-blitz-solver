# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/1220110974/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/1220110974/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

My entry for the [Shortest Path Blitz](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun — a $2 prize for the fastest solver.

## What it does

One file, `main.py`, in pure Python 3.13 with no libraries beyond the standard one. It takes a case from `/input/<id>.in` — a directed graph of up to 25,000 nodes and 60,000 edges, plus up to 50,000 queries — and answers, for each query `(s, t)`, the least total weight of a directed path from `s` to `t`, or `-1` when `t` cannot be reached, writing the answers to `/output/<id>.out`. Edge weights are non-negative, and zero is allowed.

The speed comes from grouping the work by source. Every query starting at the same node is answered by a single Dijkstra run from that node, and each run stops as soon as every target of that source has been settled, so a source with one nearby target never pays for exploring the whole graph. Parallel edges are merged down to the lightest one first. The brief bounds the total reach of a test at 160,000, so this stays well inside the 1.65-second caps.

## Run it locally

```bash
python3 main.py < case.in
```
